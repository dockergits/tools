# import subprocess
# from pathlib import Path

# # ===== НАСТРОЙКИ =====
# ROOT_FOLDER = r"C:\Python\Screenshots and Videos\2026-03"        # где искать видео
# RECURSIVE = True         # обходить подпапки
# CRF = 28                 # 18-23 почти без потерь, 28-32 сильнее сжатие
# PRESET = "medium"        # ultrafast / fast / medium / slow
# DELETE_ORIGINAL = False  # удалить оригинал после успешного сжатия
# VIDEO_EXTS = {".mp4", ".mov", ".avi", ".mkv", ".webm"}
# # =====================

# def compress_video(video_path: Path):
#     output_path = video_path.with_name(video_path.stem + "_compressed.mp4")

#     if output_path.exists():
#         print(f"⏭ Уже существует: {output_path.name}")
#         return

#     cmd = [
#         r"D:\ffmpeg-2026-02-26-git-6695528af6-full_build\bin\ffmpeg.exe",
#         "-i", str(video_path),
#         "-vcodec", "libx264",
#         "-crf", str(CRF),
#         "-preset", PRESET,
#         "-acodec", "aac",
#         "-b:a", "128k",
#         str(output_path)
#     ]

#     print(f"🎬 Сжимаю: {video_path.name}")
#     subprocess.run(cmd)

#     if output_path.exists() and DELETE_ORIGINAL:
#         video_path.unlink()
#         print(f"🗑 Удалён оригинал: {video_path.name}")


# def main():
#     root = Path(ROOT_FOLDER)

#     if RECURSIVE:
#         files = root.rglob("*")
#     else:
#         files = root.glob("*")

#     for file in files:
#         if file.is_file() and file.suffix.lower() in VIDEO_EXTS:
#             compress_video(file)


# if __name__ == "__main__":
#     main()

# import subprocess
# from pathlib import Path

# # ===== НАСТРОЙКИ =====
# ROOT_FOLDER = r"C:\Python\Обучение\test"        # где искать файлы
# RECURSIVE = True         # обходить подпапки

# # Видео
# CRF = 28                 # 18-23 почти без потерь, 28-32 сильнее сжатие
# PRESET = "medium"        # ultrafast / fast / medium / slow
# VIDEO_EXTS = {".mp4", ".mov", ".avi", ".mkv", ".webm"}

# # PNG (потери через палитру)
# COMPRESS_PNG = True
# PNG_MAX_COLORS = 128     # 256/128/64 — чем меньше, тем сильнее сжатие и больше потери
# IMAGE_EXTS = {".png"}

# # Удаление оригиналов
# DELETE_ORIGINALS = True  # удалить оригинал после успешного сжатия

# # ffmpeg
# FFMPEG = r"D:\ffmpeg-2026-02-26-git-6695528af6-full_build\bin\ffmpeg.exe"
# # =====================


# def run_cmd(cmd: list[str]) -> int:
#     """Запуск команды, возврат кода завершения."""
#     result = subprocess.run(cmd)
#     return result.returncode


# def compress_video(video_path: Path):
#     output_path = video_path.with_name(video_path.stem + "_compressed.mp4")

#     if output_path.exists():
#         print(f"⏭ Уже существует: {output_path.name}")
#         return

#     cmd = [
#         FFMPEG,
#         "-y",
#         "-i", str(video_path),
#         "-vcodec", "libx264",
#         "-crf", str(CRF),
#         "-preset", PRESET,
#         "-acodec", "aac",
#         "-b:a", "128k",
#         str(output_path)
#     ]

#     print(f"🎬 Сжимаю видео: {video_path.name}")
#     rc = run_cmd(cmd)

#     if rc == 0 and output_path.exists():
#         print(f"✅ Готово: {output_path.name}")

#         if DELETE_ORIGINALS:
#             video_path.unlink()
#             print(f"🗑 Удалён оригинал: {video_path.name}")
#     else:
#         print(f"❌ Ошибка сжатия видео: {video_path.name}")


