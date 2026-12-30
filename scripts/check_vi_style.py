"""
check_vi_style.py (v2.4) — Công cụ rà sơ bộ văn xuôi đồ án kỹ thuật tiếng Việt (chỉ đọc).
Hỗ trợ .md và .docx bằng thư viện chuẩn Python 3.9+, không sửa tệp gốc.
Chỉ số nhịp câu dùng để mô tả và gợi ý đọc lại trong ngữ cảnh, không chấm điểm người hay AI.
"""

from pathlib import Path
import re
import statistics
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile

NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

ITEM_RE = re.compile(r"^(?:[-+*•–]|\d+[.)]|[a-zđ]\)|Chương\s+\d+[.:]?)\s+", re.I)
LEAD_RE = re.compile(
    r"\b(?:gồm|đặt ra|bao gồm|có)\s+(hai|ba|bốn|năm|sáu|bảy|tám|[2-8])\s+"
    r"(?:mục tiêu|nội dung|nhóm|chương|bước|phần|trụ cột|giới hạn)\b[^:\n]*:\s*$",
    re.I,
)
VN_NUM = dict(zip("hai ba bốn năm sáu bảy tám".split(), range(2, 9)))

INTRO = re.compile(r"(?:lời nói đầu|mở đầu|đặt vấn đề)[:.]?", re.I)
START_RE = re.compile(r"chương\s+1(?:[.:]|[.: –-][^!?]{0,130}(?<![.!?]))?", re.I)
END_RE = re.compile(r"^(?:tài liệu tham khảo|phụ lục(?:\s+(?:[A-ZĐ]|\d+))?)(?:[.:–-](?:\s+.+)?|\s+[–-]\s+.+)?$", re.I)
CAPTION_RE = re.compile(r"^(?:Hình|Bảng)\s+(?:[A-Z]\.)?\d+(?:\.\d+)*(?:[.:–-])?\s+", re.I)
REF_VERB = re.compile(r"^(?:cho thấy|liệt kê|minh họa|trình bày|tổng hợp|mô tả|so sánh|thể hiện|tóm tắt|ghi nhận|là|được|đã)\b", re.I)
OPENING = re.compile(r"^(điều này cho thấy|qua đó|từ đó|như vậy|có thể thấy rằng|kết quả cho thấy)\b", re.I)


def caption(text):
    match = CAPTION_RE.match(text)
    if not match:
        return False
    rest = text[match.end():]
    # Nếu không có kiểu Caption, ưu tiên giữ lời dẫn và đoạn có nhiều câu.
    return not ((rest[:1].islower() and REF_VERB.match(rest)) or re.search(r"[.!?](?:\s|$)", rest))


def level(text):
    return len(text)-len(text.lstrip()) if ITEM_RE.match(text.lstrip()) else None


SUBHEAD_RE = re.compile(r"^(?:CHƯƠNG\s+\d+\b|\d+(?:\.\d+)+\.?\s+[^.!?]{2,110})$", re.I)
LOG_LINE_RE = re.compile(r"^(?:L\d+\b|\[\d\d:|[{]|//|[A-Z]:\\|HKLM\\|HKEY_)")

CONNECTOR_OPENERS = (
    "tuy nhiên",
    "do đó",
    "do vậy",
    "vì vậy",
    "vì thế",
    "ngoài ra",
    "bên cạnh đó",
    "hơn nữa",
    "mặt khác",
    "đồng thời",
    "như vậy",
    "tóm lại",
    "ngược lại",
    "cụ thể",
    "chẳng hạn",
    "theo đó",
    "qua đó",
    "từ đó",
    "nhờ đó",
    "nhờ vậy",
    "trong khi đó",
    "trái lại",
    "mặc dù",
    "dù vậy",
)

