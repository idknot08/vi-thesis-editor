# 3 Lớp Dấu vết AI Tiếng Việt, Kho Đối chiếu Before → After & Khi nào Nên Giữ

Tài liệu gồm 3 phần: (1) nhận diện 3 lớp dấu vết AI thường gặp trong đồ án tiếng Việt, (2) 22 cặp đối chiếu thực tế từ văn bản kỹ thuật ATTT, và (3) **các trường hợp NÊN GIỮ nguyên** để tránh sửa quá tay làm sai nghĩa hoặc mất sự tự nhiên của tiếng Việt.

---

## 1. Ba lớp dấu vết AI tiếng Việt cần rà soát

### Lớp 1 — Văn sáo rỗng, quảng bá & tự khen thiếu căn cứ (Slop & Puffery)
- **Các cụm hay gặp:** `trong kỷ nguyên số`, `trong kỷ nguyên chuyển đổi số`, `đóng vai trò then chốt`, `đóng vai trò cốt lõi`, `đóng vai trò thiết yếu`, `một cách toàn diện`, `một cách hiệu quả`, `một cách khách quan`, `một cách chặt chẽ`, `một cách minh bạch`, `tối ưu hóa toàn diện`, `bức tranh toàn cảnh`, `nền tảng vững chắc`, `đột phá`, `đáng chú ý là`, `không thể phủ nhận`, `bài học nghiệp vụ quan trọng`, `ba giá trị thiết thực`, `giá trị thiết thực`, `giá trị thực tiễn rõ rệt`.
- **Cách xử lý theo ngữ cảnh:** Khi gặp *"đóng vai trò quan trọng"* hoặc nhận định mạnh (*"vượt trội"*, *"chứng minh chắc chắn"*), kiểm tra xem câu bên cạnh đã nêu chức năng cụ thể hoặc tiêu chí/nguồn đối chiếu chưa. Nếu có chức năng cụ thể thì thay bằng chức năng đó; nếu bỏ đi làm mất nhận định có trích dẫn nguồn thì giữ nguyên và cân nhắc mức diễn đạt sát nguồn.

### Lớp 2 — Văn cụt staccato, khuôn mẫu & dịch ngược tiếng Anh (Staccato & Translationese)
- **Chuỗi câu cụt kéo dài:** `≥ 3` câu đơn ngắn (`≤ 15` đơn vị) đứng liền nhau cùng cấu trúc chủ–vị phẳng lì, thiếu quan hệ logic giữa các ý.
- **Câu hỏi tu từ mở bài kiểu essay:** *"Vì sao mã độc qua mặt được sandbox? Dựa vào đâu để biết? Để trả lời hai câu hỏi này..."* *(Lưu ý: phân biệt với câu hỏi nghiên cứu thực sự hoặc câu hỏi trích dẫn khảo sát — chỉ sửa khi là câu hỏi tu từ dẫn dắt rườm rà).*
- **Tương phản nhị phân kịch tính lặp lại:** *"không chỉ X mà còn Y"*, *"không phải X, mà là Y"*, *"vấn đề không nằm ở X, mà ở Y"* *(nếu giữ vì đúng ngữ cảnh, kiểm tra hai vế có cùng chức năng ngữ pháp)*.
- **Dấu gạch ngang dài (`—`) chen giữa câu văn xuôi** và **nhãn in đậm rập khuôn** (`Đối chiếu Stage 1:`, `Kết luận nhánh:`) lặp liên tiếp ở các đoạn văn xuôi *(không xóa dấu `—` trong lời dẫn trực tiếp hoặc chú thích bảng/mã)*.
- **Thiếu chủ ngữ do trạng ngữ đầu câu:** *"Qua Bảng 2.1 cho thấy..."*, *"Với cấu trúc hai giai đoạn giúp..."*.

