# Kế hoạch công việc chi tiết từng tuần & từng ngày (08/12/2026 – 04/2027)

> **Cách vận hành:** Mỗi tuần cả 5 người tập trung làm chung 1 chặng. Cuối tuần chấm điểm chéo các phương án và gộp bản tốt nhất vào `dev`.

---

## TUẦN 1 (08/12 – 14/12/2026): Hạ tầng GitHub, Môi trường & Đọc 4 Bài báo
- **Ngày 1 (Thứ 3):**
  - Quang đẩy repo `Traffic-VLLM` lên `github.com/Quang4907/Traffic-VLLM`, mời 4 bạn, khóa `main`, lập Kanban Board.
  - Cả 5 máy cài `python -m venv venv` và `pip install -r requirements.txt`. Chạy thử `python -c "import ultralytics; print('OK')"`.
- **Ngày 2–5 (Mỗi tối 45 phút họp Discord đọc chung 1 bài báo):**
  - Ngày 2: Đọc `UniTraffic-Agent (ECCV 2026)` $\rightarrow$ ghi tóm tắt vào `docs/paper_notes/01_unitraffic_agent.md`.
  - Ngày 3: Đọc `Flexible Frame Selection (CVPR 2025)` $\rightarrow$ ghi vào `docs/paper_notes/02_frame_selection.md`.
  - Ngày 4: Đọc `VRU-Accident (ICCV 2025)` + `DoTA (CVPR 2020)` $\rightarrow$ ghi vào `docs/paper_notes/03_vru_dota.md`.
  - Ngày 5: Đọc `Human Pose Estimation (C. Bao, 2022)` $\rightarrow$ ghi vào `docs/paper_notes/04_pose_fall.md`.
- **Ngày 6–7:**
  - Tải 5 clip tai nạn ngắn trên mạng bỏ lên Google Drive nhóm (tự ngã, tạt đầu bỏ chạy, mở cửa ô tô, va quẹt đứng dậy ngay, đối đầu nặng) $\rightarrow$ tải về bỏ vào `sample_clips/`.
  - Đọc kỹ `docs/DATA_CONTRACT.md` để thống nhất cấu trúc JSON.

---

## TUẦN 2 (15/12 – 21/12/2026): CHẶNG 1 — Camera Live, ByteTrack & Trigger Va chạm
*Cả 5 người tạo nhánh `exp/<ten>-tuan2` từ `dev`, cùng code Chặng 1 trong `modules/ingestion/`.*

- **Ngày 1–2:** Viết đọc video theo đúng FPS thật + **Ring Buffer** (`collections.deque(maxlen=150)`) giữ 5s quá khứ. Chạy `YOLOv8 + ByteTrack` vẽ số ID và đường quỹ đạo lên khung hình.
- **Ngày 3–4:** Tự viết logic **Trigger va chạm** (IoU 2 xe chạm nhau + giảm tốc đột ngột, hoặc 1 xe tự ngã lật bbox). Thử các ngưỡng khác nhau trên 5 clip mẫu.
- **Ngày 5:** Khi Trigger nổ $\rightarrow$ quay thêm 12s sau va chạm, xuất ra clip 17s + file `event_packet.json` (gồm phân nhánh `1 xe` / `>=2 xe` / `va chạm cực nặng`).
- **Ngày 6–7 (Họp nhóm):** Chạy thử 5 bản của 5 người trên 5 clip mẫu. Bản nào bắt đúng 5/5 clip ít báo giả nhất $\rightarrow$ Merge vào `dev`.

---

## TUẦN 3 (22/12 – 28/12/2026): CHẶNG 2 — Suy luận Nhân quả & Bắt Xe Bỏ chạy (Video-LLM)
*Cả 5 người kéo `dev` về, tạo nhánh `exp/<ten>-tuan3`, cùng làm `modules/causal_reasoning/`.*

- **Ngày 1–2:** Viết hàm **Visual Prompting**: lọc 8–12 frame quanh điểm va chạm, vẽ số ID to + mũi tên hướng đi lên ảnh để VLM không bị lừa bẫy *"xe đúng đâm xe tĩnh"*.
- **Ngày 3–4 (Thi viết Prompt):** Cả 5 người tự viết prompt gọi VLM (Gemini API / Qwen2.5-VL) trả về JSON `fault_track_id`, `victim_track_id`, `cause_summary`.
- **Ngày 5:** Viết logic **Phát hiện bỏ chạy (Hit-and-run)** bằng cách kiểm tra tọa độ `fault_track_id` trong 10s cuối clip: đứng im $\rightarrow$ `Ở lại hiện trường`; đi xa/rời khỏi khung $\rightarrow$ `Bỏ chạy` + cắt ảnh rõ nhất (`suspect.jpg`) + trích `dòng xe, màu sắc, hướng đi`.
- **Ngày 6–7 (Họp nhóm):** So sánh độ chính xác phân định lỗi của 5 prompt $\rightarrow$ gộp bản tốt nhất vào `dev`.

---

## TUẦN 4 (29/12/2026 – 04/01/2027): CHẶNG 3 — `YOLOv8-Pose` Đánh giá Nguy cấp
*Cả 5 người kéo `dev` về, tạo nhánh `exp/<ten>-tuan4`, cùng làm `modules/pose_severity/`.*

