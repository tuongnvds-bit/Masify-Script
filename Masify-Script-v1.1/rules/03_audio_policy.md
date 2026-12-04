# 03. Chính sách Xử lý Âm thanh Gốc (Original Audio Policy)

## 1. Chế độ mặc định (Không có yêu cầu giữ âm thanh gốc)
- Tham số cấu hình: `"keep_original_audio": []`
- **Hành động:** Loại bỏ hoàn toàn âm thanh gốc (`-an` hoặc `volume=0` toàn bộ track gốc) trước khi ghép voiceover tiếng Tây Ban Nha và nhạc nền mới.

## 2. Chế độ giữ âm thanh gốc chọn lọc (Selective SFX Retention)
Áp dụng khi có yêu cầu giữ các đoạn âm thanh gốc giúp chứng minh công dụng sản phẩm (tiếng hít thở qua mũi, tiếng *«tách»* nam châm, tiếng rung âm thoa 128Hz, tiếng bấm nút/mở nắp ASMR...).

- Tham số cấu hình:
  ```json
  {
    "audio_mode": "selective_keep",
    "fade_seconds": 0.10,
    "keep_original_audio": [
      [2.1, 3.6],
      [6.6, 10.1]
    ]
  }
  ```
- **Quy tắc bắt buộc:**
  1. Chỉ giữ nguyên âm lượng gốc (`volume=1`) đúng trong các khoảng `[start_s, end_s]` đã khai báo.
  2. Tắt 100% âm thanh gốc (`volume=0`) trên tất cả các phân đoạn có lời thoại gốc để tránh đè giọng khi lồng voiceover mới.
  3. Áp dụng chuyển mượt (`fade in/out` từ `0.08s` đến `0.15s`) tại ranh giới đóng/mở âm thanh gốc để tránh tiếng nổ tách.
  4. Kịch bản tiếng Tây Ban Nha và track voiceover mới phải ngắt nghỉ chính xác trước mốc `start_s` và chỉ đọc tiếp sau mốc `end_s`.

## 3. Lệnh FFmpeg tham khảo
Trích xuất nhanh từng đoạn âm thanh/video giữ nguyên tiếng gốc:
```bash
ffmpeg -i input.mp4 -ss 00:00:02.1 -to 00:00:03.6 -c copy clip_sfx_01.mp4
```

Tắt tiếng gốc ngoài các khoảng giữ lại (ví dụ giữ `2.1–3.6s` và `6.6–10.1s`):
```bash
ffmpeg -i input.mp4 -af "volume=0:enable='not(between(t,2.1,3.6)+between(t,6.6,10.1))'" -c:v copy output_selective_audio.mp4
```
