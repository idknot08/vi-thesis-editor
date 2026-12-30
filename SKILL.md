---
name: vi-thesis-editor
description: Viết, biên tập, khử mùi AI và rà soát đồ án, khóa luận, báo cáo thực nghiệm tiếng Việt ngành CNTT và An toàn thông tin (đặc biệt theo chuẩn KMA). Dùng khi cần sửa văn dịch, văn cụt staccato, văn quá trau chuốt kiểu biên tập tự động, câu tối nghĩa, cách phân tích số liệu, thuật ngữ, dẫn chiếu hoặc kiểm tra bản Markdown và Word (.docx).
---

# Vietnamese Cybersecurity Thesis Editor (`vi-thesis-editor` v2.4)

Ưu tiên **câu đúng nghĩa, rõ chủ thể và giữ đúng giọng kỹ thuật tự nhiên của người làm đồ án**. **Câu nào đã đạt, sáng nghĩa và phù hợp văn phong đồ án thì giữ nguyên** — không ép sửa câu đang tự nhiên chỉ để khớp công thức độ dài hay tỷ lệ từ ngữ, không áp bảng cấm kiểu tiếng Anh, và không suy đoán tác giả (người hay AI) từ văn phong.

---

## 1. Bản đồ tài liệu tham chiếu (Đọc đúng tệp theo nhu cầu)

| Tệp tham chiếu | Khi nào cần đọc |
|---|---|
| [Đối chiếu bản sửa](references/edit-review.md) | Sáu ví dụ biên tập từ đồ án tiếng Việt và cách kiểm tra dữ kiện khi có hai phiên bản. |
| [references/section-playbooks.md](references/section-playbooks.md) | Chọn một hoặc kết hợp các hướng dẫn theo loại mục (*Lời nói đầu / Lý thuyết / Mô hình & phương pháp / Kết quả & thảo luận / Kết luận*). |
| [references/vi-tech-prose-corpus.md](references/vi-tech-prose-corpus.md) | Đọc 15 trích đoạn theo chức năng lập luận. Dùng bảng v2.3 để phân biệt tóm tắt với thân bài. Không chép câu mẫu hay mang dữ liệu ví dụ vào bài. |
| [references/ai-tells-vi-blacklist.md](references/ai-tells-vi-blacklist.md) | Rà soát **3 lớp mùi AI tiếng Việt** (sáo rỗng, cụt/dịch ngược, quá trau chuốt), 22 cặp sửa thực tế và **nguyên tắc khi nào NÊN GIỮ nguyên** để tránh sửa lệch nghĩa. |
| [Ngữ pháp và liên kết đoạn](references/vietnamese-grammar.md) | Dùng khi sửa lỗi câu, văn dịch, lặp ý, mở đoạn theo khuôn hoặc chuyển ý thiếu căn cứ. |
| [references/terminology-glossary.md](references/terminology-glossary.md) | Thống nhất thuật ngữ Anh–Việt ngành ATTT/Mã độc và chống dịch sát gượng ép. |
| [references/kma-formatting-rules.md](references/kma-formatting-rules.md) | Kiểm tra dẫn chiếu, cấu trúc mục và bảo toàn định dạng khi làm việc với Word (`.docx`) theo đúng mẫu khoa/khóa hiện hành. |
| [scripts/check_vi_style.py](scripts/check_vi_style.py) | Công cụ rà sơ bộ chỉ đọc (Python 3.9+, hỗ trợ `.md` và `.docx`), báo vị trí cần đọc lại trong ngữ cảnh. |

---

## 2. Nguyên tắc bất di bất dịch (Hard Constraints)

1. **Phân biệt rõ nhiệm vụ & ưu tiên chuẩn của người dùng:** Tách bạch yêu cầu *nhận xét*, *viết mới* và *sửa tệp*. Đọc đoạn liền trước, liền sau và một đoạn cùng thể loại đã được người viết chấp nhận trước khi sửa. Ưu tiên mẫu áp dụng cho đúng khoa, khóa của người dùng; giữ nguyên lời cam đoan và lời cảm ơn ngoài phạm vi sửa; không tự thêm phụ lục, nguồn tự dẫn hay lịch sử biên tập.
2. **Khóa chặt dữ kiện kỹ thuật và phạm vi suy luận:**
   - Giữ nguyên 100% số liệu, đơn vị, dấu so sánh, phạm vi phủ định, mức chắc chắn, phiên bản, `session_id`, tên hàm API, mã lỗi, đường dẫn, khóa Registry, mã thiết bị PCI, tên driver/tệp, dòng log `Lxx`, số hiệu `Hình`/`Bảng`, trích nguyên văn và trích dẫn `[x]`.
   - Không tự bịa số liệu, thực nghiệm hay tài liệu tham khảo. Khi phát hiện mâu thuẫn trong bản thảo gốc, chỉ rõ hai vị trí cần kiểm chứng thay vì tự suy đoán.