### Lớp 3 — Văn "biên tập tự động" quá trau chuốt & dịch sát thuật ngữ (Over-polished Auto-Editor)
Lỗi rất phổ biến khi dùng LLM viết lại đồ án để né Lớp 1–2:
- **Lặp nghĩa:** `đối ứng tương ứng`, `việc thực hiện việc`, `tiến hành thực hiện quá trình`.
- **Cụm trừu tượng gượng ép:** `biên áp dụng`, `biên kiểm chứng`, `biên diễn giải`, `phổ dấu vết`, `phổ hành vi`, `lớp tín hiệu nền`, `tầng luận giải`, `điểm tựa nhận định`, `truy vết tường minh`.
- **Cụm dẫn dịch sát / văn báo cáo cứng:** `ở chiều đối chứng`, `ở chiều gia cố`, `ở chiều phòng thủ`, `ở chiều ngược lại`, `ở chiều kiểm chứng`, `đường kích hoạt dương tính`, `kích hoạt dương tính`.
- **Câu dồn quá dày (`> 55` đơn vị)** nhồi nhiều ngoặc đơn và mệnh đề lồng nhau; hoặc **tẩy trắng cực đoan** `"được"` và `"việc"` làm câu gồng sang chủ động lạ tai.

---

## 2. Kho 22 Cặp Đối chiếu Thực tế (Before → After)

### A. Sửa lỗi Lớp 3 — Quá trau chuốt, trừu tượng & dịch sát

| # | Before (Mùi biên tập tự động / dịch sát) | After (Văn kỹ thuật tiếng Việt tự nhiên) |
|---|---|---|
| 1 | *"Sáu hướng phát hiện, đối ứng tương ứng với sáu nhóm kỹ thuật né tránh."* | *"Sáu nhóm biện pháp phát hiện tương ứng với sáu nhóm kỹ thuật né tránh."* |
| 2 | *"Để diễn giải chính xác các kết quả này theo đúng mục tiêu thiết kế, cần đặt thực nghiệm trong bốn biên áp dụng sau."* | *"Khi đánh giá kết quả thực nghiệm, cần xem xét bốn giới hạn về phạm vi khảo sát, điều kiện kiểm thử và nguồn dữ liệu thu thập được."* |
| 3 | *"Biên kiểm chứng của cổng thời gian chưa phủ hết đường kích hoạt dương tính."* | *"Phạm vi kiểm thử điều kiện thời gian chưa bao quát hết trường hợp điều kiện này được kích hoạt."* |
| 4 | *"Chương trình chưa thu đủ phổ dấu vết ở mức nhân hệ điều hành."* | *"Chương trình chưa thu thập đầy đủ các dấu vết ở mức nhân hệ điều hành."* |
| 5 | *"Ở chiều đối chứng, các máy vật lý cho kết quả ổn định."* | *"Đối với các máy đối chứng, hệ thống vật lý cho kết quả ổn định."* |
| 6 | *"Ở chiều gia cố hạ tầng phân tích, người quản trị cần ẩn dấu vết hypervisor."* | *"Đối với hệ thống phân tích, người quản trị cần loại bỏ các dấu vết đặc trưng của hypervisor."* |
| 7 | *"Ở chiều ngược lại, nếu hạ ngưỡng phát hiện thì tỷ lệ cảnh báo giả tăng."* | *"Ngược lại, nếu hạ ngưỡng phát hiện thì tỷ lệ cảnh báo giả sẽ tăng lên."* |
| 8 | *"Nhật ký cho phép truy vết tường minh nguyên nhân rẽ nhánh của chương trình."* | *"Nhật ký cho phép xác định rõ nguyên nhân chương trình chọn từng nhánh thực thi."* |
| 9 | *"Kết quả nghiên cứu mang lại ba giá trị thiết thực và bài học nghiệp vụ quan trọng."* | *"Kết quả nghiên cứu có giá trị tham khảo đối với người phân tích trong việc đánh giá và cấu hình môi trường sandbox."* |
| 10 | *"Phép kiểm cho tín hiệu dương tính giả trên máy vật lý bật VBS."* | *"Phép kiểm tạo ra cảnh báo giả trên máy vật lý có bật VBS."* |

### B. Sửa lỗi Lớp 2 — Câu cụt staccato, câu hỏi tu từ, dấu `—` & thiếu chủ ngữ

