# 5 Playbook Biên tập Theo Thể loại Mục trong Đồ án Kỹ thuật Tiếng Việt

Chọn Playbook theo chức năng lập luận của đoạn đang sửa (kể cả khi một mục kết hợp vừa mô tả vừa phân tích). **Không ép câu đang tự nhiên theo một tỷ lệ cứng** — tập trung vào cấu trúc lập luận, độ rõ chủ thể và kỷ luật bằng chứng.

---

## Playbook 1 — Lời nói đầu (Đặt vấn đề & Mục tiêu)

- **Cấu trúc mạch lạc:**
  1. **Bối cảnh thực tế & vấn đề cụ thể:** Đi thẳng vào nút thắt kỹ thuật và lý do cần giải quyết; tránh mở bài sáo rỗng (*"Trong kỷ nguyên chuyển đổi số..."*) hoặc câu hỏi tu từ kiểu essay.
  2. **Mục đích chung & mục tiêu kiểm tra được:** Phân biệt rõ mục đích tổng quát với các mục tiêu cụ thể có thể đối chiếu lại ở phần Kết luận. **Khi đã nêu số lượng mục tiêu hoặc số chương, đếm chính xác các mục cùng cấp; nếu số đếm lệch, đối chiếu lại đề cương trước khi sửa.**
  3. **Đối tượng, phạm vi và phương pháp:** Nêu gọn môi trường khảo sát và giới hạn quan sát một cách trung tính (không tự hạ thấp đề tài).
  4. **Bố cục đồ án:** Tóm tắt 1–2 câu cho nhiệm vụ từng chương.
- **Ví dụ dẫn vấn đề gọn:** *"Khi hai bản ghi có cùng dấu thời gian, thứ tự hiển thị có thể khác thứ tự phát sinh sự kiện. Đồ án khảo sát cách sắp xếp các bản ghi trong trường hợp này."*

---

## Playbook 2 — Tổng quan, Cơ sở lý thuyết & Phân loại kỹ thuật

- **Tổ chức đoạn:** Triển khai diễn dịch rõ ràng (khái niệm / nguyên lý cốt lõi → cơ chế thực thi cụ thể, API, cấu trúc dữ liệu → giới hạn hoặc đánh đổi kỹ thuật).
- **Kỷ luật khoa học bắt buộc:**
  - Định nghĩa khái niệm ở lần đầu cần dùng; giữ lặp tên thuật ngữ để bảo đảm đơn nghĩa.
  - Khi so sánh nhiều công cụ/kỹ thuật, nêu tiêu chí trước rồi giữ cùng bộ tiêu chí cho mọi đối tượng.
  - Đặt trích dẫn `[x]` sát nhận định được nguồn hỗ trợ. **Tách rõ cách phân nhóm do đồ án đề xuất khỏi phân loại của tài liệu gốc.**
  - Khi ánh xạ 1–1 nhóm tấn công và nhóm biện pháp phát hiện, gọi thẳng *"biện pháp phát hiện tương ứng với mục 2.1.x"* — không dùng cụm lặp nghĩa *"đối ứng tương ứng"*.
  - Dẫn trực tiếp mọi `Hình`/`Bảng` và giải thích cột/thành phần chính; tránh kết thúc mọi tiểu mục bằng cùng một câu rào đón rập khuôn.
  - Khi chuyển chương, chỉ nêu đúng vấn đề còn cần giải quyết (nếu có).

---

## Playbook 3 — Mô hình, Kiến trúc, Thuật toán & Bộ Quy tắc

- **Nguyên tắc trình bày sáng rõ:**
  - **Tách vai trò của thành phần khỏi thứ tự thao tác** (*Đầu tiên → Tiếp theo → Nếu... thì... → Cuối cùng*).
  - **Phân biệt thiết kế dự kiến với phần đã cài đặt thực tế** và chỉ nêu lý do chọn phương pháp khi có căn cứ kỹ thuật rõ ràng.
  - **Gọi lại tên thành phần khi đổi chủ thể giữa hai câu** nếu đại từ *"nó"* hoặc *"hệ thống"* có thể gây hiểu nhầm hai đối tượng khác nhau.
    - *Ví dụ cần cẩn trọng:* *"Bộ thu ghi thời điểm nhận bản tin. Bộ tổng hợp dùng thời điểm này để sắp xếp các bản tin trong ngày."* (Nếu nguồn ghi *thời điểm gửi*, sửa nhầm thành *nhận* sẽ làm sai nghĩa!)
  - **Tránh câu nhồi 3–4 ngoặc đơn liên tiếp:** Nếu một câu gánh cả tên hàm, tham số, mã lỗi và diễn giải, tách ý hoặc đưa thông số vào bảng.
  - **Giữ cách dùng bị động tiếng Việt tự nhiên** khi mô tả luồng dữ liệu (*"tham số được gửi kèm..."*, *"kết quả được ghi ra tệp nhật ký..."*).
  - Chỉ trích đoạn mã/log ngắn minh họa luận điểm trong thân chính; không tự tạo thêm phụ lục nếu người viết không yêu cầu.