3. **Biên tập theo từng ý (có thể chia khoảng 300–600 đơn vị cách trắng nếu mục dài):** Sửa từng tiểu mục trọn ý để giữ đúng mạch lập luận; không viết lại cả chương dài trong một lượt.
4. **Chống "bẫy sửa ngược" (Over-correction):**
   - **Không tẩy trắng `"được"`, `"việc"`, `"sự"`, `"quá trình"`** theo luật tiếng Anh: đây là thành phần tự nhiên của văn kỹ thuật tiếng Việt (chỉ sửa khi nhồi lặp rườm rà trong cùng một câu như *"việc thực hiện việc..."*).
   - **Không thêm câu đệm chỉ để tạo nhịp** và **không ép cắt câu 45–50 từ** nếu câu sáng nghĩa; chỉ tách khi quan hệ giữa các vế khó theo dõi. Mốc 55 đơn vị chỉ dùng để tìm câu cần đọc lại.
   - **Không chế cụm trừu tượng "nghe sang"** để né từ cũ (*biên áp dụng, phổ dấu vết, ở chiều đối chứng, kích hoạt dương tính, truy vết tường minh*).
5. **Giữ phép lặp thuật ngữ khoa học:** Lặp đúng tên khái niệm/thành phần để bảo đảm đơn nghĩa; khi đổi chủ thể giữa hai câu, gọi lại tên thành phần nếu đại từ *"nó"* hoặc *"hệ thống"* có thể chỉ hai đối tượng.

---

## 3. Quy trình biên tập 3 pha

### Pha 1 — Đọc ngữ cảnh & Xác định mục tiêu
1. Xác định tiểu mục thuộc Playbook nào trong [references/section-playbooks.md](references/section-playbooks.md).
2. Ghi nhận đối tượng, điều kiện, phép đo, kết quả và giới hạn của từng nhận định trong đoạn gốc.
3. Chỉ đánh dấu những câu thực sự có vấn đề:
   - Mùi AI Lớp 1 (sáo/tự khen không căn cứ), Lớp 2 (chuỗi ≥3 câu cụt staccato, câu hỏi tu từ mở bài, dấu `—` chen câu văn xuôi, tương phản nhị phân lặp, thiếu chủ ngữ `Qua/Với/Trong... cho thấy`), Lớp 3 (lặp nghĩa, trừu tượng gượng ép, dịch sát).
   - Lỗi suy luận thực nghiệm (nâng quan hệ thời gian thành nhân quả, khẳng định quá mức bằng chứng, mơ hồ đại từ, đổi phạm vi phủ định).
   - Lỗi hình thức (lệch số đếm mục tiêu, chưa tham chiếu `Hình`/`Bảng`, rò ký hiệu Markdown trong `.docx`).

### Pha 2 — Biên tập có chọn lọc & Đối chiếu hai chiều
1. **Câu nào đã rõ nghĩa, tự nhiên thì giữ nguyên.** Chỉ sửa những câu dính lỗi ở Pha 1 theo đúng Playbook và giọng mộc mạc, trực diện trong [references/vi-tech-prose-corpus.md](references/vi-tech-prose-corpus.md).
2. Chuẩn hóa thuật ngữ theo [references/terminology-glossary.md](references/terminology-glossary.md); tra [references/ai-tells-vi-blacklist.md](references/ai-tells-vi-blacklist.md) để biết khi nào cần sửa và khi nào nên giữ nguyên.
3. Đọc lại hai đoạn liền nhau theo [hướng dẫn tiếng Việt](references/vietnamese-grammar.md). Kiểm tra từ quy chiếu, ý lặp, quan hệ giữa bằng chứng và kết luận. Giữ cách viết cũ khi phương án thay thế chỉ khác sở thích.
4. **Đối chiếu từng mệnh đề theo hai chiều với bản gốc:** Kiểm tra xem có vô tình làm mất dữ kiện nào hoặc tự thêm ý mới nào không; rà lại chủ thể, mẫu số, thứ tự sự kiện, phạm vi phủ định và mức khẳng định.