| # | Before (AI cụt / dịch ngược / lỗi ngữ pháp) | After (Mạch lạc, chuẩn tiếng Việt khoa học) |
|---|---|---|
| 11 | *"Sandbox chạy mẫu nghi ngờ. Hệ thống ghi lại hành vi. Dữ liệu được tổng hợp thành báo cáo. Người phân tích dựa vào đó để đánh giá."* *(4 câu cụt liền nhau)* | *"Sandbox thực thi mẫu nghi ngờ trong môi trường cô lập để ghi nhận hành vi phát sinh, sau đó tổng hợp dữ liệu thành báo cáo giúp người phân tích đánh giá mức độ nguy hại."* |
| 12 | *"Vì sao mã độc vẫn qua mặt được sandbox? Dựa vào dấu vết nào để nhận biết? Để trả lời hai câu hỏi này, đồ án tiến hành khảo sát..."* | *"Để làm rõ nguyên nhân mã độc có thể né tránh sandbox và cách nhận diện các dấu vết liên quan, đồ án tiến hành khảo sát..."* |
| 13 | *"Qua kết quả chín phiên thực nghiệm cho thấy quy tắc đa tầng phân tách tốt hai nhóm môi trường."* *(thiếu chủ ngữ)* | *"Kết quả chín phiên thực nghiệm cho thấy quy tắc đa tầng phân tách rõ hai nhóm môi trường."* |
| 14 | *"Không chỉ kiểm tra phần cứng, mẫu còn đọc Registry — một kho lưu trữ cấu hình quan trọng — để tìm chuỗi VMware."* | *"Ngoài các thông số phần cứng, mẫu còn truy vấn Registry để tìm các chuỗi nhận dạng đặc trưng của VMware."* |
| 15 | *"Cơ chế này không phải để tăng tốc thực thi, mà là để trì hoãn quá thời gian giám sát của sandbox."* | *"Cơ chế này nhằm trì hoãn thời điểm chạy hành vi chính vượt quá giới hạn thời gian giám sát của sandbox."* |
| 16 | *"Đối chiếu điều kiện Stage 1: Mẫu vượt qua 3/5 cổng. Kết quả nhánh: Nhánh né tránh được kích hoạt."* *(nhãn lặp trong văn xuôi)* | *"Trong phiên này, mẫu kích hoạt điều kiện ở 3 trên 5 cổng kiểm tra tại Stage 1, khiến chương trình chuyển sang nhánh né tránh."* |

### C. Sửa lỗi Lớp 1 — Sáo rỗng, nhồi câu dài & lệch dữ kiện

| # | Before (Sáo rỗng / quá dài / sai bản chất) | After (Giản dị, đúng dữ kiện, sáng nghĩa) |
|---|---|---|
| 17 | *"Trong kỷ nguyên chuyển đổi số hiện nay, an toàn thông tin đóng vai trò then chốt và không thể phủ nhận trong việc bảo vệ hạ tầng mạng một cách toàn diện."* | *"Cùng với sự gia tăng nhanh chóng của mã độc, việc phát hiện và phân tích kịp thời các mẫu nghi ngờ trở thành yêu cầu cấp thiết trong công tác bảo đảm an toàn thông tin."* |
| 18 | *"Qua quá trình làm đồ án, em đã hiểu rõ hơn về cách hoạt động của sandbox và kiến thức thu được rất bổ ích cho công việc sau này."* *(cấm ở Kết luận)* | *"Đồ án đã hoàn thành các mục tiêu đặt ra, từ hệ thống hóa cơ sở lý thuyết, xây dựng chương trình thực nghiệm đến kiểm chứng hành vi rẽ nhánh trên các môi trường phân tích."* |
| 19 | *"Tuy nhiên do chương trình thực nghiệm chỉ ghi nhận kết quả từ phía tiến trình mẫu (self-instrumentation) kết hợp ảnh chụp màn hình mà không gắn cảm biến theo dõi ở tầng nhân hay hypervisor nên trong các trường hợp như Windows Sandbox hay ANY.RUN khi API trả về mã tạo tiến trình thành công nhưng giao diện không hiển thị cửa sổ thì không thể kết luận chắc chắn nguyên nhân bên trong hệ điều hành."* *(76 đơn vị)* | *"Do chương trình thực nghiệm chỉ tự ghi nhận trạng thái từ phía tiến trình mẫu (self-instrumentation) kết hợp ảnh chụp màn hình, đồ án chưa có dữ liệu giám sát trực tiếp từ tầng nhân hoặc hypervisor. Vì vậy, với các phiên như Windows Sandbox hay ANY.RUN khi API trả về trạng thái tạo tiến trình thành công nhưng không xuất hiện cửa sổ, dữ liệu hiện có chưa đủ để xác định chính xác nguyên nhân bên trong hệ điều hành."* |
| 20 | *"Việc thực hiện việc ghi dữ liệu được tiến hành theo chu kỳ."* / *"Số lượng lỗi có sự gia tăng từ 2 lên 3."* | *"Dữ liệu được ghi theo chu kỳ."* / *"Số lỗi tăng từ 2 lên 3."* |
| 21 | *"Cơ chế anti-sandbox rẽ sang nhánh né tránh (launch_calculator) khiến Stage 2 không bao giờ kích hoạt."* *(sai nếu Stage 2 thực chất chạy nhánh né tránh)* | *"Khi cơ chế anti-sandbox nhận diện dấu hiệu môi trường phân tích, Stage 2 thay đổi hành vi sang nhánh né tránh (launch_calculator) thay vì thực thi nhánh hành vi chính."* |
| 22 | *"Bảng 3.6 Phạm vi thu dữ liệu trình điều khiển kernel `loaded_drivers`"* *(rò ký hiệu Markdown trong Word)* | *"Bảng 3.6 Phạm vi thu dữ liệu trình điều khiển kernel loaded_drivers"* |

