from pathlib import Path
from config import BASE_PATH


# ===== НАСТРОЙКИ =====
ROOT_FOLDER = BASE_PATH
RECURSIVE = True

MAX_IMAGE_MB = 1
MAX_VIDEO_MB = 5

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}
VIDEO_EXTS = {".mp4", ".mov", ".avi", ".mkv", ".webm"}
# =====================

MAX_IMAGE_BYTES = MAX_IMAGE_MB * 1024 * 1024
MAX_VIDEO_BYTES = MAX_VIDEO_MB * 1024 * 1024


def check_file(file_path: Path):
    size = file_path.stat().st_size

    if file_path.suffix.lower() in IMAGE_EXTS:
        if size <= MAX_IMAGE_BYTES:
            print(f"✅ Фото подходит: {file_path} ({size / 1024 / 1024:.2f} MB)")
        else:
            print(f"❌ Фото превышает 1MB: {file_path} ({size / 1024 / 1024:.2f} MB)")

    elif file_path.suffix.lower() in VIDEO_EXTS:
        if size <= MAX_VIDEO_BYTES:
            print(f"✅ Видео подходит: {file_path} ({size / 1024 / 1024:.2f} MB)")
        else:
            print(f"❌ Видео превышает 5MB: {file_path} ({size / 1024 / 1024:.2f} MB)")


def run():
    root = Path(ROOT_FOLDER)
    files = root.rglob("*") if RECURSIVE else root.glob("*")

    for file in files:
        if file.is_file():
            check_file(file)


if __name__ == "__main__":
    run()