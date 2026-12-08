"""Khung pipeline tổng thể nối 5 chặng (sẽ hoàn thiện dần qua từng tuần)."""
import yaml
from pathlib import Path


def load_config(path: str = "configs/config.yaml") -> dict:
    """Đọc cấu hình tham số từ file YAML."""
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def main() -> None:
    cfg = load_config()
    print("=== Traffic-VLLM Pipeline Khởi động ===")
    print(f"Nguồn camera: {cfg['camera']['source']}")
    print("Sẵn sàng! Bắt đầu code từ Tuần 2 theo docs/ROADMAP_WEEKLY.md.")


if __name__ == "__main__":
    main()
