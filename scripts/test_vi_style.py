"""Unit tests cho check_vi_style.py v2.4. Chạy bằng: python -B scripts/test_vi_style.py"""

from contextlib import redirect_stdout
import io
from pathlib import Path
import tempfile
import unicodedata
import unittest
import zipfile

from check_vi_style import NS, analyze, split_sentences


class TestViStyleChecker(unittest.TestCase):
    def run_check(self, content: str, word: bool = False) -> str:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / ("test.docx" if word else "test.md")
            if word:
                with zipfile.ZipFile(path, "w") as archive:
                    archive.writestr(
                        "word/document.xml",
                        f'<w:document xmlns:w="{NS[1:-1]}"><w:body>{content}</w:body></w:document>',
                    )
            else:
                path.write_text(content, encoding="utf-8")
            original = path.read_bytes()
            out = io.StringIO()
            with redirect_stdout(out):
                analyze(path)
            # Bảo đảm công cụ chỉ đọc, không thay đổi tệp gốc
            self.assertEqual(path.read_bytes(), original)
            return out.getvalue()

    def test_short_sentences_and_staccato(self):
        report = self.run_check("Đã xong. Tệp rỗng. Thử lại.")
        self.assertIn("3 câu ước tính", report)
        self.assertIn("Chuỗi >=3 câu ngắn liên tiếp", report)

    def test_abbreviations_decimals_and_filenames(self):
        sents = split_sentences("PGS.TS. An đọc tệp a.txt phiên bản 1.2.3 trên ANY.RUN. Đã xong.")
        self.assertEqual(len(sents), 2)

    def test_context_valid_sentences_no_false_positive(self):
        report = self.run_check(
            "Trong lần thử thứ hai, kết quả cho thấy tệp cấu hình đọc được. "
            "Muốn xác định vai trò của phép kiểm trong kịch bản này, cần chứng minh mẫu dùng tên đó để chọn nhánh. "
            "Điều này chưa chứng minh lỗi."
        )
        self.assertIn("Tổng cộng 0 gợi ý", report)

    def test_nfd_subjectless_detected(self):
        report = self.run_check(unicodedata.normalize("NFD", "Qua Bảng 2.1 cho thấy có lỗi."))
        self.assertIn("Kiểm tra chủ ngữ", report)

    def test_tier1_and_tier3_ai_tells_detected(self):
        report = self.run_check(
            "Ở chiều đối chứng, cần đặt thực nghiệm trong bốn biên áp dụng để thu đủ phổ dấu vết. "
            "Kết quả mang lại ba giá trị thiết thực và bài học nghiệp vụ quan trọng."
        )
        self.assertIn("Lớp 3", report)
        self.assertIn("Lớp 1", report)

    def test_tier2_emdash_and_question_flagged_with_context_note(self):
        report = self.run_check("Hệ thống — vốn chạy ổn định — đã dừng. Vì sao mẫu thoát?")
        self.assertIn("dấu gạch ngang dài", report)
        self.assertIn("câu hỏi (?)", report)

    def test_goal_count_mismatch(self):
        report = self.run_check("Mục tiêu gồm ba nội dung:\n- A\n- B")
        self.assertIn("Câu dẫn ghi 3, nhận diện 2 mục liền sau", report)

    def test_code_fence_and_references_ignored(self):
        report = self.run_check("~~~\nvà và\n~~~\nĐọc `và và`.\n\n# Tài liệu tham khảo\nvà và")
        self.assertIn("Tổng cộng 0 gợi ý", report)

    def test_word_kma_captions_not_counted_as_prose(self):
        xml = (
            "<w:p><w:r><w:t>CHƯƠNG 1</w:t></w:r></w:p>"
            "<w:p><w:r><w:t>Bảng 3.6 Phạm vi thu dữ liệu trình điều khiển kernel `loaded_drivers`</w:t></w:r></w:p>"
            "<w:p><w:r><w:t>Hình 3.1 Kiến trúc chương trình thực nghiệm</w:t></w:r></w:p>"
            "<w:p><w:r><w:t>Tệp đã đã được mở thành công trên máy thử.</w:t></w:r></w:p>"
            "<w:tbl><w:tr><w:tc><w:p><w:r><w:t>**Tên**</w:t></w:r></w:p></w:tc></w:tr></w:tbl>"
        )
        report = self.run_check(xml, word=True)
        self.assertIn("1 câu ước tính", report)
        self.assertIn("Có thể lặp từ", report)
        self.assertIn("Kiểm tra ký hiệu Markdown", report)

    def test_overclaiming_detected(self):
        report = self.run_check("Thử nghiệm này chứng minh hệ thống hoàn toàn chính xác.")
        self.assertIn("Đối chiếu mức khẳng định với bằng chứng", report)

    def test_multiple_viec_in_one_sentence(self):
        report = self.run_check("Trong việc kiểm tra, việc đọc tệp giúp hoàn tất quy trình.")
        self.assertIn('Nhiều hơn 1 từ "việc"', report)

    def test_heading_trailing_punctuation(self):
        report = self.run_check("## 2.1. Tổng quan về sandbox:\n\nNội dung cơ bản của chương này.")
        self.assertIn("Đề mục có dấu câu cuối", report)



    def test_reference_prose(self):
        text = "Bảng 1.2 liệt kê các tệp. Tệp đã đã mở."
        self.assertIn("2 câu ước tính", self.run_check(text))
        self.assertIn("Có thể lặp từ", self.run_check(f"<w:p><w:r><w:t>{text}</w:t></w:r></w:p>",True))

    def test_caption_and_following_line(self):
        out = self.run_check("Bảng 3.7 Tổng hợp số đo\nDữ liệu đã đã lưu.")
        self.assertIn("1 câu ước tính",out)
        self.assertIn("Dòng 2 | Có thể lặp từ",out)

    def test_explicit_caption(self):
        xml = '<w:p><w:pPr><w:pStyle w:val="Caption"/></w:pPr><w:r><w:t>Hình 1.1 minh họa mô hình.</w:t></w:r></w:p>'
        self.assertIn("0 câu ước tính",self.run_check(xml,True))

    def test_intro_after_contents(self):
        xml = "".join(f"<w:p><w:r><w:t>{t}</w:t></w:r></w:p>" for t in
                      ["Chương 1. Tổng quan 1","Mục mục đã đã ghi","Lời nói đầu","Đã lưu."])
        out = self.run_check(xml,True)
        self.assertIn("Bắt đầu đọc tại Khối 3",out)
        self.assertNotIn("Có thể lặp từ",out)

    def test_nested(self):
        self.assertNotIn("Câu dẫn ghi",self.run_check("Gồm hai mục tiêu:\n- A\n  - phụ\n- B"))

    def test_word_nested(self):
        xml = "<w:p><w:r><w:t>Gồm hai mục tiêu:</w:t></w:r></w:p>"
        xml += "".join(f'<w:p><w:pPr><w:numPr><w:ilvl w:val="{i}"/></w:numPr></w:pPr><w:r><w:t>Mục</w:t></w:r></w:p>' for i in [0,1,0])
        self.assertNotIn("Câu dẫn ghi",self.run_check(xml,True))

    def test_single_item(self):
        self.assertIn("nhận diện 1 mục", self.run_check("Gồm ba mục tiêu:\n- A"))

    def test_subjectless_giup(self):
        self.assertIn("Kiểm tra chủ ngữ",self.run_check("Với cấu trúc hai giai đoạn giúp giảm chi phí."))
        self.assertNotIn("Kiểm tra chủ ngữ",self.run_check("Với cấu trúc này, bộ đệm giúp giảm chi phí."))

    def test_sequence(self):
        self.assertEqual(1,self.run_check("Đã đọc. Đã ghi. Đã lưu. Đã đóng. Đã xong.").count("Chuỗi >=3 câu ngắn liên tiếp"))

    def test_appendix(self):
        for marker in ["PHỤ LỤC A. DỮ LIỆU","Phụ lục 2 – Số đo","Phụ lục B: Bảng"]:
            self.assertNotIn("Có thể lặp từ",self.run_check("Đã lưu.\n\n"+marker+"\nđã đã."))

    def test_translation(self):
        self.assertIn("văn dịch",self.run_check("Công cụ cung cấp khả năng cho phép đọc tệp."))
        self.assertNotIn("văn dịch",self.run_check("Chương trình đọc được tệp."))

    def test_openings(self):
        self.assertIn("Ba đoạn",self.run_check("Từ đó, chọn A.\n\nTừ đó, chọn B.\n\nTừ đó, chọn C."))
        self.assertNotIn("Ba đoạn",self.run_check("Từ đó, chọn A.\n\nTừ đó, chọn B.\n\n# Phần hai\nTừ đó, chọn C."))


    def test_ellipsis(self):
        for sep in ("…","..."):
            self.assertEqual(len(split_sentences("Đã lưu"+sep+" Đã xong.")),2)
            self.assertEqual(len(split_sentences("Các tệp"+sep+" đều trống.")),1)

    def test_corpus_normalization(self):
        from corpus_stats import measure
        raw = "Tệp được lưu. Máy tính ghi quá trình."
        a = measure("X",raw)
        self.assertEqual(a,measure("X",unicodedata.normalize("NFD",raw.replace(" ","\n "))))
        self.assertEqual((a["lengths"], a["duoc"], a["terms"]),([3,5],1,2))

    def test_pooled_average(self):
        from corpus_stats import measure, summarize
        stats = summarize([measure("X","A. B."),measure("Y","A B C D.")])
        self.assertEqual(stats[:5], (2,3,6,2,1))

    def test_changed_source(self):
        from corpus_stats import measure, verify
        with self.assertRaises(ValueError):
            verify([measure("X","Tệp A.")],[measure("X","Tệp B.")])

    def test_reference_counts(self):
        import json
        from corpus_stats import DATA, examples, verify, summarize
        data = json.loads(DATA.read_text(encoding="utf8"))
        verify(data["EX"], examples())
        for name, expected in {"CTU":(23,142,4582),"HUST":(6,67,2359),
                               "KMA":(134,346,8805),"EX":(15,46,1367)}.items():
            self.assertEqual(summarize(data[name])[:3], expected)

    def test_issue_markup(self):
        from corpus_stats import issue
        html = '<h3 class="media-heading"><a href="/article/view/12"></a></h3><div class="article-abstract">A &amp; B.</div>'
        row, = list(issue(html))
        self.assertEqual((row["id"],row["lengths"]),("CTU-12",[3]))

    def test_new_list_lead(self):
        self.assertIn("nhận diện 2 mục",self.run_check("Đồ án đặt ra bốn mục tiêu chính:\n- A\n- B"))
        self.assertNotIn("Câu dẫn ghi",self.run_check("Đồ án đặt ra hai mục tiêu:\n- A\n- B"))


