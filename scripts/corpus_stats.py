"""Tính lại thống kê từ số đếm. Không tải mạng, không ghi vào nguồn."""
import argparse
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
import statistics
import unicodedata

from check_vi_style import split_sentences

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "references" / "corpus-counts.json"


def normalize(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


def measure(key, text):
    text = normalize(text)
    sentences = split_sentences(text)
    if not sentences:
        raise ValueError("Mẫu trống: " + key)
    return dict(id=key, sha256=sha256(text.encode()).hexdigest(),
                lengths=[len(s.split()) for s in sentences],
                duoc=len(re.findall(r"\bđược\b", text, re.I)),
                terms=len(re.findall(r"\b(?:việc|sự|quá trình|tính)\b", text, re.I)))


def issue(html):
    for part in html.split('class="media-heading"')[1:]:
        key = re.search(r'article/view/(\d+)', part)
        body = re.search(r'class="article-abstract">(.*?)</div>', part, re.S)
        if not key or not body or "<" in body[1]:
            raise ValueError("Kiểm tra lại cấu trúc HTML của số chuyên đề")
        yield measure("CTU-" + key[1], unescape(body[1]))


def kma(text):
    for line in text.splitlines():
        row = line.split("\t", 2)
        if len(row) != 3 or row[1] != "p" or not row[0].isdigit():
            continue
        t = normalize(row[2])
        if (120 < int(row[0]) < 483 and len(t.split()) >= 12
                and t.endswith(".") and not re.match(r"^(Hình|Bảng)\s+\d", t)):
            yield measure("KMA-" + row[0], t)


def examples():
    source = (ROOT / "references" / "vi-tech-prose-corpus.md").read_text(encoding="utf8")
    for key, text in re.findall(r'^> \*\*Mẫu ([A-E]\d+).*\n> \*"(.*)"\*', source, re.M):
        yield measure("EX-" + key, text)


def summarize(rows):
    numbers = [n for row in rows for n in row["lengths"]]
    if not numbers or any(type(n) is not int or n <= 0 for n in numbers):
        raise ValueError("Độ dài câu không hợp lệ")
    total = sum(numbers)
    return (len(rows), len(numbers), total, total/len(numbers), statistics.median(numbers),
            1000*sum(r["duoc"] for r in rows)/total,
            1000*sum(r["terms"] for r in rows)/total)


def verify(expected, actual):
    rows = list(actual)
    if expected != rows:
        raise ValueError("Nguồn hoặc quy tắc tách câu đã thay đổi, cần đối chiếu lại")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ctu", type=Path, help="HTML số chuyên đề năm 2017")
    parser.add_argument("--kma", type=Path, help="Bản trích reference-body.txt")
    parser.add_argument("--text", nargs=2, metavar=("ID", "TXT"), help="Đối chiếu một mẫu UTF-8")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf8"))
    rows = [r for group in data.values() for r in group]
    if len({r["id"] for r in rows}) != len(rows) or len({r["sha256"] for r in rows}) != len(rows):
        raise ValueError("Trùng mã hoặc trùng mẫu")
    verify(data["EX"], examples())
    print("Nhóm | mẫu | câu | đơn vị | TB | trung vị | được/1k | nhóm từ/1k")
    for group, items in data.items():
        print(group, "|", "{} | {} | {} | {:.2f} | {:g} | {:.2f} | {:.2f}".format(*summarize(items)))
    if args.ctu:
        verify(data["CTU"], issue(args.ctu.read_text(encoding="utf-8-sig")))
        print("Khớp HTML của CTU")
    if args.kma:
        verify(data["KMA"], kma(args.kma.read_text(encoding="utf-8-sig")))
        print("Khớp bản trích KMA")
    if args.text:
        name, path = args.text
        verify([r for r in rows if r["id"] == name],
               [measure(name, Path(path).read_text(encoding="utf-8-sig"))])
        print("Khớp", name)


if __name__ == "__main__":
    main()