# def compress_png(png_path: Path):
#     """
#     Сжатие PNG с потерями через палитру (palettegen + paletteuse).
#     Это уменьшает число цветов и обычно сильно уменьшает размер.
#     """
#     output_path = png_path.with_name(png_path.stem + "_compressed.png")
#     palette_path = png_path.with_name(png_path.stem + "_palette.png")

#     if output_path.exists():
#         print(f"⏭ Уже существует: {output_path.name}")
#         return

#     # 1) Генерируем палитру
#     cmd_palette = [
#         FFMPEG,
#         "-y",
#         "-i", str(png_path),
#         "-vf", f"palettegen=max_colors={PNG_MAX_COLORS}",
#         str(palette_path),
#     ]

#     # 2) Применяем палитру (сохраняет альфу)
#     cmd_apply = [
#         FFMPEG,
#         "-y",
#         "-i", str(png_path),
#         "-i", str(palette_path),
#         "-lavfi", "paletteuse=dither=bayer",
#         "-compression_level", "9",
#         str(output_path),
#     ]

#     print(f"🖼 Сжимаю PNG: {png_path.name} (colors={PNG_MAX_COLORS})")

#     rc1 = run_cmd(cmd_palette)
#     if rc1 != 0 or not palette_path.exists():
#         print(f"❌ Не удалось создать палитру: {png_path.name}")
#         if palette_path.exists():
#             palette_path.unlink()
#         return

#     rc2 = run_cmd(cmd_apply)

#     # Удаляем временную палитру
#     if palette_path.exists():
#         palette_path.unlink()

#     if rc2 == 0 and output_path.exists():
#         print(f"✅ Готово: {output_path.name}")

#         if DELETE_ORIGINALS:
#             png_path.unlink()
#             print(f"🗑 Удалён оригинал: {png_path.name}")
#     else:
#         print(f"❌ Ошибка сжатия PNG: {png_path.name}")


# def main():
#     root = Path(ROOT_FOLDER)

#     files = root.rglob("*") if RECURSIVE else root.glob("*")

#     for file in files:
#         if not file.is_file():
#             continue

#         # Не сжимаем уже сжатые файлы
#         if "_compressed" in file.stem:
#             continue

#         ext = file.suffix.lower()

#         if ext in VIDEO_EXTS:
#             compress_video(file)

#         elif COMPRESS_PNG and ext in IMAGE_EXTS:
#             compress_png(file)


# if __name__ == "__main__":
#     main()

# import subprocess
# from pathlib import Path

# # ===== НАСТРОЙКИ =====
# # ROOT_FOLDER = r"C:\Python\Обучение\test"
# ROOT_FOLDER = r"C:\ProgsAndLogs\Python\Screenshots\2026-03"  # где искать файлы
# RECURSIVE = True

# # Видео
# CRF = 28
# PRESET = "medium"
# VIDEO_EXTS = {".mp4", ".mov", ".avi", ".mkv", ".webm"}

# # PNG (потери через палитру)
# COMPRESS_PNG = True
# PNG_MAX_COLORS = 256
# IMAGE_PNG_EXTS = {".png"}

# # JPG (сжатие через качество)
# COMPRESS_JPG = True
# JPG_QUALITY = 5   # 2-5 лучше качество, 6-10 сильнее сжатие
# IMAGE_JPG_EXTS = {".jpg", ".jpeg"}

# # Удаление оригиналов
# DELETE_ORIGINALS = True

# # ffmpeg
# FFMPEG = r"C:\ffmpeg-2026-02-26-git-6695528af6-full_build\bin\ffmpeg.exe"
# # =====================


# def run_cmd(cmd):
#     result = subprocess.run(cmd)
#     return result.returncode


# def compress_video(video_path: Path):
#     output_path = video_path.with_name(video_path.stem + "_compressed.mp4")

#     if output_path.exists():
#         print(f"⏭ Уже существует: {output_path.name}")
#         return

#     cmd = [
#         FFMPEG, "-y",
#         "-i", str(video_path),
#         "-vcodec", "libx264",
#         "-crf", str(CRF),
#         "-preset", PRESET,
#         "-acodec", "aac",
#         "-b:a", "128k",
#         str(output_path)
#     ]

