# Mẫu Đầu ra Chuẩn (Output Deliverable Template)

Mỗi video sau khi xử lý phải xuất đầy đủ 4 phần theo đúng thứ tự sau:

---

## Phần 1: Tóm tắt chỉ số & Cân đối thời lượng
- **Thời lượng video gốc:** `XX,X giây` *(Thời lượng thoại thực tế: `YY,Y giây`)*
- **Bản gốc:** `AAA từ` (`~BBB WPM` → áp dụng quy chuẩn giảm `25%` hoặc `30%`)
- **Bản tiếng Tây Ban Nha (*Castellano*):** `CCC từ` (`DDD ký tự` — giảm `EE,E%`)
- **Ước tính thời lượng đọc:** `~XX–YY giây` (khớp khung hình gốc)

## Phần 2: Kịch bản tiếng Tây Ban Nha hoàn chỉnh (Copy thẳng vào ElevenLabs)
```text
[Dán kịch bản Castellano sạch, ngắt đoạn tự nhiên; ghi rõ phân vai hoặc mốc nghỉ SFX nếu có]
```

## Phần 3: Bảng đối chiếu từng phân cảnh (Gốc – Castellano – Việt kiểm soát)

| Mốc thời gian & Số từ (Gốc → TBN) | Lời thoại gốc | Tiếng Tây Ban Nha tối ưu (*Castellano*) | Dịch nghĩa tiếng Việt (Kiểm soát) | Ghi chú khớp hình & Bản địa hóa |
| :--- | :--- | :--- | :--- | :--- |
| **00:00 – 00:05**<br>*(XX → YY từ)* | ... | ... | ... | Khớp cảnh..., quy đổi đơn vị/từ vựng... |

## Phần 4: Lưu ý hậu kỳ, Âm thanh & Chạy quảng cáo
- **Âm thanh gốc:** Tắt 100% (mặc định) HOẶC kèm JSON `keep_original_audio` + lệnh FFmpeg trích SFX.
- **CTA chuẩn đã áp dụng (`rules/05_cta_policy.md`):** Xác nhận đã chuyển sang ưu đãi **Miễn phí ship cho 100 đơn hàng + Dùng thử 30 ngày hoàn tiền** và ghi chú các nhãn ưu đãi cũ (`50% OFF`, `60 days`, `100 nights`...) cần che trên hình.
- **Chữ trên màn hình (Text Overlay / Burned-in Subtitles):** Danh sách chữ tiếng Anh/Mỹ Latinh cần che hoặc Việt/TBN hóa.
- **Cấu hình giọng AI (ElevenLabs):** Gợi ý giọng đọc và mức `Speed` (`0.90x – 1.10x`).
- **Phương án Meta-safe (nếu có từ khóa y tế nhạy cảm):** Đề xuất câu thay thế có cùng độ dài.
