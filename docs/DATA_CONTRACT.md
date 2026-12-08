# Data Contract — Quy ước dữ liệu chung (`event_packet.json`)

Để 5 người code và test từng chặng độc lập mà khi ghép lại khớp 100%, mọi module đều đọc và ghi bổ sung vào **cùng 1 cấu trúc JSON** dưới đây.

```json
{
  "event_id": "evt_20261215_201500",
  "camera_id": "cam_utehy_01",
  "gps": "20.9333,106.0500",
  "timestamp": "2026-12-15T20:15:00",
  "clip_path": "outputs/clips/evt_20261215_201500.mp4",
  "collision_frame_idx": 150,
  "vehicle_count": 2,
  "is_severe_head_on": false,
  "tracks": [
    {
      "track_id": 12,
      "class_name": "car",
      "color_guess": "white",
      "bbox_history": [[120, 300, 260, 410]],
      "speed_history": [42.5, 40.1, 0.0]
    },
    {
      "track_id": 18,
      "class_name": "motorcycle",
      "color_guess": "red",
      "bbox_history": [[240, 310, 290, 390]],
      "speed_history": [30.0, 28.5, 0.0]
    }
  ],
  "reasoning_result": {
    "fault_track_id": 12,
    "victim_track_id": 18,
    "cause_summary": "Xe ô tô ID 12 chuyển làn tạt đầu cắt mặt xe máy ID 18.",
    "hit_and_run": true,
    "suspect_info": {
      "vehicle_type": "Ô tô con",
      "color": "Trắng",
      "plate_text": "89A-99999",
      "escape_direction": "Đi thẳng về hướng ngã tư"
    },
    "suspect_snapshot": "outputs/snapshots/evt_20261215_201500_suspect.jpg"
  },
  "severity_result": {
    "status": "critical",
    "immobile_seconds": 12.4,
    "max_torso_angle_deg": 78.5,
    "need_emergency_alert": true
  },
  "plate_result": {
    "quality_branch": "motion_blur_voting",
    "blur_score": 68.4,
    "plate_text": "89A-12345",
    "registry_found": true,
    "owner_name": "Nguyễn Văn A",
    "contacts": ["0912000001", "0988000002"]
  },
  "alert_result": {
    "voice_call_status": "ringing_timeout_p1_answered_p2",
    "telegram_sent": true,
    "maps_link": "https://www.google.com/maps?q=20.9333,106.0500"
  }
}
```

### Quy ước giá trị Enum
- `severity_result.status`: `"minor_scratch"` (va quẹt nhẹ $\le 3\text{s}$), `"critical"` (bất động $> 10\text{s}$), `"unknown"`.
- `plate_result.quality_branch`: `"clear_ocr"`, `"motion_blur_voting"`, `"partial_fuzzy_db"`, `"unidentified"`.
