-- CSDL Danh bạ Khẩn cấp Tự nguyện (Opt-in Registry) & Lịch sử sự cố

CREATE TABLE IF NOT EXISTS opt_in_registry (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    plate_number TEXT NOT NULL UNIQUE,
    vehicle_type TEXT NOT NULL,
    color TEXT NOT NULL,
    owner_name TEXT NOT NULL,
    phone_1 TEXT NOT NULL,
    phone_2 TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS incidents (
    event_id TEXT PRIMARY KEY,
    camera_id TEXT NOT NULL,
    gps TEXT,
    timestamp TEXT NOT NULL,
    clip_path TEXT,
    severity_status TEXT,         -- minor_scratch | critical | unknown
    hit_and_run INTEGER DEFAULT 0,
    plate_text TEXT,
    quality_branch TEXT,
    fault_summary TEXT,
    alert_sent INTEGER DEFAULT 0
);
