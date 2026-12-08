# Hướng dẫn đọc bài báo khoa học nhanh cho nhóm (Tuần 1)

**Nguyên tắc:** Không dịch từng chữ từ đầu đến cuối! Mỗi bài chỉ đọc tối đa 1.5 giờ theo 3 lượt:
1. **Lượt 1 (15 phút):** Đọc Title, Abstract, xem Hình kiến trúc (Figure 1/2), đọc Conclusion.
2. **Lượt 2 (45 phút):** Đọc phần Methodology để tìm công thức, luồng xử lý, ngưỡng tham số.
3. **Lượt 3 (30 phút):** Đọc phần Experiments xem độ đo (Metrics) và hạn chế của bài báo.

---

## Mẫu file tóm tắt (Tạo trong `docs/paper_notes/`)
Mỗi buổi đọc chung xong, nhóm ghi lại đúng 5 mục ngắn này:
```markdown
# Tên bài báo (Năm - Hội nghị)
1. **Bài toán giải quyết:** ...
2. **Ý tưởng cốt lõi:** ...
3. **Input / Output:** ...
4. **Độ đo (Metrics) sử dụng:** ...
5. **Thứ nhóm mình lấy về để code:** ...
```

## 4 Bài báo cần đọc trong Tuần 1
1. **UniTraffic-Agent (ECCV 2026)** — Học *Local Dense Sampling* quanh thời điểm va chạm + *Temporal Grounding* trước khi đưa vào MLLM suy luận nhân quả.
2. **Flexible Frame Selection for Efficient Video Reasoning (CVPR 2025)** — Học cách lọc ra ít frame quan trọng nhất để giảm tải GPU khi chạy Video-LLM.
3. **VRU-Accident (ICCV 2025) & DoTA (CVPR 2020)** — Học kịch bản va chạm xe máy/người đi bộ (VRU), cách bắt va chạm bằng IoU và bộ chỉ số đánh giá.
4. **Real-Time Fall and Physical Trauma Detection Using Human Pose Estimation (C. Bao et al., 2022)** — Học công thức tính góc nghiêng cột sống từ 17 điểm xương COCO.