- **Ngày 1–2:** Chạy `yolov8n-pose.pt` lấy 17 điểm xương người đi xe máy sau va chạm.
- **Ngày 3–4:** Tính trung điểm vai (`5,6`) và hông (`11,12`) $\rightarrow$ tính góc nghiêng cột sống. Viết bộ đếm thời gian bất động liên tục: $\le 3\text{s}$ đứng dậy $\rightarrow$ `Va quẹt nhẹ`; $> 10\text{s}$ $\rightarrow$ `Nguy cấp`.
- **Ngày 5:** Test thêm clip *dừng đèn đỏ chống chân nghiêng* để tinh chỉnh góc và chống báo động giả.
- **Ngày 6–7 (Họp nhóm):** So kết quả, gộp bản chính xác nhất vào `dev`.

---

## TUẦN 5 (05/01 – 11/01/2027): CHẶNG 4 — Biển số 4 nhánh & CSDL Khẩn cấp
*Cả 5 người kéo `dev` về, tạo nhánh `exp/<ten>-tuan5`, cùng làm `modules/plate_ocr/` và `database/`.*

- **Ngày 1:** Chạy `database/seed_mock_data.py` tạo `emergency.db` với 20–30 xe giả lập.
- **Ngày 2–3:** Cắt vùng biển số xe nạn nhân + chạy `EasyOCR`, viết hàm chấm độ mờ `cv2.Laplacian(...).var()`.
- **Ngày 4–5:** Hoàn thiện đủ 4 nhánh:
  1. Rõ nét $\rightarrow$ OCR thẳng.
  2. Mờ nhòe $\rightarrow$ Lấy 10 frame nét nhất bỏ phiếu từng ký tự (Multi-frame voting).
  3. Mất 1–2 số $\rightarrow$ Truy vấn SQL kết hợp `[Dòng xe] + [Màu xe] + [Ký tự còn lại]`.
  4. Che 100% $\rightarrow$ Trả về `Chưa định danh`.
- **Ngày 6–7 (Họp nhóm):** Chấm điểm độ chính xác OCR giữa các bản, gộp bản tốt nhất vào `dev`.

---

## TUẦN 6 (12/01 – 18/01/2027): CHẶNG 5 — Cảnh báo 2 bước & Web Dashboard
*(Phần kỹ thuật giao diện — cử 1–2 bạn gõ chính hoặc ngồi share màn hình làm chung, các bạn còn lại test & review).*

- **Ngày 1–2:** Tạo Telegram Bot qua `@BotFather`, viết hàm gửi tin nhắn kèm link Google Maps + ảnh `suspect.jpg`.
- **Ngày 3–4:** Viết mô phỏng **Bước 1 Voice Call AI** dùng `edge-tts` đọc tiếng Việt, mô phỏng logic đổ 3 chuông SĐT 1 không nghe $\rightarrow$ chuyển SĐT 2.
- **Ngày 5–6:** Dựng Web Dashboard bằng `Streamlit` (`dashboard/app.py`) gồm 4 tab: Camera Live, Cảnh báo Nguy cấp, Sự cố nhẹ/Chưa định danh, Quản lý Danh bạ Tự nguyện.
- **Ngày 7:** Gộp toàn bộ vào `dev`.

---

## TUẦN 7 (19/01 – 25/01/2027): GHÉP MẠCH END-TO-END & BÁO CÁO GIỮA KỲ
- **Ngày 1–4:** Ngồi chung nối 5 chặng trong `pipeline.py` dùng `threading` + `queue.Queue` (Tầng 1 quay không lag khi Tầng 2 đang suy luận).
- **Ngày 5–7:** Chạy thử đủ 6 kịch bản trong Thuyết minh. Họp báo cáo giữa kỳ với **ThS. Nguyễn Anh Hải** và **TS. Nguyễn Văn Quyết**.

---

## TUẦN 8–9 (Cuối T1 – Giữa T2/2027 — Nghỉ Tết): Viết phần Lý thuyết Báo cáo & Gom Bộ Test
- Cả nhóm mở 1 Google Docs chung viết Chương 1 (Tổng quan) và Chương 2 (Phương pháp & Kiến trúc hệ thống).
- Bắt đầu gom/chuẩn hóa bộ 30–50 video test đủ các tình huống để sau Tết chạy lấy số liệu.

---

## TUẦN 10–12 (Cuối T2 – Giữa T3/2027): Tối ưu & Chạy Thực nghiệm lấy Số liệu
- Chạy hết bộ video test qua hệ thống, lập 4 bảng số liệu cho báo cáo:
  1. Độ chính xác bắt điểm va chạm (Tầng 1).
  2. Độ chính xác phân định vai trò (So sánh: *chỉ dùng quy tắc vận tốc* vs *ByteTrack + Video-LLM*).
  3. Tỷ lệ giảm báo động giả nhờ `YOLOv8-Pose`.
  4. Độ chính xác OCR (1 frame vs Voting 10 frame vs Truy vấn mờ) & thời gian phản hồi trung bình.

---

## TUẦN 13–16 (Cuối T3 – 04/2027): Hoàn thiện Demo, Báo cáo Tổng kết & Tập Bảo vệ
- **Tuần 13–14:** Dọn code sạch, tạo Pull Request gộp `dev` $\rightarrow$ `main`, quay video demo dự phòng.
- **Tuần 15:** Hoàn thiện báo cáo tổng kết chuẩn mẫu UTEHY, chèn bảng số liệu & ảnh Dashboard.
- **Tuần 16:** Làm 12–15 slide thuyết trình. Cả 5 người tập bảo vệ và hỏi vặn chéo nhau mọi chi tiết trong code.