### Pha 3 — Kiểm tra sơ bộ trước khi giao

Khi biên tập, phân biệt ba trường hợp. Giữ câu đã rõ. Chỉnh đúng chỗ gây hiểu nhầm. Nếu việc sửa đòi hỏi đoán số liệu, chủ thể hoặc nguyên nhân, giữ nguyên phần chưa rõ và ghi chú riêng. Không sửa trích dẫn trực tiếp chỉ vì câu trích chưa tự nhiên.

Khi có bản trước và bản sau, dùng [công cụ so sánh](scripts/compare_edits.py) theo [hướng dẫn đối chiếu](references/edit-review.md). Xem cả những thay đổi không có cảnh báo bằng tùy chọn --all, nhất là đổi chủ thể, chuyển vị trí “chỉ” hoặc dời nguồn. Đối chiếu trong phạm vi người dùng yêu cầu. Khi chỉ có một bản, không tạo ra bản gốc giả định.

```bash
python -B scripts/compare_edits.py "truoc.docx" "sau.docx"
```

Chạy công cụ kiểm tra chỉ đọc (từ thư mục chứa `SKILL.md` bằng Python 3.9+):

```bash
python scripts/check_vi_style.py "duong-dan-den-ban-thao.docx"
```

- **Cách đọc kết quả script:** Các chỉ số nhịp câu và mật độ từ ngữ chỉ dùng để **mô tả và cảnh báo lệch cực đoan** (như chuỗi câu cụt kiểu ChatGPT, câu dài >55 đơn vị, hay tẩy trắng `"được"` cực đoan) — **không phải tiêu chuẩn chấm điểm văn người hay AI**. Đọc từng gợi ý trong đúng ngữ cảnh trước khi quyết định sửa hay giữ.
- **Lưu ý phạm vi công cụ:** `check_vi_style.py` chỉ đọc `.md` và `.docx`; số đơn vị cách trắng không tương đương số từ tiếng Việt; công cụ không tự xác minh nguồn trích dẫn hay bố cục trang in. Khi giao bản sửa cho người dùng, tách riêng ghi chú kiểm chứng khỏi phần nội dung chính để dùng ngay.


### Kiểm tra phạm vi đã đọc

- Đối chiếu vị trí bắt đầu với phần thân bài. Khối Word là thứ tự phần tử trong thân tài liệu, không phải số trang. Kiểm tra riêng chú thích, mục lục, đoạn trong hộp văn bản và danh sách đánh số bằng kiểu kế thừa. Công cụ dự đoán từ kiểu đoạn, chữ hoa, dấu câu và cấp danh sách trực tiếp nên có thể bỏ sót hoặc báo nhầm.
- Một chuỗi ngắn liên tục trong cùng đoạn chỉ tính một lần. Cảnh báo mở đoạn lặp áp dụng cho một số cụm nối lặp ba đoạn liền nhau. Đọc cả đoạn trước khi kết luận. Không thay thuật ngữ, xóa dấu câu hay thêm “được” để giảm số gợi ý.
- Khi thay đổi bộ kiểm tra, chạy `python -B scripts/test_vi_style.py`. Kiểm tra cả câu cần sửa và câu cần giữ, gồm các dẫn chiếu dễ lẫn với chú thích.


### Đối chiếu ngữ liệu theo thể loại

Khi cần đánh giá nhịp văn, xem [bảng v2.3 và cách chọn mẫu](references/vi-tech-prose-corpus.md#thong-ke). Ưu tiên đối chiếu với đoạn cùng chức năng trong bản đã được duyệt. Trong tóm tắt, kiểm tra xem có phân biệt được mục tiêu, cách làm và kết quả hay không. Trong thân bài, kiểm tra câu dẫn và quan hệ giữa các bước. Không áp độ dài của tóm tắt cho một chương hay sửa cho khớp mức trung bình.

Để tính lại, chạy `python -B scripts/corpus_stats.py`. [Công cụ thống kê](scripts/corpus_stats.py) đọc [số đếm đã lưu](references/corpus-counts.json) và đo lại 15 trích đoạn trong skill. Chỉ chạy khi kiểm tra ngữ liệu. Xem hướng dẫn ở bảng v2.3 để kiểm chứng với nguồn ngoài.
