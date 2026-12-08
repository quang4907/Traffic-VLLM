"""Tạo dữ liệu giả lập (20 xe) cho bảng Danh bạ Khẩn cấp Tự nguyện để test."""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "emergency.db"
SCHEMA_PATH = Path(__file__).parent / "schema.sql"

MOCK_VEHICLES = [
    ("89A12345", "Ô tô con", "Trắng", "Nguyễn Văn An", "0912000001", "0988000001"),
    ("89B156789", "Xe máy Wave", "Đỏ", "Trần Thị Bình", "0912000002", "0988000002"),
    ("89C23456", "Xe tải nhỏ", "Xanh", "Lê Văn Cường", "0912000003", "0988000003"),
    ("29A67890", "Ô tô bán tải", "Đen", "Phạm Minh Đức", "0912000004", "0988000004"),
    ("89E111222", "Xe máy Vision", "Trắng", "Hoàng Thu Hà", "0912000005", "0988000005"),
]


def init_db() -> None:
    """Khởi tạo bảng và chèn dữ liệu mẫu."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
        conn.executemany(
            """
            INSERT OR IGNORE INTO opt_in_registry
            (plate_number, vehicle_type, color, owner_name, phone_1, phone_2)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            MOCK_VEHICLES,
        )
        conn.commit()
    print(f"Đã khởi tạo CSDL tại: {DB_PATH}")


if __name__ == "__main__":
    init_db()
