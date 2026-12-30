# Đối chiếu trước và sau khi biên tập

Mỗi ví dụ dưới đây lấy một câu hoặc vế câu trong phần tóm tắt tiếng Việt của một đồ án. Cột sau là phương án biên tập thử, không phải văn bản tác giả công bố. Không thay đổi trích dẫn trực tiếp trong báo cáo. Sáu mẫu đã có trong tập HUST ở v2.3, nên đây là kiểm thử trên ngữ liệu đã biết.

## Sáu quyết định biên tập

| Nguồn | Quyết định | Trước | Sau | Điều cần bảo toàn |
|---|---|---|---|---|
| [HUST-1](https://users.soict.hust.edu.vn/vannk/WrittingThesis/Intro_Thesis_PhanAnhTuan.pdf) | Chỉnh | Chiến lược bao gồm các khâu phân tích thiết kế, triển khai xây dựng đi đôi với tổ chức tối ưu website. | Chiến lược gồm khâu phân tích thiết kế và khâu triển khai xây dựng song song với việc tổ chức tối ưu website. | Giữ ý các công việc được tiến hành song song. Không tự chuyển thành ba bước nối tiếp. |
| [HUST-2](https://users.soict.hust.edu.vn/vannk/WrittingThesis/Intro_Thesis_NguyenKimDung.pdf) | Chỉnh | Những vấn đề trên yêu cầu, thúc đẩy việc nghiên cứu, xây dựng các mô hình thanh toán giá trị nhỏ. | Những vấn đề trên vừa đặt ra yêu cầu vừa thúc đẩy việc nghiên cứu và xây dựng các mô hình thanh toán giá trị nhỏ. | Dùng hai vế song song để giữ cả yêu cầu lẫn động lực nghiên cứu. |
| [HUST-3](https://users.soict.hust.edu.vn/vannk/WrittingThesis/Intro_Thesis_VoDuyPho.pdf) | Chỉnh | Sau khi nâng cấp lại tiếp tục như cũ. | Sau khi nâng cấp, chu trình này lặp lại. | Câu trước đã nêu quá trình tăng người dùng, quá tải và nâng cấp. Chỉ dùng cách sửa khi giữ cả ngữ cảnh đó. |
| [HUST-4](https://users.soict.hust.edu.vn/vannk/WrittingThesis/Intro_Thesis_TranQuangKhoi.pdf) | Chỉnh | Vấn đề định tuyến là vấn đề cơ bản, có ý nghĩa quan trọng nhất trong nghiên cứu, xây dựng mạng không dây. | Định tuyến là vấn đề cơ bản, có ý nghĩa quan trọng nhất trong nghiên cứu và xây dựng mạng không dây. | Giảm lặp. Giữ nguyên mức so sánh và đánh dấu riêng để kiểm tra căn cứ cho từ “nhất”. |
| [HUST-5](https://users.soict.hust.edu.vn/vannk/WrittingThesis/Intro_Thesis_LuongHuuLong.pdf) | Giữ | đồ án sẽ xây dựng một hệ thống DCS đơn giản mô phỏng trong NS2 | đồ án sẽ xây dựng một hệ thống DCS đơn giản mô phỏng trong NS2 | Trích một vế câu. Giữ “sẽ”, DCS và NS2. Chuyển “sẽ” thành “đã” làm thay đổi tình trạng công việc. |
| [HUST-6](https://users.soict.hust.edu.vn/vannk/WrittingThesis/Intro_Thesis_BuiDuyHung.pdf) | Chỉnh | Do đó cần phải có những kỹ thuật mới để có thể hạn chế những nguy cơ bảo mật này. | Do đó, cần có những kỹ thuật mới để có thể hạn chế những nguy cơ bảo mật này. | Giữ quan hệ với câu trước, tính cần thiết và mức độ có thể. Không nâng “hạn chế” thành “loại bỏ”. |

## Đọc một cặp bản thảo

1. Xác định đúng bản gốc và phạm vi được phép sửa. Dùng cùng định dạng và cùng phần nội dung nếu có thể. Đối với trích đoạn trong chat, so trực tiếp từng ý. Không cần tạo tệp chỉ để chạy công cụ.
2. Chạy `python -B scripts/compare_edits.py "truoc.docx" "sau.docx"` từ thư mục skill. Thêm `--all` để hiện cả vùng thay đổi không khớp mẫu. Đầu ra có thể chứa văn bản riêng tư. Không đưa đầu ra nguyên văn vào bản nộp.
3. Mở đúng hai đoạn. Đọc lại câu trước nếu có “điều này”, “như cũ” hoặc “do đó”. Xác định chủ thể, tác động, đối tượng, điều kiện, đơn vị và nguồn của từng nhận định. Đọc ngược để tìm ý đã mất. Khi chuyển trích dẫn sang câu khác, xác nhận nó vẫn hỗ trợ đúng mệnh đề.
4. Giữ thay đổi có lý do. Nếu phép sửa làm thay đổi một dữ kiện chưa được xác nhận, khôi phục cách viết gốc ở chỗ đó và ghi chú riêng. Nếu nhận xét yêu cầu sửa số mục tiêu, đếm danh sách cùng cấp trước khi quyết định. Không sửa số trong log để khớp lời bình.

**Ví dụ từ hai bản báo cáo cùng đề tài.** Câu dẫn chuyển từ ba nội dung sang bốn mục tiêu. Danh sách ngay sau có bốn ý cùng cấp nên chấp nhận việc sửa số đếm. Một đoạn khác bỏ nhãn của hai giai đoạn trong khi vẫn nói tới hai giai đoạn. Cần kiểm tra xem tên từng giai đoạn đã được giải thích ở vị trí thích hợp hay chưa. Hai cảnh báo này đòi hỏi hai cách xử lý khác nhau.

## Phạm vi và điểm mù

- Mỗi đoạn Word được đánh số theo thứ tự thẻ đoạn trong thân tệp, gồm cả bảng; mặc định bỏ qua kiểu mục lục/danh mục hình bảng (`TOC`, `TableOfFigures`, `Mucluc*`, `Banghinh*`) để tránh nhiễu số trang nhảy (thêm `--include-toc` nếu muốn đối chiếu cả mục lục). Số này khác số khối của công cụ rà văn phong. Markdown được so theo dòng, gồm cả mã. Bỏ khoảng trắng hai đầu và dòng trống, chuẩn hóa Unicode NFC. Không dùng kết quả để xác nhận mã hoặc tệp nhị phân giống từng byte.
- Các đoạn giống nhau làm mốc căn chỉnh. Giữa hai mốc, nếu số đoạn bằng nhau thì ghép theo vị trí, nếu khác thì so cả vùng. Di chuyển đoạn, thay đổi mục lục, tách câu và gộp dòng có thể tạo cảnh báo phụ.
- Cảnh báo tập trung vào một số dạng số, đơn vị, từ chỉ mức độ, thời điểm, phủ định, nhân quả, định danh và số trích dẫn. Kiểm tra bằng mắt cả hình, chú thích cuối trang, công thức, định dạng, tham chiếu tự động và phần theo dõi sửa đổi.
- Ví dụ “Chỉ máy A gửi dữ liệu” và “Máy A chỉ gửi dữ liệu” có cùng từ khóa nhưng phạm vi khác nhau. Công cụ báo khi một từ “chỉ”, “không”, “chưa” hoặc “đều” xuất hiện đúng một lần ở mỗi bản và đổi vị trí trong khi các từ còn lại giữ nguyên thứ tự. Đổi thêm từ khác hoặc đảo vai trò bên gửi và nhận vẫn có thể lọt qua. Dùng `--all` để đọc các vùng này. Mã thoát 0 chỉ báo đã chạy xong.

