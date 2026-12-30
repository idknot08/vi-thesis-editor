# Bảng Thống nhất Thuật ngữ Anh–Việt Chuyên ngành ATTT & Phân tích Mã độc

Nguyên tắc chung: **Đơn nghĩa, nhất quán toàn bài, tránh dịch sát gượng ép (calque)**. Với thuật ngữ tiếng Anh chưa có bản dịch tiếng Việt gọn và thông dụng, có thể giữ nguyên dạng tiếng Anh (giải thích ngắn trong ngoặc ở lần xuất hiện đầu tiên) và dùng thống nhất toàn bài.

---

## 1. Thuật ngữ có thể giữ nguyên tiếng Anh (không dịch gượng sang tiếng Việt)

| Thuật ngữ giữ nguyên | Giải thích gợi ý lần đầu xuất hiện | Không dịch gượng thành |
|---|---|---|
| `sandbox` | môi trường thực thi cô lập để phân tích hành vi mã độc | hộp cát *(chỉ nhắc trong ngoặc nếu giải thích từ nguyên)* |
| `anti-sandbox` | kỹ thuật phát hiện và né tránh môi trường sandbox | chống hộp cát |
| `hypervisor` | trình giám sát máy ảo | bộ siêu giám sát |
| `snapshot` | ảnh chụp trạng thái hệ thống để khôi phục nhanh | ảnh chụp nhanh |
| `inline hook` / `API hooking` | kỹ thuật móc nối/chặn gọi hàm API | móc hàm nội tuyến |
| `sleep-skipping` | cơ chế bỏ qua hoặc rút ngắn thời gian ngủ của mẫu | nhảy giấc ngủ |
| `self-instrumentation` | cơ chế tự ghi nhận trạng thái từ phía tiến trình mẫu | tự đo đạc nội tại |
| `payload` | phần mã thực hiện hành vi chính hoặc phần dữ liệu của bản tin, tùy ngữ cảnh | tải hữu ích |
| `C2` (`Command and Control`) | chỉ huy và điều khiển (máy chủ C2 khi nói về máy chủ) | máy chủ chỉ huy kiểm soát *(nếu dùng lặp nhiều lần)* |
| `Stage 1` / `Stage 2` | giai đoạn 1 (khảo sát/kiểm tra) / giai đoạn 2 (thực thi hành vi) | chặng 1 / tầng 2 *(tránh lẫn với tầng mạng/tầng quy tắc)* |
| `Registry` | cơ sở dữ liệu cấu hình hệ thống Windows | sổ đăng ký |
| `driver` / `kernel driver` | trình điều khiển thiết bị / trình điều khiển mức nhân | bộ lái nhân |
| `firmware` | phần mềm nhúng cấp thấp trên phần cứng | phần sụn *(trừ khi tài liệu phần cứng yêu cầu)* |
| `timestamp` | dấu thời gian | tem thời gian |
| `breakpoint` | điểm dừng gỡ lỗi | điểm gãy |
| `user-mode` / `kernel-mode` | chế độ người dùng / chế độ nhân | chế độ sử dụng |

---

## 2. Thuật ngữ có bản dịch tiếng Việt gợi ý (dùng thống nhất)

| Tiếng Anh gốc | Cách dùng gợi ý trong ĐATN tiếng Việt | Tránh dùng (lệch sắc thái / dịch sát) |
|---|---|---|
| `static analysis` | phân tích tĩnh | phân tích đứng yên |
| `dynamic analysis` | phân tích động *(hoặc phân tích hành vi)* | phân tích hoạt động *(trừ khi trích nguồn cũ)* |
| `evasion technique` | kỹ thuật né tránh / kỹ thuật lẩn tránh | kỹ thuật trốn chạy |
| `artifact` | dấu vết hệ thống / dấu vết môi trường *(có thể mở ngoặc `artifact` lần đầu)* | hiện vật, tạo tác |
| `false positive` | cảnh báo giả / báo động giả *(mở ngoặc `false positive` lần đầu)* | dương tính giả *(tránh lặp trừ ngữ cảnh thống kê phân lớp)* |
| `false negative` | bỏ sót mã độc / âm tính giả | phủ định giả |
| `positive trigger path` | trường hợp điều kiện được kích hoạt | đường kích hoạt dương tính |
| `detection / mitigation` | phát hiện và giảm thiểu *(hoặc phát hiện và đối phó)* | phát hiện đối ứng tương ứng |
| `hardening` | gia cố môi trường / tăng cường cấu hình sandbox | làm cứng hộp cát |
| `scope / limitations` | phạm vi khảo sát / giới hạn của thực nghiệm | biên áp dụng / biên kiểm chứng / biên diễn giải |
| `control group / baseline host` | máy đối chứng / máy vật lý đối chứng | ở chiều đối chứng |
| `branching decision` | quyết định rẽ nhánh / chọn nhánh thực thi | rẽ nhánh tường minh |
| `system call` (`syscall`) | lời gọi hệ thống | cuộc gọi hệ thống |
| `process injection` | tiêm mã vào tiến trình | chích tiến trình |
| `virtual machine (VM)` | máy ảo | cỗ máy ảo |
| `bare-metal` | máy vật lý thật *(có thể mở ngoặc `bare-metal` lần đầu)* | kim loại trần |
| `timing check` | phép kiểm thời gian | phép đo biên thời gian |
| `user interaction` | tương tác người dùng | phản hồi con người |
| `telemetry / sensor` | dữ liệu giám sát / cảm biến giám sát | viễn trắc hệ thống *(trừ ngữ cảnh viễn thông)* |

---

## 3. Quy tắc định dạng tên kỹ thuật trong văn bản Word (`.docx`)

1. **Trong bản thảo `.md`:** Có thể dùng backtick (`` ` ``) để đánh dấu tên hàm API (`GetTickCount64`), tên file (`vboxmouse.sys`), khóa Registry, `session_id` nhằm tránh sửa nhầm chính tả.
2. **Khi xuất sang `.docx`:** Rà và gỡ các ký tự Markdown sót do chuyển đổi (`` ` ``, `**`, `###`) trong văn xuôi và tên `Hình`/`Bảng`; **giữ nguyên** các ký hiệu có ý nghĩa cú pháp trong khối mã, nhật ký và trích dẫn nguyên văn.
3. **Viết hoa nhất quán:** Giữ nguyên kiểu chữ của nhà sản xuất/tài liệu gốc (`Windows`, `VMware`, `VirtualBox`, `ANY.RUN`, `Hyper-V`, `CPUID`, `RDTSC`, `NTAPI`, `Registry`, `Sysmon`, `ETW`).