SENTENCE_CHECKS = [
    (
        re.compile(
            r"^(?:Qua|Với|Trong|Theo|Bằng)\s+[^,;:!?]{2,90}\s+(?:cho thấy|chỉ ra|đã giúp|đã chỉ ra|làm rõ|giúp)\b"
        ),
        "Kiểm tra chủ ngữ đầu câu",
    ),
    (
        re.compile(
            r"\b(của|và|là|đã|các|những|trong|được|với|cho|tại|khi|từ)\s+\1\b",
            re.I,
        ),
        "Có thể lặp từ",
    ),
    (
        re.compile(
            r"\b(?:"
            r"việc thực hiện việc"
            r"|đối ứng tương ứng"
            r"|biên áp dụng"
            r"|biên kiểm chứng"
            r"|biên diễn giải"
            r"|đường kích hoạt dương tính"
            r"|kích hoạt dương tính"
            r"|phổ dấu vết"
            r"|phổ hành vi"
            r"|lớp tín hiệu nền"
            r"|tầng luận giải"
            r"|điểm tựa nhận định"
            r"|ở chiều\s+(?:đối chứng|gia cố|phòng thủ|ngược lại|kiểm chứng|phân tích)"
            r"|truy vết tường minh"
            r")\b",
            re.I,
        ),
        "Xem lại cụm quá trau chuốt / dịch sát (Lớp 3)",
    ),
    (
        re.compile(
            r"\b(?:"
            r"trong kỷ nguyên\s+(?:số|chuyển đổi số)"
            r"|đóng vai trò\s+(?:quan trọng|then chốt|cốt lõi|thiết yếu)"
            r"|một cách\s+(?:rõ ràng|toàn diện|hiệu quả|khách quan|chặt chẽ|minh bạch)"
            r"|tối ưu hóa toàn diện"
            r"|đáng chú ý là"
            r"|không thể phủ nhận"
            r"|bức tranh toàn cảnh"
            r"|nền tảng vững chắc"
            r"|đột phá"
            r"|bài học nghiệp vụ quan trọng"
            r"|ba giá trị thiết thực"
            r"|giá trị thiết thực"
            r"|giá trị thực tiễn rõ rệt"
            r")\b",
            re.I,
        ),
        "Xem lại cụm sáo/tự khen (Lớp 1 — kiểm tra chức năng/căn cứ cụ thể)",
    ),
    (
        re.compile(
            r"\b(?:"
            r"(?<!chưa )(?<!không )(?<!tự )(?<!đủ )(?<!thể )(?<!cần )(?<!muốn )(?<!để )chứng minh"
            r"|khẳng định chắc chắn"
            r"|luôn luôn"
            r"|hoàn toàn chính xác"
            r")\b",
            re.I,
        ),
        "Đối chiếu mức khẳng định với bằng chứng",
    ),
    (
        re.compile(r"\b(?:thực hiện việc tiến hành|cung cấp khả năng cho phép|có thể được nhìn thấy rằng|có khả năng có thể|tiến hành thực hiện quá trình|tại thời điểm mà)\b", re.I),
        "Xem lại văn dịch hoặc từ thừa",
    ),
    (
        re.compile(r"—"),
        "Kiểm tra dấu gạch ngang dài (—) trong văn xuôi (giữ nếu là trích dẫn/chú thích)",
    ),
    (
        re.compile(r"\?"),
        "Kiểm tra câu hỏi (?) trong văn xuôi (giữ nếu là câu hỏi nghiên cứu/khảo sát)",
    ),
]


def split_sentences(text: str) -> list[str]:
    """Tách câu tiếng Việt kỹ thuật, bảo vệ số thập phân, viết tắt và tên tệp/URL."""
    s = text.strip()
    if not s:
        return []
    # Bảo vệ viết tắt học thuật (PGS.TS., ThS., TS., VD., Fig., al., ...)
    s = re.sub(
        r"\b((?:(?:PGS|GS|TS|ThS|TP|KS|BS|VD|Th|Tr|Dr|Mr|Fig|No|Vol|al)\.)+)",
        lambda m: m[0].replace(".", "\ue000"),
        s,
    )
    # Bảo vệ số thập phân, số phiên bản, tên tệp và định danh có dấu chấm (1.2.3, a.txt, ANY.RUN)
    s = re.sub(r"([A-Za-z0-9_])\.([A-Za-z0-9_])", lambda m: m.group(1) + "\ue000" + m.group(2), s)
    s = s.replace("...", "\ue001")
    # Dấu lửng kết thúc câu khi phần tiếp theo bắt đầu bằng chữ hoa.
    s = re.sub(r"(?<=[…\ue001])[ \t]+(?=\S)",
               lambda m: "\n" if s[m.end()].isupper() else m[0], s)
    parts = re.split(r'\n|(?<=[.!?])\s+|(?<=[.!?][”"])\s+', s)
    return [
        p.replace("\ue000", ".").replace("\ue001", "...").strip()
        for p in parts
        if p.strip()
    ]


