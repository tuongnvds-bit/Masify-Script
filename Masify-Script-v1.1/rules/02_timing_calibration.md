# 02. Quy chuẩn Cân đối Số từ & Thời lượng Đọc (Timing Calibration)

Tiếng Tây Ban Nha trung bình có số âm tiết dài hơn tiếng Anh **20%–30%**. Dịch sát nghĩa từng chữ sẽ khiến voiceover bị tràn thời lượng video hoặc buộc phải tua nhanh làm mất tự nhiên.

## 1. Công thức chọn tỷ lệ giảm số từ
Trước khi dịch, đo tốc độ nói của bản gốc trên **thời lượng thoại thực tế (*Active Speech Window*)** (đã trừ intro/outro và các khoảng giữ âm thanh gốc):

$$\text{WPM}_{\text{gốc}} = \frac{\text{Tổng số từ bản gốc}}{\text{Thời lượng thoại thực tế (giây)} / 60}$$

| Nhóm tốc độ video gốc | Ngưỡng WPM gốc | Tỷ lệ giảm số từ mục tiêu (TBN viết) | Ứng dụng điển hình |
| :--- | :--- | :--- | :--- |
| **Nhịp bình thường / điềm đạm** | `155 – 190 WPM` | **Giảm ~25%** (`23% – 27%`) | Bác sĩ giải thích, video 3D giải phẫu, kể chuyện y khoa |
| **Nhịp nhanh / UGC năng lượng cao** | `200 – 245+ WPM` | **Giảm ~30% – 35%** | Review UGC cầm máy, video TikTok/Reels cắt nhanh, giọng Mexico nhanh |

## 2. Định mức tốc độ giọng TTS thực tế (ElevenLabs)
Ước tính thời lượng dựa trên **số ký tự đọc thực tế** (sau khi bung toàn bộ con số và ký hiệu thành chữ):

| Loại giọng ElevenLabs | Tốc độ ký tự đọc/giây | Tốc độ từ đọc/giây | Gợi ý chỉnh thanh `Speed` |
| :--- | :--- | :--- | :--- |
| **Ciro** (Giọng nam ấm, nhịp nhanh) | `~15.0 ký tự/giây` | `~2.51 từ/giây` | Video nhanh/UGC: `1.00x – 1.04x`<br>Video bác sĩ điềm đạm: `0.90x – 0.94x` |
| **Giọng nữ / bác sĩ tiêu chuẩn** | `~13.27 ký tự/giây` | `~2.31 từ/giây` | Video nhịp thường: `1.00x`<br>Video UGC nhanh: `1.05x – 1.10x` |

## 3. Quy tắc bung số trước khi đếm (Spoken Expansion)
Luôn tính độ dài thực tế khi đọc thành tiếng đối với các cụm số/ký hiệu dài âm tiết:
- `1943` → *mil novecientos cuarenta y tres* (33 ký tự ~ 2,2 giây)
- `528` → *quinientos veintiocho* (21 ký tự ~ 1,4 giây)
- `128 hercios` → *ciento veintiocho hercios* (25 ký tự ~ 1,7 giây)
- `50%` → *cincuenta por ciento* (20 ký tự ~ 1,3 giây)
- `42 a 45 grados` → *cuarenta y dos a cuarenta y cinco grados* (40 ký tự ~ 2,7 giây)

## 4. Ngưỡng kiểm định đạt chuẩn (QA Pass Criteria)
- **Từng phân cảnh:** Thời lượng ước tính không vượt quá thời lượng cảnh gốc quá `+0.8 giây`.
- **Tổng toàn bài:** Thời lượng đọc ước tính nằm trong khoảng `[Active Speech Window - 3.0s, Active Speech Window]`, đảm bảo đủ nhịp lấy hơi tự nhiên mà không bị trống hình ở cuối video.
