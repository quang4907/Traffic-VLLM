# Traffic-VLLM — Nghiên cứu mô hình suy luận video tai nạn giao thông và cảnh báo khẩn cấp sử dụng Video-LLM

> **Mã đề tài:** `UTEHY.S.2027.001` | **Đơn vị:** Khoa CNTT — Trường ĐH Sư phạm Kỹ thuật Hưng Yên (UTEHY)  
> **Thời gian:** 09/2026 – 04/2027 | **GitHub chính:** [Quang4907/Traffic-VLLM](https://github.com/Quang4907/Traffic-VLLM)

---

## 1. Thành viên & Giảng viên hướng dẫn
- **GVHD 1:** ThS. Nguyễn Anh Hải
- **GVHD 2:** TS. Nguyễn Văn Quyết
- **Nhóm nghiên cứu (Lớp 12425TN):**
  1. Giang Anh Quang (Chủ nhiệm đề tài)
  2. Trần Tiến Minh
  3. Huỳnh Thị Thu Hoài
  4. Vũ Tuấn Anh
  5. Giang Minh Thủy

> **Mô hình làm việc nhóm:** *Thử nghiệm song song & Đánh giá chéo (Parallel Experimentation & Peer Review)*. Cả 5 thành viên cùng làm chung từng chặng, thử nhiều phương án trên cùng bộ clip test, soi lỗi chéo và chọn bản tốt nhất để gộp vào `dev`.

---

## 2. Kiến trúc hệ thống (2 Tầng xử lý Camera trực tiếp)

```text
[Camera Live / Stream]
       │
       ▼
┌──────────────────────────────────────────────────────────┐
│ TẦNG 1 (Nhẹ - Chạy 24/7): modules/ingestion/             │
│  • Ring Buffer (giữ 5s quá khứ trong RAM)                │
│  • YOLOv8 + ByteTrack (lấy ID, bbox, vận tốc, quỹ đạo)   │
│  • Trigger va chạm -> Cắt clip 17s (5s trước + 12s sau)  │
└──────────────────────┬───────────────────────────────────┘
                       │ (Chỉ kích hoạt khi có biến cố)
                       ▼
┌──────────────────────────────────────────────────────────┐
│ TẦNG 2 & 3 (Sâu - Theo sự kiện):                         │
│  1. modules/causal_reasoning/ : Phân định lỗi + Bỏ chạy  │
│  2. modules/pose_severity/    : YOLOv8-Pose (>10s vs 2s) │
│  3. modules/plate_ocr/        : OCR 4 nhánh + CSDL       │
│  4. modules/alerting/         : Gọi AI + Telegram + GPS  │
│  5. dashboard/                : Web Dashboard Streamlit  │
└──────────────────────────────────────────────────────────┘
```

---

## 3. Tài liệu quan trọng trong Repo (Đọc theo thứ tự này!)
1. 📖 **[Hướng dẫn dùng GitHub chi tiết mọi trường hợp](docs/GITHUB_GUIDE.md)** *(Bắt buộc đọc trước khi code)*
2. 📅 **[Kế hoạch công việc chi tiết từng tuần & từng ngày](docs/ROADMAP_WEEKLY.md)** *(Từ Tuần 1 đến Tuần 16)*
3. 🔗 **[Quy ước dữ liệu chung — Data Contract (`event_packet.json`)](docs/DATA_CONTRACT.md)**
4. 📚 **[Hướng dẫn đọc 4 bài báo cốt lõi](docs/PAPER_READING_GUIDE.md)**

---

## 4. Cài đặt môi trường nhanh (5 máy làm giống nhau)

```bash
# 1. Tạo môi trường ảo Python
python -m venv venv

# 2. Bật môi trường (Windows PowerShell / CMD)
venv\Scripts\activate

# 3. Cài thư viện
pip install -r requirements.txt

# 4. Tạo file cấu hình bí mật từ file mẫu
copy .env.example .env
```

---

## 5. Cấu trúc thư mục
```text
Traffic-VLLM/
├── configs/config.yaml          # Ngưỡng tham số toàn hệ thống
├── docs/                        # Toàn bộ hướng dẫn GitHub, lịch tuần, tóm tắt báo
├── modules/
│   ├── ingestion/               # Chặng 1: Đọc camera, Ring Buffer, ByteTrack, Trigger
│   ├── causal_reasoning/        # Chặng 2: VLM phân định vai trò + Phát hiện bỏ chạy
│   ├── pose_severity/           # Chặng 3: YOLOv8-Pose đo góc nghiêng & bất động
│   ├── plate_ocr/               # Chặng 4: Đọc biển số 4 nhánh + đối soát CSDL
│   └── alerting/                # Chặng 5: Voice AI TTS + Telegram/SMS + FastAPI
├── database/                    # SQLite schema & dữ liệu giả lập test
├── dashboard/                   # Web Dashboard (Streamlit)
├── sample_clips/                # Nơi chứa clip test (không push lên GitHub)
├── tests/                       # Script test từng chặng
└── pipeline.py                  # File chạy tổng thể End-to-End
```