def read_markdown(path: Path):
    buf, start, fence = [], 0, ""
    for i, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines() + [""], 1):
        t = raw.strip()
        if fence:
            if re.fullmatch(re.escape(fence[0]) + "{" + str(len(fence)) + ",}", t):
                fence = ""
            continue
        marker = re.match(r"^(`{3,}|~{3,})", t)
        if (
            not t
            or marker
            or t.startswith(("#", "|", ">", "---", "!["))
            or ITEM_RE.match(t)
            or END_RE.match(t)
            or INTRO.fullmatch(t)
            or START_RE.fullmatch(t)
            or CAPTION_RE.match(t)
        ):
            if buf:
                yield f"Dòng {start}", " ".join(buf), "body"
                buf = []
            if marker:
                fence = marker[0]
            elif t.startswith("#"):
                yield f"Dòng {i}", t.lstrip("# ").strip(), "heading"
            elif CAPTION_RE.match(t) and not caption(t):
                start = i
                buf.append(t)
            elif t and not t.startswith(("|", ">", "---", "![")):
                indent = len(raw.expandtabs(4)) - len(raw.expandtabs(4).lstrip()) if ITEM_RE.match(t) else 0
                yield f"Dòng {i}", " "*indent+t, "body"
        else:
            if not buf:
                start = i
            buf.append(t)


def read_word(path: Path):
    with zipfile.ZipFile(path) as z:
        body = ET.fromstring(z.read("word/document.xml")).find(NS + "body")
    if body is None:
        raise ValueError("Không đọc được thân văn bản Word")
    for i, block in enumerate(body, 1):
        is_table = block.tag == NS + "tbl"
        paras = list(block.iter(NS + "p")) if is_table else [block]
        for j, para in enumerate(paras, 1):
            if para.tag != NS + "p":
                continue
            style = para.find("./" + NS + "pPr/" + NS + "pStyle")
            sname = style.get(NS + "val", "").lower() if style is not None else ""
            if sname.startswith(("toc", "tableoffigures", "tableoftables", "mucluc", "banghinh", "bangbieu", "danhmuc", "code", "log", "sourcecode")):
                continue
            t = "".join(
                (x.text or "") if x.tag == NS + "t" else " "
                for x in para.iter()
                if x.tag in (NS + "t", NS + "br", NS + "tab")
            )
            t = re.sub(r"\s+", " ", t).strip()
            if not t:
                continue
            num = para.find("./" + NS + "pPr/" + NS + "numPr")
            num_id = num.find(NS+"numId") if num is not None else None
            if num is not None and (num_id is None or num_id.get(NS+"val") != "0"):
                ilvl = num.find(NS+"ilvl")
                value = ilvl.get(NS+"val","0") if ilvl is not None else "0"
                depth = int(value) if value in "012345678" and len(value)==1 else 0
                t = " "*depth + ("" if ITEM_RE.match(t) else "- ") + t
            if is_table:
                kind = "table"
            elif sname.startswith(("heading", "title")):
                kind = "heading"
            elif sname.startswith("caption"):
                kind = "caption"
            else:
                kind = "body"
            loc = f"Bảng khối {i}, đoạn {j}" if is_table else f"Khối {i}"
            yield loc, t, kind