#     print(f"🎬 Сжимаю видео: {video_path.name}")
#     rc = run_cmd(cmd)

#     if rc == 0 and output_path.exists():
#         print(f"✅ Готово: {output_path.name}")
#         if DELETE_ORIGINALS:
#             video_path.unlink()
#             print(f"🗑 Удалён оригинал: {video_path.name}")
#     else:
#         print(f"❌ Ошибка сжатия видео: {video_path.name}")


# def compress_png(png_path: Path):
#     output_path = png_path.with_name(png_path.stem + "_compressed.png")
#     palette_path = png_path.with_name(png_path.stem + "_palette.png")

#     if output_path.exists():
#         print(f"⏭ Уже существует: {output_path.name}")
#         return

#     cmd_palette = [
#         FFMPEG, "-y",
#         "-i", str(png_path),
#         "-vf", f"palettegen=max_colors={PNG_MAX_COLORS}",
#         str(palette_path),
#     ]

#     cmd_apply = [
#         FFMPEG, "-y",
#         "-i", str(png_path),
#         "-i", str(palette_path),
#         "-lavfi", "paletteuse=dither=bayer",
#         "-compression_level", "9",
#         str(output_path),
#     ]

#     print(f"🖼 Сжимаю PNG: {png_path.name}")
#     rc1 = run_cmd(cmd_palette)

#     if rc1 != 0 or not palette_path.exists():
#         print(f"❌ Ошибка палитры: {png_path.name}")
#         if palette_path.exists():
#             palette_path.unlink()
#         return

#     rc2 = run_cmd(cmd_apply)

#     if palette_path.exists():
#         palette_path.unlink()

#     if rc2 == 0 and output_path.exists():
#         print(f"✅ Готово: {output_path.name}")
#         if DELETE_ORIGINALS:
#             png_path.unlink()
#             print(f"🗑 Удалён оригинал: {png_path.name}")
#     else:
#         print(f"❌ Ошибка сжатия PNG: {png_path.name}")


# def compress_jpg(jpg_path: Path):
#     output_path = jpg_path.with_name(jpg_path.stem + "_compressed.jpg")

#     if output_path.exists():
#         print(f"⏭ Уже существует: {output_path.name}")
#         return

#     cmd = [
#         FFMPEG, "-y",
#         "-i", str(jpg_path),
#         "-q:v", str(JPG_QUALITY),
#         str(output_path)
#     ]

#     print(f"📷 Сжимаю JPG: {jpg_path.name}")
#     rc = run_cmd(cmd)

#     if rc == 0 and output_path.exists():
#         print(f"✅ Готово: {output_path.name}")
#         if DELETE_ORIGINALS:
#             jpg_path.unlink()
#             print(f"🗑 Удалён оригинал: {jpg_path.name}")
#     else:
#         print(f"❌ Ошибка сжатия JPG: {jpg_path.name}")


# def main():
#     root = Path(ROOT_FOLDER)
#     files = root.rglob("*") if RECURSIVE else root.glob("*")

#     for file in files:
#         if not file.is_file():
#             continue

#         if "_compressed" in file.stem:
#             continue

#         ext = file.suffix.lower()

#         if ext in VIDEO_EXTS:
#             compress_video(file)
#         elif COMPRESS_PNG and ext in IMAGE_PNG_EXTS:
#             compress_png(file)
#         elif COMPRESS_JPG and ext in IMAGE_JPG_EXTS:
#             compress_jpg(file)


# if __name__ == "__main__":
#     main()

import subprocess
from pathlib import Path
from config import BASE_PATH

ROOT_FOLDER = BASE_PATH
RECURSIVE = True

CRF = 28
PRESET = "medium"
VIDEO_EXTS = {".mp4", ".mov", ".avi", ".mkv", ".webm"}

COMPRESS_PNG = True
PNG_MAX_COLORS = 256
IMAGE_PNG_EXTS = {".png"}

COMPRESS_JPG = True
JPG_QUALITY = 5
IMAGE_JPG_EXTS = {".jpg", ".jpeg"}

DELETE_ORIGINALS = True

