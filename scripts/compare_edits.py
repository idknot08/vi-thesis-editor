"""Đối chiếu hai bản thảo cục bộ. Chỉ đọc văn bản, không đánh giá tương đương ngữ nghĩa."""
import argparse
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile

from check_vi_style import NS

RULES = {
    "Dẫn chiếu": re.compile(r"\[(?:\d+[\s,;–-]*)+\]|\b(?:Hình|Bảng|mục|Phụ lục)\s+(?:[A-ZĐ]\.)?\d+(?:\.\d+)*\b|\bphụ lục\s+[A-ZĐ]\b", re.I),
    "Số, đơn vị hoặc dấu so sánh": re.compile(
        r"(?<!\w)(?:[<>≤≥=≈!]{1,2}\s*)?[+−-]?\d+(?:[.,]\d+)*(?:\s*(?:%|‰|°C|điểm phần trăm|"
        r"(?:[munµμ]?s|giây|phút|giờ|[KMGT]i?[Bb]|[kMG]?Hz|bit|byte|lần|phiên|mẫu|tệp|vòng)\b))?"),
    "Tên kỹ thuật": re.compile(
        r"\x60[^\x60\n]+\x60|https?://[^\s)]+|[A-Za-z]:\\[^\s,;]+|"
        r"\b(?:[A-Za-z0-9]+(?:_[A-Za-z0-9]+)+|0x[\da-fA-F]+|[a-fA-F0-9]{32,}|"
        r"v\d+(?:\.\d+)+|[\w-]+\.(?:dll|exe|sys|txt|jsonl?|csv|log|cpp)|"
        r"[A-Z]{2,}(?:\.[A-Z]+)*\d*|[A-Za-z]+[a-z][A-Z][A-Za-z0-9]*|[A-Za-z]+\d+[A-Za-z0-9]*)\b"),
    "Phủ định hoặc phạm vi": re.compile(r"\b(?:không phải tất cả|không còn|không|chưa|chẳng|chỉ|đều|mọi|tất cả|ít nhất|tối đa|duy nhất)\b",re.I),
    "Mức khẳng định hoặc thời điểm": re.compile(r"\b(?:có thể|chắc chắn|khẳng định|chứng minh|dự kiến|đã|sẽ|luôn|có khả năng)\b",re.I),
    "Nhân quả hoặc trình tự": re.compile(r"\b(?:do đó|nhờ|khiến|dẫn đến|gây ra|sau khi|trước khi|vì vậy)\b",re.I),
    "Số viết bằng chữ": re.compile(r"\b(?:một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười)\s+(?:mục tiêu|nội dung|nhóm|chương|bước|phần|lần|phiên|mẫu|tệp|vòng)\b",re.I),
}


TOC_STYLES = ("toc", "tableoffigures", "tableoftables", "mucluc", "banghinh", "bangbieu", "danhmuc")


def read_rows(path, include_toc=False):
    path = Path(path)
    ext = path.suffix.lower()
    if ext == ".md":
        raw = enumerate(path.read_text(encoding="utf-8-sig").splitlines(),1)
        label = "Dòng"
    elif ext == ".docx":
        with zipfile.ZipFile(path) as archive:
            body = ET.fromstring(archive.read("word/document.xml")).find(NS+"body")
        if body is None:
            raise ValueError("Không đọc được thân tệp Word")
        # Duyệt cả đoạn trong bảng, bỏ văn bản đã xóa, tránh lặp hộp văn bản và bỏ mục lục mặc định.
        def content(node):
            for child in node:
                if child.tag in (NS+"p",NS+"del",NS+"moveFrom"):
                    continue
                if child.tag == NS+"t":
                    yield child.text or ""
                elif child.tag in (NS+"tab",NS+"br"):
                    yield " "
                else:
                    yield from content(child)
        def doc_paragraphs():
            for i, p in enumerate(body.iter(NS+"p"), 1):
                if not include_toc:
                    st = p.find("./" + NS + "pPr/" + NS + "pStyle")
                    sname = st.get(NS + "val", "").lower() if st is not None else ""
                    if sname.startswith(TOC_STYLES):
                        continue
                yield i, "".join(content(p))
        raw = doc_paragraphs()
        label = "Đoạn Word"
    else:
        raise ValueError("Chỉ hỗ trợ .md và .docx")
    return [(f"{label} {i}",unicodedata.normalize("NFC",s.strip())) for i,s in raw if s.strip()]


def tokens(rx, text):
    for m in rx.finditer(text):
        val = " ".join(m[0].split())
        yield val.lower() if rx.flags & re.I else val


def changes(a,b):
    # Khi cùng một từ giới hạn được chuyển vị trí, số đếm vẫn giống nhau.
    left_words,right_words = (re.findall(r"\w+", t.casefold()) for t in (a,b))
    for word in ("chỉ","không","chưa","đều"):
        if left_words.count(word)==right_words.count(word)==1:
            i,j = left_words.index(word),right_words.index(word)
            if i!=j and left_words[:i]+left_words[i+1:]==right_words[:j]+right_words[j+1:]:
                yield "Đổi vị trí từ giới hạn", [f"{word} (từ {i+1})"], [f"{word} (từ {j+1})"]
    for label,rx in RULES.items():
        left,right = list(tokens(rx,a)),list(tokens(rx,b))
        if left == right:
            continue
        x,y = Counter(left),Counter(right)
        if x==y:
            yield label+" (đổi thứ tự)",left,right
        else:
            yield label,list((x-y).elements()),list((y-x).elements())


def compare(before,after):
    matcher = SequenceMatcher(None,[t for _,t in before],[t for _,t in after],autojunk=False)
    for tag,i,j,k,l in matcher.get_opcodes():
        if tag=="equal":
            continue
        parts = [(before[i:j],after[k:l])]
        if j-i==l-k:
            parts = [([before[i+n]],[after[k+n]]) for n in range(j-i)]
        for old,new in parts:
            a,b = ("\n".join(t for _,t in group) for group in (old,new))
            flags = list(changes(a,b))
            if not old or not new:
                flags.append(("Thêm hoặc bỏ nguyên đoạn",[],[]))
            yield old,new,flags


def location(rows):
    if not rows:
        return "∅"
    return rows[0][0] if len(rows)==1 else rows[0][0]+" – "+rows[-1][0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("--all",action="store_true",help="In cả thay đổi không khớp quy tắc")
    parser.add_argument("--include-toc",action="store_true",help="Bao gồm cả mục lục và danh mục hình/bảng trong Word")
    args = parser.parse_args()
    old,new = read_rows(args.before,args.include_toc),read_rows(args.after,args.include_toc)
    if not old or not new:
        raise ValueError("Một bản không có văn bản đọc được")
    blocks = list(compare(old,new))
    print(f"{len(blocks)} vùng thay đổi, {sum(bool(f) for _,_,f in blocks)} vùng cần kiểm tra theo quy tắc.")
    for a,b,flags in blocks:
        if not flags and not args.all:
            continue
        print(f"\n{location(a)} → {location(b)}")
        for label,x,y in flags:
            print("  "+label, " | ".join(x) or "∅","→"," | ".join(y) or "∅")
        if args.all:
            for mark,rows in (("-",a),("+",b)):
                for loc,t in rows:
                    print(mark,loc,t)
    print("Vẫn cần đọc đối chiếu chủ thể, phạm vi, trích dẫn và quan hệ giữa các ý.")


if __name__=="__main__":
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        main()
    except (ValueError,OSError,KeyError,zipfile.BadZipFile,ET.ParseError) as exc:
        sys.exit(str(exc))