def analyze(path) -> bool:
    path = Path(path)
    ext = path.suffix.lower()
    reader = {".md": read_markdown, ".docx": read_word}.get(ext)
    if not reader:
        raise ValueError("Chỉ hỗ trợ tệp .md và .docx")

    rows = [(loc, unicodedata.normalize("NFC", t), k) for loc, t, k in reader(path)]
    start = 0
    if ext == ".docx":
        intro = next((i for i, (_,t,k) in enumerate(rows) if k != "table" and INTRO.fullmatch(t)), None)
        chapter = next((i for i, (_,t,k) in enumerate(rows) if k != "table" and START_RE.fullmatch(t)
                        and not re.search(r"\s\d+$",t)), 0)
        start = intro if intro is not None else chapter
    last_opener, streak = "", 0
    notes = []
    lines = []
    lengths = []
    local_diffs = []
    staccato_hits = []
    connector_starts = 0
    duoc_cnt = 0
    nom_cnt = 0
    total_tokens = 0
    prose_blocks = 0

    for loc, t, kind in rows[start:]:
        if kind != "table" and END_RE.fullmatch(t):
            break

        # Kiểm tra ký hiệu Markdown sót trong mọi phần thân + bảng + chú thích của .docx
        if ext == ".docx" and re.search(r"`|\*\*|^#{1,6}\s", t):
            notes.append((loc, "Kiểm tra ký hiệu Markdown sót trong Word", t))

        if kind == "table":
            streak = 0
            lines.append((loc, "", None))
            continue

        lines.append((loc, t.strip(), level(t)))
        t = t.strip()
        if kind == "heading" or level(t) is not None:
            streak = 0

        if kind == "heading":
            if re.search(r"[.:?]$", t):
                notes.append((loc, "Đề mục có dấu câu cuối (.:?)", t))
            continue

        # Bỏ chú thích Hình/Bảng (kể cả chuẩn KMA không có dấu chấm sau số), mục ngắn không style, dòng log
        if (
            kind == "caption"
            or START_RE.fullmatch(t)
            or INTRO.fullmatch(t)
            or caption(t)
            or SUBHEAD_RE.match(t)
            or LOG_LINE_RE.match(t)
        ):
            streak = 0
            continue

        clean = ITEM_RE.sub("", t)
        clean = re.sub(r"`[^`]+`|https?://\S+", "…", clean)
        sents = split_sentences(clean)
        if not sents:
            continue

        opener = OPENING.match(clean) if level(t) is None else None
        key = opener[1].lower() if opener else ""
        streak = streak+1 if key and key == last_opener else int(bool(key))
        last_opener = key
        if streak == 3:
            notes.append((loc, "Ba đoạn liên tiếp mở đầu giống nhau, xem lại liên kết", clean))
        prose_blocks += 1
        block_lens = []
        for s in sents:
            w = len(s.split())
            block_lens.append(w)
            lengths.append(w)
            total_tokens += w

            low = s.lower().strip()
            if any(low.startswith(c) for c in CONNECTOR_OPENERS):
                connector_starts += 1
            duoc_cnt += len(re.findall(r"\bđược\b", low))
            nom_cnt += len(re.findall(r"\b(?:việc|sự|quá trình|tính)\b", low))

            for pattern, label in SENTENCE_CHECKS:
                if pattern.search(s):
                    notes.append((loc, label, s))

            if len(re.findall(r"\bviệc\b", s, re.I)) > 1:
                notes.append((loc, 'Nhiều hơn 1 từ "việc" trong cùng một câu', s))

            if w > 55:
                notes.append((loc, f"Câu dài ({w} đơn vị), kiểm tra quan hệ giữa các vế", s))

        for k in range(len(block_lens) - 1):
            local_diffs.append(abs(block_lens[k + 1] - block_lens[k]))
        begin = 0
        for k, size in enumerate(block_lens + [16]):
            if size > 15:
                if k - begin >= 3:
                    chain_txt = " ".join(sents[begin:k])
                    staccato_hits.append((loc, chain_txt))
                    notes.append((loc, f"Chuỗi >=3 câu ngắn liên tiếp ({k-begin} câu), xem lại mạch nối", chain_txt))
                begin = k+1

    for i, (loc, t, _) in enumerate(lines):
        m = LEAD_RE.search(t)
        if not m:
            continue
        raw_num = m[1].lower()
        expected = VN_NUM[raw_num] if raw_num in VN_NUM else int(raw_num)
        j = i + 1
        if j >= len(lines) or lines[j][2] is None:
            continue
        base = lines[j][2]
        count = 0
        while j < len(lines) and lines[j][2] is not None and lines[j][2] >= base:
            if lines[j][2] == base:
                count += 1
            j += 1
        if count != expected:
            notes.append((loc, f"Câu dẫn ghi {expected}, nhận diện {count} mục liền sau", t))

    print("=" * 74)
    print(f"VI-THESIS-EDITOR v2.4 (Rà sơ bộ, chỉ đọc) — {path.name}")
    print("=" * 74)
    print(
        f"Phạm vi văn xuôi: {prose_blocks} đoạn | {len(lengths)} câu ước tính | "
        f"{total_tokens} đơn vị cách trắng"
    )
    if rows:
        print(f"Bắt đầu đọc tại {rows[start][0]}")
    if lengths:
        avg = statistics.mean(lengths)
        med = statistics.median(lengths)
        sd = statistics.stdev(lengths) if len(lengths) > 1 else 0.0
        burst = statistics.mean(local_diffs) if local_diffs else 0.0
        n = len(lengths)
        p15 = 100.0 * sum(1 for x in lengths if x <= 15) / n
        p16_35 = 100.0 * sum(1 for x in lengths if 16 <= x <= 35) / n
        p36_45 = 100.0 * sum(1 for x in lengths if 36 <= x <= 45) / n
        p45 = 100.0 * sum(1 for x in lengths if x > 45) / n
        conn_pct = 100.0 * connector_starts / n
        duoc_1k = 1000.0 * duoc_cnt / max(1, total_tokens)
        nom_1k = 1000.0 * nom_cnt / max(1, total_tokens)

        print(
            f"Mô tả nhịp câu (không phải điểm AI): TB={avg:.1f} | Trung vị={med:.1f} | "
            f"StDev={sd:.1f} | Biến thiên cục bộ={burst:.1f}"
        )
        print(
            f"Phân bố độ dài: <=15: {p15:.1f}% | 16–35: {p16_35:.1f}% | "
            f"36–45: {p36_45:.1f}% | >45: {p45:.1f}% | Chuỗi >=3 câu ngắn: {len(staccato_hits)}"
        )
        print(
            f"Liên kết & từ ngữ: Mở câu từ nối={conn_pct:.1f}% | "
            f"'được'={duoc_1k:.1f}/1k | việc/sự/quá trình/tính={nom_1k:.1f}/1k"
        )
        # Mô tả trung tính, không tự quy kết nguyên nhân từ tần suất.
        if total_tokens >= 400:
            if duoc_1k < 5.0:
                print(
                    "  [Lưu ý mô tả] Tần suất 'được' dưới 5/1k. Không thêm từ để đạt tỷ lệ."
                )
            if avg < 18.0:
                print("  [Lưu ý mô tả] Độ dài câu TB rất ngắn (<18) — kiểm tra đoạn văn có bị chặt khúc không.")
            elif avg > 32.0:
                print("  [Lưu ý mô tả] Trung bình trên 32 đơn vị/câu. Tóm tắt có thể cô đọng nhiều ý. Chỉ tách khi khó theo dõi.")
    else:
        print("Chưa đọc được văn xuôi. Kiểm tra phạm vi thủ công.")

    print(f"\nTổng cộng {len(notes)} gợi ý cần đọc lại trong ngữ cảnh:")
    for loc, label, snippet in notes:
        print(f"  {loc} | {label} | {snippet[:150]}")
    print()
    return bool(lengths)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        sys.exit("Cách dùng: python scripts/check_vi_style.py <tệp.md|tệp.docx> ...")
    status = 0
    for file in sys.argv[1:]:
        try:
            if not analyze(file):
                status = 1
        except (OSError, ValueError, ET.ParseError, zipfile.BadZipFile, KeyError) as error:
            print(f"{file} | Không đọc được | {error}", file=sys.stderr)
            status = 1
    sys.exit(status)
