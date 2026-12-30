# Chuẩn Trình bày, Dẫn chiếu & Kiểm tra Báo cáo Word (`.docx`) tại KMA

Luôn ưu tiên **đúng thông báo, khoa, khóa và tệp mẫu mà người dùng cung cấp**. Ví dụ, [Thông báo ATTT khóa 14 đợt 1 của Học viện Kỹ thuật Mật mã](https://actvn.edu.vn/News/Detail?NewsId=23368) dùng tên *Mẫu 4* cho quy định trình bày và *Mẫu 3* cho xác nhận chỉnh sửa — số hiệu mẫu có thể thay đổi theo từng khóa/đợt. Khi thiếu tệp mẫu hiện hành, giữ nguyên định dạng của bản đã được giảng viên hướng dẫn duyệt. Các mục dưới đây là bảng kiểm rà soát, không thay thế quy định chính thức của khóa đang nộp.

---

## 1. An toàn khi chỉnh sửa trực tiếp tệp Word (`.docx`)

- Khi chỉ sửa câu chữ, **giữ nguyên kiểu đoạn (style), định dạng từng cụm chữ (run), trường tự động (field), dấu trang (bookmark), chú thích (footnote), liên kết và ngắt phần (section break)**. Không ghi đè văn bản thô làm mất các thành phần này.
- Đối chiếu **cả hai chiều** giữa `Hình`/`Bảng` với lời dẫn trong thân bài, và giữa trích dẫn `[x]` với Danh mục Tài liệu tham khảo.
- Nếu chỉnh sửa làm thay đổi độ dài hoặc ngắt trang, cập nhật lại Mục lục, Danh mục hình/bảng và rà các trang quanh chỗ sửa trên bản dựng cuối cùng. Ghi rõ những phần chưa thể kiểm tra tự động (như hình ảnh, bố cục in).

---

## 2. Các điểm nội dung nên rà theo chuẩn ĐATN khối kỹ thuật (KMA)

1. **Lời nói đầu:** Không viết kiểu văn chương hay câu hỏi tu từ; đi thẳng qua: (a) bối cảnh thực tế và tính cấp thiết, (b) mục đích và các mục tiêu cụ thể (số lượng liệt kê khớp đúng con số ở câu dẫn), (c) phạm vi/phương pháp và cấu trúc các chương.
2. **Đề mục:**
   - Không đặt dấu câu (`.`, `:`, `?`) ở cuối tên đề mục.
   - Không đặt tên đề mục dạng câu hỏi; dùng cụm danh từ khẳng định rõ nghĩa.
3. **Hình vẽ, Bảng biểu và Phụ lục:**
   - Mọi `Hình`, `Bảng` và `Phụ lục` nên được tham chiếu trực tiếp trong văn bản (*"như trên Hình 3.1"*, *"được tổng hợp tại Bảng 3.4"*).
   - Có phần giải thích ý nghĩa các thành phần chính của hình và các cột/dòng quan trọng của bảng; không chèn bảng rồi bỏ lửng.
   - Hạn chế hình minh họa chung chung; ưu tiên sơ đồ, lưu đồ, biểu đồ hoặc ảnh chụp thể hiện bản chất kỹ thuật.
   - Không đưa đoạn mã nguồn/log quá dài vào thân chính; chỉ trích đoạn ngắn phục vụ lập luận và không tự tạo phụ lục mới khi người viết không yêu cầu.
4. **Tài liệu tham khảo:** Không để đường dẫn URL trơn; cần có tên tác giả/tổ chức và tên bài viết trước URL. Mọi luận điểm và số liệu trích dẫn gắn đúng số `[x]`.
5. **Kết luận:** Tránh câu cảm nghĩ cá nhân (*"em đã hiểu/nắm được..."*). Đối khớp 1–1 với mục tiêu ở Lời nói đầu; không kể lể lại chi tiết từng phiên thực nghiệm; không đưa số liệu hoặc trích dẫn mới.

---

## 3. Thông số hình thức tham chiếu (Chỉ áp dụng khi khớp mẫu của khóa)

- **Phông chữ:** Thống nhất **Times New Roman, cỡ 14pt** (trừ đoạn mã/log và bảng dày cần thu gọn cỡ chữ hợp lý).
- **Lề trang (A4):** Trái `3,0 cm`, Phải `1,5 cm`, Trên `2,0 cm`, Dưới `2,0 cm`.
- **Đoạn văn:** Căn đều hai biên (*Justified*), giãn dòng `1,3` hoặc `1,5`, thụt đầu dòng `1,25 cm` (`0,5 inch`), không chèn dòng trống tùy tiện giữa các đoạn hoặc trước đề mục.
- **Nhãn Hình & Bảng:** Tên `Hình` đặt **dưới hình**, căn giữa (`Hình x.y ...`); tên `Bảng` đặt **trên bảng**, căn giữa (`Bảng x.y ...`); bật *Keep with next* để không tách đề mục khỏi đoạn đầu hoặc tách hình/bảng khỏi chú thích.
- **Rà ký hiệu Markdown sót do chuyển đổi sang `.docx`:** Gỡ dấu backtick (`` ` ``), dấu sao in đậm (`**`), dấu tiêu đề (`###`) hay mũi tên ASCII (`->`) trong văn xuôi và tên hình/bảng; **giữ nguyên** các ký hiệu có ý nghĩa cú pháp bên trong khối mã, log và trích dẫn nguyên văn.
- **Danh mục chữ viết tắt:** Xếp theo thứ tự bảng chữ cái A–Z.
- **Trang bìa:** Nếu chỉ có một người hướng dẫn thì ghi *"Người hướng dẫn"* (không đánh số `1.`).
