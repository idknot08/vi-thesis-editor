# vi-thesis-editor

Skill hỗ trợ biên tập đồ án và báo cáo kỹ thuật tiếng Việt ngành CNTT và An toàn thông tin. Phiên bản 2.4 có hướng dẫn theo từng phần của báo cáo, ví dụ trước và sau khi sửa, cùng các công cụ chỉ đọc để rà bản thảo.

## Dùng với Codex

Đặt thư mục `vi-thesis-editor` trong `.agents/skills/` của dự án. Đọc [SKILL.md](SKILL.md) để xem cách chọn tài liệu tham chiếu. Ví dụ yêu cầu trong Codex

> Dùng $vi-thesis-editor rà phần kết quả thực nghiệm. Giữ nguyên số liệu, trích dẫn và mức độ chắc chắn. Ghi riêng những chỗ cần kiểm chứng.

## Dùng công cụ độc lập

Chạy từ thư mục gốc của repo với Python 3.9 trở lên. Các công cụ dùng thư viện chuẩn.

```sh
python -B scripts/check_vi_style.py "ban-thao.docx"
python -B scripts/compare_edits.py "truoc.docx" "sau.docx" --all
python -B scripts/corpus_stats.py
python -B scripts/test_vi_style.py
```

Hai lệnh đầu nhận tệp Markdown hoặc Word. Khi so sánh Word, công cụ mặc định bỏ qua các kiểu đoạn mục lục và danh mục hình, bảng đã nhận diện. Thêm `--include-toc` nếu cần kiểm tra cả số trang. Tùy chọn `--all` in nội dung thay đổi, có thể chứa dữ liệu riêng tư.

## Cách đọc kết quả

Kiểm tra từng gợi ý trong ngữ cảnh. Công cụ có thể bỏ sót thay đổi chủ thể, đơn vị hoặc ký hiệu trong công thức. Khi sửa Word, kiểm tra riêng định dạng, hình và trường tự động. Các thống kê ngữ liệu chỉ mô tả tập mẫu.

- [Đối chiếu trước và sau](references/edit-review.md)
- [Ngữ pháp và mạch lập luận](references/vietnamese-grammar.md)
- [Nguồn ngữ liệu và phương pháp thống kê](references/vi-tech-prose-corpus.md)