---

## 3. Khi nào NÊN GIỮ nguyên & Các bẫy sửa làm sai nghĩa

Đừng áp dụng danh sách lỗi một cách máy móc. Đối chiếu bảng dưới đây trước khi sửa:

| Câu ví dụ | Quyết định & Lý do |
|---|---|
| *"Trong lần thử thứ hai, kết quả cho thấy thời gian xử lý tăng."* | **Giữ.** *"Kết quả"* là chủ ngữ rõ ràng; trạng ngữ đứng trước dấu phẩy hoàn toàn đúng ngữ pháp. |
| *"Với dữ liệu trong Bảng 2.1, có thể tính giá trị trung bình."* | **Giữ** (nếu đã rõ đại lượng). Câu nêu khả năng tính toán khách quan, không phải lỗi thiếu chủ ngữ. |
| *"Chương trình đọc được tệp."* | **Giữ.** Bỏ `"được"` làm mất nghĩa về khả năng hoặc kết quả đạt được. |
| *"Mỗi phiên được gán một mã riêng."* | **Giữ** khi đoạn đang nói về phiên; không cần bịa chủ thể gán mã chỉ để đổi sang câu chủ động. |
| *"Máy tính thực hiện phép tính."* | **Giữ.** Hai tiếng *"tính"* thuộc hai từ ghép khác nhau, không phải lỗi lặp từ. |
| *"Bộ đọc hỗ trợ CSV. Bộ ghi chỉ hỗ trợ JSON."* | **Giữ hai câu ngắn** khi cần tách bạch rõ hai chức năng khác nhau; không ép ghép. |
| *"Các tệp này đều chưa được kiểm tra."* | **Không đổi thành** *"Chưa kiểm tra hết các tệp này"* — hai câu khác hẳn về phạm vi phủ định (`0%` vs `< 100%`). |
| *"Không ghi nhận lỗi trong lần thử này."* | **Giữ giới hạn quan sát.** Không sửa thành *"hệ thống hoạt động không có lỗi"*. |
| *"Sau khi thay cấu hình, thời gian giảm."* | **Giữ quan hệ thời gian.** Chỉ đổi sang *"nhờ thay cấu hình"* nếu bản gốc có bằng chứng nhân quả. |
| *"Sau khi gửi yêu cầu, phản hồi được máy khách lưu lại."* | Chỉ rút gọn thành *"Máy khách gửi yêu cầu rồi lưu phản hồi"* nếu xác nhận máy khách thực hiện **cả hai** thao tác. |
| *"Bộ thu gửi dữ liệu cho bộ xử lý trước khi nó dừng."* | **Không tự đoán `"nó"` là ai.** Xác minh thành phần nào dừng rồi gọi thẳng tên thành phần đó. |
| *"Kết quả đạt độ chính xác vượt trội."* | Nếu thiếu tiêu chí và đối tượng so sánh, **ghi chú yêu cầu tác giả bổ sung căn cứ**, không tự bịa con số. |
| *"Thời gian chờ là bao lâu?"* | Kiểm tra vai trò: nếu là câu hỏi nghiên cứu hoặc trích dẫn khảo sát thì **giữ nguyên**. |