class TestEditComparison(unittest.TestCase):
    def flags(self,a,b):
        from compare_edits import changes
        return [label for label,_,_ in changes(a,b)]

    def test_examples(self):
        from corpus_stats import ROOT
        content = (ROOT/"references"/"edit-review.md").read_text(encoding="utf8")
        rows = [row.strip("| ").split(" | ") for row in content.splitlines() if row.startswith("| [HUST-")]
        self.assertEqual(len(rows),6)
        for source,mode,a,b,note in rows:
            with self.subTest(source=source):
                self.assertEqual(mode=="Giữ",a==b)
                self.assertEqual(self.flags(a,b),[])
                self.assertTrue(note)

    def test_quantities(self):
        for a,b in [("1,5 giây","1,5 ms"),("≥ 50%"," > 50%"),("5%","5 điểm phần trăm"),("1 MB","1 Mb"),("12 mẫu","21 mẫu")]:
            with self.subTest(a=a):
                self.assertIn("Số, đơn vị hoặc dấu so sánh",self.flags(a,b))

    def test_names(self):
        for a,b in [("session_id","session_idx"),("v2.3.1","v2.3.2"),("NS2","NS3"),("A.txt","A.csv"),("GetValue","SetValue")]:
            self.assertIn("Tên kỹ thuật",self.flags(a,b))

    def test_scope(self):
        for a,b in [("Chưa ghi nhận.","Không ghi nhận."),("Sau khi thay đổi","Nhờ thay đổi"),("Đồ án sẽ xây dựng","Đồ án đã xây dựng"),("ba nội dung","bốn mục tiêu")]:
            self.assertTrue(self.flags(a,b))

    def test_order(self):
        self.assertTrue(any("đổi thứ tự" in l for l in self.flags("Bảng 1.2 và Hình 3.4","Hình 3.4 và Bảng 1.2")))

    def test_duplicate_citation(self):
        self.assertIn("Dẫn chiếu",self.flags("[1] và [1]","[1]"))

    def test_scope_movement(self):
        self.assertIn("Đổi vị trí từ giới hạn",self.flags("Chỉ máy A gửi dữ liệu.","Máy A chỉ gửi dữ liệu."))
        self.assertNotIn("Đổi vị trí từ giới hạn",self.flags("Chỉ đọc.","Máy chỉ đọc."))

    def test_unflagged_edit_visible(self):
        from compare_edits import compare
        blocks = list(compare([("A","Máy gửi dữ liệu cho người dùng.")],[("B","Người dùng gửi dữ liệu cho máy.")]))
        self.assertEqual(len(blocks),1)
        self.assertFalse(blocks[0][2])

    def test_added_and_removed(self):
        from compare_edits import compare
        a=[("1","A"),("2","B")]
        for x,y in [(a,a[:1]),(a[:1],a)]:
            self.assertEqual(list(compare(x,y))[0][2][0][0],"Thêm hoặc bỏ nguyên đoạn")

    def test_table_and_normalization(self):
        from compare_edits import read_rows,compare
        with tempfile.TemporaryDirectory() as d:
            a,b = Path(d)/"a.md",Path(d)/"b.docx"
            a.write_text(unicodedata.normalize("NFD","Tệp số 2."),encoding="utf8")
            with zipfile.ZipFile(b,"w") as z:
                z.writestr("word/document.xml",f'<w:document xmlns:w="{NS[1:-1]}"><w:body><w:tbl><w:tr><w:tc><w:p><w:r><w:t>Tệp </w:t></w:r><w:r><w:t>số 2.</w:t></w:r></w:p></w:tc></w:tr></w:tbl></w:body></w:document>')
            before = a.read_bytes(),b.read_bytes()
            self.assertEqual(read_rows(b)[0][1],"Tệp số 2.")
            self.assertFalse(list(compare(read_rows(a),read_rows(b))))
            self.assertEqual(before,(a.read_bytes(),b.read_bytes()))

    def test_toc_skipped_by_default_and_included_with_flag(self):
        from compare_edits import read_rows
        xml = (
            f'<w:document xmlns:w="{NS[1:-1]}"><w:body>'
            '<w:p><w:pPr><w:pStyle w:val="TOC1"/></w:pPr><w:r><w:t>Chương 1 10</w:t></w:r></w:p>'
            '<w:p><w:pPr><w:pStyle w:val="Mucluc3"/></w:pPr><w:r><w:t>1.3.2. ANY.RUN 11</w:t></w:r></w:p>'
            '<w:p><w:pPr><w:pStyle w:val="Banghinhminhhoa"/></w:pPr><w:r><w:t>Hình 2.7 Mô hình 19</w:t></w:r></w:p>'
            '<w:p><w:r><w:t>Nội dung thân bài.</w:t></w:r></w:p>'
            '</w:body></w:document>'
        )
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "toc.docx"
            with zipfile.ZipFile(p, "w") as z:
                z.writestr("word/document.xml", xml)
            self.assertEqual([t for _, t in read_rows(p)], ["Nội dung thân bài."])
            self.assertEqual(len(read_rows(p, include_toc=True)), 4)


if __name__ == "__main__":
    unittest.main()
