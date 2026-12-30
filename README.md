# vi-thesis-editor

**Skill biên tập đồ án, khóa luận và báo cáo kỹ thuật tiếng Việt · v2.4**

Dùng với Codex để biên tập từng đoạn hoặc chạy các công cụ Python độc lập để rà tệp Word (`.docx`) và Markdown (`.md`). Skill tập trung vào báo cáo CNTT và An toàn thông tin, đặc biệt là cách diễn giải kết quả thực nghiệm.

Ví dụ, câu “Chương trình đọc được tệp” cho biết thao tác đã thành công hoặc có thể thực hiện được. Bỏ chữ “được” có thể làm mất ý này. Khi biên tập, hãy giữ câu đã rõ nghĩa và chỉ sửa phần gây vướng cho người đọc.

## Chọn cách dùng

| Bạn muốn | Bắt đầu từ |
|---|---|
| Sửa văn phong, ngữ pháp hoặc mạch lập luận | [Cài skill cho Codex](#codex) |
| Tìm câu cần xem lại trong một bản thảo | [Rà tệp bằng Python](#python) |
| Kiểm tra số liệu và trích dẫn sau khi sửa | [So sánh hai phiên bản](#compare) |
| Xem nguồn và kiểm tra cách tính thống kê | [Ngữ liệu và kiểm thử](#tests) |

<a id="codex"></a>
## 1. Cài skill cho Codex

Chọn **một** trong hai cách dưới đây. Các lệnh dùng Git và chạy được trong PowerShell, Bash hoặc Zsh.

**Dùng cho một dự án** — mở terminal tại thư mục gốc dự án rồi chạy

```sh
git clone https://github.com/idknot08/vi-thesis-editor.git .agents/skills/vi-thesis-editor
```

**Dùng cho mọi dự án của tài khoản hiện tại** — chạy

```sh
git clone https://github.com/idknot08/vi-thesis-editor.git "$HOME/.agents/skills/vi-thesis-editor"
```

Nếu chưa cài Git, [tải ZIP](https://github.com/idknot08/vi-thesis-editor/archive/refs/heads/main.zip), giải nén và đổi tên thư mục thành `vi-thesis-editor`. Đặt thư mục đó vào một trong hai vị trí trên. Kiểm tra đường dẫn cuối cùng là `.agents/skills/vi-thesis-editor/SKILL.md` và không có thêm thư mục `vi-thesis-editor-main` ở giữa.

Trong Codex CLI hoặc tiện ích IDE, gõ `$` rồi chọn `vi-thesis-editor`. Nếu chưa thấy, mở lại Codex và kiểm tra vị trí cài theo [hướng dẫn chính thức của Codex](https://developers.openai.com/codex/skills/).

### Ví dụ yêu cầu

Thay tên tệp và số mục bằng nội dung trong dự án của bạn.

**Chỉ nhận xét**

> Dùng $vi-thesis-editor đọc mục 2.1 trong “bao-cao.docx”. Chỉ ra câu khó hiểu, giải thích vì sao và đề xuất cách sửa. Giữ nguyên tệp.

**Biên tập trên bản sao**

> Dùng $vi-thesis-editor sửa phần thảo luận trong “bao-cao.docx” và lưu thành “bao-cao-da-sua.docx”. Giữ nguyên bản gốc, bảng, số liệu, đơn vị và trích dẫn. Đánh dấu riêng những nhận định cần thêm bằng chứng.

**Kiểm tra sau biên tập**

> Dùng $vi-thesis-editor so sánh “truoc.docx” với “sau.docx”. Tìm các chỗ thay đổi chủ thể, số liệu, phạm vi phủ định hoặc biến giả thuyết thành kết luận. Trích hai câu tương ứng để tôi kiểm tra.

Khi đã cài bằng Git, cập nhật từ thư mục chứa `SKILL.md` bằng `git pull --ff-only`.

<a id="python"></a>
## 2. Rà tệp bằng Python

Cần **Python 3.9 trở lên**. Các script chỉ dùng thư viện chuẩn, đọc tệp cục bộ và in kết quả ra terminal. Bạn có thể dùng chúng độc lập với Codex. Không cần cài gói bằng pip.

Mở terminal tại thư mục chứa `SKILL.md`. Ví dụ, nếu cài theo dự án, từ thư mục gốc dự án chạy `cd .agents/skills/vi-thesis-editor`. Trên Windows có thể thay `python` bằng `py -3`, trên macOS hoặc Linux có thể dùng `python3`.

```sh
python --version
python -B scripts/test_vi_style.py
```

Sau khi bộ kiểm thử báo `OK`, thay đường dẫn mẫu bằng đường dẫn thực tế tới tệp. Có thể truyền nhiều tệp cùng lúc.

```sh
python -B scripts/check_vi_style.py "D:/DoAn/bao-cao.docx"
python -B scripts/check_vi_style.py "chuong-1.md" "chuong-2.md"
```

Ví dụ, nếu câu dẫn ghi “Đồ án đặt ra ba mục tiêu” nhưng danh sách bên dưới chỉ có hai ý, hãy kiểm tra đề cương và cấp danh sách trước khi sửa số đếm. Tương tự, một câu dài vẫn có thể rõ nghĩa.

- **Dòng** chỉ vị trí trong Markdown. **Khối** chỉ thứ tự phần tử trong thân tài liệu Word. Khi cần tìm trong Word, dùng một cụm từ từ đoạn được trích.
- Kiểm tra điểm bắt đầu đọc. Mục lục, chú thích, tiêu đề và bảng có thể bị nhận diện sai nếu tài liệu dùng kiểu đoạn riêng.
- Số đơn vị cách trắng chỉ mô tả độ dài. Công cụ không xác định văn bản do người hay AI viết.

<a id="compare"></a>
## 3. So sánh hai phiên bản

Đặt bản gốc trước, bản đã sửa sau. Nên so sánh hai bản cùng định dạng và cùng phạm vi nội dung.

```sh
python -B scripts/compare_edits.py "truoc.docx" "sau.docx"
python -B scripts/compare_edits.py "truoc.docx" "sau.docx" --all
python -B scripts/compare_edits.py "truoc.docx" "sau.docx" --include-toc --all
```

| Tùy chọn | Nội dung hiển thị |
|---|---|
| Mặc định | Các vùng thay đổi cần kiểm tra theo quy tắc. Bỏ qua các kiểu mục lục và danh mục hình, bảng Word đã nhận diện. |
| `--all` | Hiện cả phần văn bản trước và sau ở mọi vùng thay đổi trong phạm vi đọc. |
| `--include-toc` | Tính cả mục lục và danh mục Word. Có thể kết hợp với `--all`. |

Ví dụ, “chưa ghi nhận lỗi” và “không có lỗi” khác nhau về mức độ chắc chắn. Đọc lại dữ liệu gốc để quyết định giữ câu nào. Công cụ có thể bỏ sót dấu so sánh viết liền biến, đơn vị ít gặp hoặc thay đổi vai trò bên gửi và bên nhận. Xem [sáu ví dụ đối chiếu](references/edit-review.md).

**Quyền riêng tư.** Nên lưu báo cáo ở ngoài thư mục repo. Kết quả rà soát có thể chứa đoạn trích, tên riêng và dữ liệu thực nghiệm. Kiểm tra kỹ trước khi đăng ảnh terminal hoặc gửi báo lỗi công khai.

<a id="tests"></a>
## 4. Ngữ liệu và kiểm thử

```sh
python -B scripts/corpus_stats.py
python -B scripts/test_vi_style.py
```

Lệnh đầu tính thống kê theo từng nhóm từ số đếm đã lưu và đối chiếu lại các trích đoạn minh họa đi kèm. Xem [nguồn, cách chọn mẫu và cách kiểm tra với tài liệu gốc](references/vi-tech-prose-corpus.md). Lệnh thứ hai chạy bộ kiểm thử. Mã thoát thành công cho biết công cụ đã chạy xong. Vẫn cần kiểm tra thủ công công thức, hình, bố cục trang, nguồn trích dẫn và ý nghĩa của từng nhận định.

## Tài liệu tra cứu

- [Hướng dẫn chính của skill](SKILL.md)
- [Cách viết từng phần của đồ án](references/section-playbooks.md)
- [Ngữ pháp và liên kết đoạn](references/vietnamese-grammar.md)
- [Ví dụ câu cần sửa và câu nên giữ](references/ai-tells-vi-blacklist.md)
- [Thuật ngữ Anh–Việt](references/terminology-glossary.md)
- [Hình thức và dẫn chiếu trong Word](references/kma-formatting-rules.md) — ưu tiên mẫu áp dụng cho đúng trường, khoa và khóa học.