FFMPEG = r"C:\ffmpeg-2026-02-26-git-6695528af6-full_build\bin\ffmpeg.exe"


def run_cmd(cmd):
    result = subprocess.run(cmd)
    return result.returncode


def compress_video(video_path: Path):
    output_path = video_path.with_name(video_path.stem + "_compressed.mp4")

    if output_path.exists():
        print(f"⏭ Уже существует: {output_path.name}")
        return

    cmd = [
        FFMPEG, "-y",
        "-i", str(video_path),
        "-vcodec", "libx264",
        "-crf", str(CRF),
        "-preset", PRESET,
        "-acodec", "aac",
        "-b:a", "128k",
        str(output_path)
    ]

    print(f"🎬 Сжимаю видео: {video_path.name}")
    rc = run_cmd(cmd)

    if rc == 0 and output_path.exists():
        print(f"✅ Готово: {output_path.name}")
        if DELETE_ORIGINALS:
            video_path.unlink()
            print(f"🗑 Удалён оригинал: {video_path.name}")
    else:
        print(f"❌ Ошибка сжатия видео: {video_path.name}")


def compress_png(png_path: Path):
    output_path = png_path.with_name(png_path.stem + "_compressed.png")
    palette_path = png_path.with_name(png_path.stem + "_palette.png")

    if output_path.exists():
        print(f"⏭ Уже существует: {output_path.name}")
        return

    cmd_palette = [
        FFMPEG, "-y",
        "-i", str(png_path),
        "-vf", f"palettegen=max_colors={PNG_MAX_COLORS}",
        str(palette_path),
    ]

    cmd_apply = [
        FFMPEG, "-y",
        "-i", str(png_path),
        "-i", str(palette_path),
        "-lavfi", "paletteuse=dither=bayer",
        "-compression_level", "9",
        str(output_path),
    ]

    print(f"🖼 Сжимаю PNG: {png_path.name}")
    rc1 = run_cmd(cmd_palette)

    if rc1 != 0 or not palette_path.exists():
        print(f"❌ Ошибка палитры: {png_path.name}")
        if palette_path.exists():
            palette_path.unlink()
        return

    rc2 = run_cmd(cmd_apply)

    if palette_path.exists():
        palette_path.unlink()

    if rc2 == 0 and output_path.exists():
        print(f"✅ Готово: {output_path.name}")
        if DELETE_ORIGINALS:
            png_path.unlink()
            print(f"🗑 Удалён оригинал: {png_path.name}")
    else:
        print(f"❌ Ошибка сжатия PNG: {png_path.name}")


def compress_jpg(jpg_path: Path):
    output_path = jpg_path.with_name(jpg_path.stem + "_compressed.jpg")

    if output_path.exists():
        print(f"⏭ Уже существует: {output_path.name}")
        return

    cmd = [
        FFMPEG, "-y",
        "-i", str(jpg_path),
        "-q:v", str(JPG_QUALITY),
        str(output_path)
    ]

    print(f"📷 Сжимаю JPG: {jpg_path.name}")
    rc = run_cmd(cmd)

    if rc == 0 and output_path.exists():
        print(f"✅ Готово: {output_path.name}")
        if DELETE_ORIGINALS:
            jpg_path.unlink()
            print(f"🗑 Удалён оригинал: {jpg_path.name}")
    else:
        print(f"❌ Ошибка сжатия JPG: {jpg_path.name}")


def run():
    root = Path(ROOT_FOLDER)

    if not root.exists():
        print(f"❌ Папка не найдена: {ROOT_FOLDER}")
        return

    files = list(root.rglob("*")) if RECURSIVE else list(root.glob("*"))

    for file in files:
        if not file.is_file():
            continue

        if "_compressed" in file.stem:
            continue

        ext = file.suffix.lower()

        if ext in VIDEO_EXTS:
            compress_video(file)
        elif COMPRESS_PNG and ext in IMAGE_PNG_EXTS:
            compress_png(file)
        elif COMPRESS_JPG and ext in IMAGE_JPG_EXTS:
            compress_jpg(file)


if __name__ == "__main__":
    run()

