# Masify-Script — Quy trình Bản địa hóa Kịch bản Video sang Tiếng Tây Ban Nha (Castellano)

Kho lưu trữ chuẩn hóa toàn bộ luật dịch, quy chuẩn cân đối thời lượng, chính sách xử lý âm thanh gốc và bộ kiểm định tự động (timing QA) để chuyển ngữ kịch bản video quảng cáo sang **tiếng Tây Ban Nha chuẩn bản xứ (*Castellano*, ngôi *tú*)** cho thị trường Tây Ban Nha.

---

## Cấu trúc thư mục

```text
Masify-Script/
├── README.md                              # Tài liệu tổng quan & SOP 6 bước
├── .gitignore                             # Tự động loại trừ file media nặng (.mp4, .mp3, .wav)
├── rules/
│   ├── 01_castellano_style.md             # Luật dịch Castellano, từ vựng chuẩn/cấm & quy đổi đơn vị
│   ├── 02_timing_calibration.md           # Công thức nén từ (-25% / -30%) & định mức giọng ElevenLabs
│   ├── 03_audio_policy.md                 # Chính sách tắt/giữ âm thanh gốc (keep_original_audio)
│   ├── 04_meta_ads_compliance.md          # Checklist tránh từ khóa vi phạm chính sách y tế Meta Ads
│   └── 05_cta_policy.md                   # Chính sách ghi đè CTA bắt buộc (Freeship 100 đơn + Dùng thử 30 ngày hoàn tiền)
├── templates/
│   ├── agent_system_prompt.md             # System prompt nạp cho AI Agent khi nhận video mới
│   └── output_template.md                 # Mẫu đầu ra 4 phần chuẩn cho team Dựng & Media Buyer
├── scripts/
│   └── check_timing.py                    # Script Python kiểm tra số từ, ký tự đọc & cảnh báo tràn cảnh
└── jobs/
    └── example_intake_4levels/            # Mẫu hoàn chỉnh một job có giữ âm thanh hít thở gốc
        ├── script_es.txt                  # Bản sạch chỉ gồm lời thoại để dán vào ElevenLabs
        ├── audio_config.json              # Mốc giữ âm thanh gốc & tham số tốc độ đọc
        └── scenes_audit.json              # Dữ liệu mẫu để chạy thử scripts/check_timing.py
```

---

## Quy trình 6 bước khi nhận một video mới

1. **Bóc tách đa phương thức (Video + Audio + Visual Audit):**
   - Ghi nhận tổng thời lượng video, khoảng intro/outro không thoại và chia transcript theo từng phân cảnh (`MM:SS – MM:SS`).
   - Soi khung hình để xác nhận **tên thương hiệu in trên hộp/thân máy**, các thao tác sản phẩm cần khớp lời, phụ đề đốt sẵn (*burned-in subtitles*), đơn vị Mỹ (`°F`, `lbs`, `$`) hoặc chữ sót cần che.
2. **Xác định vùng thoại thực tế & Chính sách âm thanh gốc (`rules/03_audio_policy.md`):**
   - Mặc định tắt 100% âm thanh gốc.
   - Nếu có yêu cầu giữ tiếng hít thở, tiếng hút nam châm, tiếng rung âm thoa hoặc ASMR: khoanh chính xác thành mảng `keep_original_audio: [[start_s, end_s], ...]` và trừ phần thời gian này ra khỏi thời lượng thoại thực tế.
3. **Đo nhịp nói gốc & Tính ngân sách từ (`rules/02_timing_calibration.md`):**
   - Nhịp bình thường / bác sĩ giải thích (`155–190 WPM`): **giảm ~25% số từ**.
   - Nhịp nhanh / UGC (`200+ WPM`): **giảm ~30%–35% số từ**.
   - Luôn bung số & ký hiệu thành chữ đọc thực tế (`128 Hz` → *ciento veintiocho hercios*, `50%` → *cincuenta por ciento*) trước khi ước tính thời lượng.
4. **Chuyển ngữ & Bản địa hóa chuẩn Castellano (`rules/01_castellano_style.md`):**
   - Dùng thống nhất ngôi **tú**, ưu tiên thì quá khứ gần (*pretérito perfecto*), quy đổi toàn bộ đơn vị sang hệ châu Âu (`°C`, `kilos`, `euros`).
   - Kiểm tra câu từ nhạy cảm chính sách y tế theo `rules/04_meta_ads_compliance.md`.
   - **Bắt buộc chuyển toàn bộ CTA cuối video** sang chương trình **Miễn phí ship cho 100 đơn hàng và dùng thử 30 ngày hoàn tiền** theo `rules/05_cta_policy.md`.
5. **Chạy kiểm định thời lượng từng cảnh (`scripts/check_timing.py`):**
   ```bash
   python scripts/check_timing.py jobs/example_intake_4levels/scenes_audit.json
   ```
   - Đảm bảo không phân cảnh nào vượt quá khung hình gốc quá `0.8 giây` và tổng thời lượng có khoảng thở `1.5–3.0 giây`.
6. **Xuất bộ tài liệu 4 phần theo `templates/output_template.md`:**
   - Thống kê chỉ số → Kịch bản TBN sạch (`script_es.txt`) → Bảng đối chiếu 5 cột có tiếng Việt kiểm soát → Lưu ý hậu kỳ, che chữ gốc & cấu hình tốc độ giọng TTS.