---

## Playbook 4 — Kết quả Thực nghiệm, Phân tích Bảng/Log & Giới hạn

Đây là phần dễ bị phản biện bắt lỗi lập luận nhất — cần giữ kỷ luật bằng chứng chặt chẽ:

1. **Đọc bảng và hình chính xác:**
   - Xác định rõ một hàng trong bảng biểu thị **một lần đo**, **một mẫu** hay **giá trị tổng hợp**. Nêu đủ đơn vị và điều kiện để so sánh; dẫn trực tiếp số `Bảng`/`Hình`.
   - **Phân biệt số lần thử và số cấu hình:** Một lần chạy trên mỗi cấu hình chưa đủ để kết luận về độ ổn định thống kê.
   - **Phân biệt rõ `dữ liệu thiếu`, `giá trị bằng 0` và `kết quả âm tính`** — ba trạng thái này mang nghĩa kỹ thuật khác nhau.
   - **Phân biệt `%` và `điểm phần trăm`:** Tỷ lệ tăng từ `80%` lên `85%` là tăng `5 điểm phần trăm`. Nếu nguồn gốc viết *"tăng 5%"*, đánh dấu để người viết kiểm chứng cách tính thay vì tự ý sửa số.
2. **Tách dữ kiện quan sát khỏi suy luận nguyên nhân:**
   - Tách rõ điều **nhật ký/API ghi nhận** (ví dụ `process_created`) khỏi điều **ảnh chụp giao diện thể hiện** (cửa sổ có hiện hay không) và **dữ liệu từ cảm biến ngoài máy khách** (nếu không thu thập thì giữ đúng giới hạn quan sát).
   - Không nâng quan hệ thời gian (*"Sau khi thay cấu hình, thời gian giảm"*) thành nhân quả (*"Nhờ thay cấu hình..."*) nếu không có căn cứ kiểm chứng nguyên nhân.
   - *Ví dụ chuẩn:* *"Trong 20 tệp thử, chương trình đọc được 18 tệp. Hai tệp còn lại thiếu trường ngày tạo."* (Chỉ kết luận thiếu trường là nguyên nhân gây lỗi nếu đã kiểm tra quan hệ đó.)
3. **Trình bày mạch lạc, không khuôn mẫu AI:**
   - Bỏ các nhãn in đậm lặp máy móc đầu đoạn văn xuôi (`Đối chiếu Stage 1:`, `Kết luận nhánh:`).
   - **Viết mục Giới hạn / Phạm vi thực nghiệm ở cuối phần thảo luận:** Giản dị, khách quan, nêu rõ phạm vi khảo sát, điều kiện kiểm thử và nguồn dữ liệu thu thập được — tuyệt đối không dùng cụm trừu tượng gượng ép (*bốn biên áp dụng, biên kiểm chứng, phổ dấu vết, ở chiều đối chứng*).

---

## Playbook 5 — Kết luận và Hướng phát triển

- **Cấu trúc 3 phần rõ ràng (gọn 1–1,5 trang):**
  1. **Các kết quả đạt được:** Đối chiếu **1–1** từng mục tiêu đặt ra ở Lời nói đầu với kết quả đã trình bày trong thân bài. Không kể lể lại chi tiết từng phiên đo.
  2. **Ý nghĩa khoa học và thực tiễn:** Nêu cụ thể kết quả giúp ích gì cho phân tích mã độc, cấu hình sandbox hoặc phòng thủ; diễn đạt chừng mực (*"có giá trị tham khảo đối với..."*, *"làm cơ sở cho việc..."*), **tránh tự khen** (*"ba giá trị thiết thực"*, *"bài học nghiệp vụ quan trọng"*, *"đột phá"*).
  3. **Hạn chế và hướng phát triển:** Nêu cụ thể phần chưa đánh giá được cùng hệ quả đối với phạm vi kết luận, rồi gắn hướng phát triển trực tiếp với các phần đó.
  - *Ví dụ ngắn đúng mực:* *"Bộ đọc đã xử lý các tệp có cấu trúc cố định. Khả năng xử lý tệp thay đổi thứ tự cột chưa được đánh giá."*
- **Cấm tuyệt đối ở Kết luận:**
  - Câu cảm nghĩ cá nhân kiểu *"em đã hiểu thêm..."*, *"kiến thức rất bổ ích cho bản thân..."*.
  - Đưa số liệu mới, khái niệm mới hoặc trích dẫn mới chưa xuất hiện ở thân bài.
