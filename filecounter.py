# import os

# # folder_path = r"C:\Python\Обучение\test"
# folder_path = r"C:\ProgsAndLogs\Python\Screenshots\2026-03"


# # Получаем только файлы (без папок)
# files = [
#     f for f in os.listdir(folder_path)
#     if os.path.isfile(os.path.join(folder_path, f))
# ]

# # Сортируем по дате создания (от старых к новым)
# files.sort(key=lambda x: os.path.getctime(os.path.join(folder_path, x)))
# # Наоборот (от новых к старым)
# # files.sort(key=lambda x: os.path.getctime(os.path.join(folder_path, x)), reverse=True) 

# number = 1
# count = 0

# for filename in files:
#     old_path = os.path.join(folder_path, filename)

#     new_name = f"{number}_{filename}"
#     new_path = os.path.join(folder_path, new_name)

#     os.rename(old_path, new_path)

#     count += 1

#     if count == 3:
#         count = 0
#         number += 1

#     if number > 50:
#         break

import os
from config import BASE_PATH

# folder_path = r"C:\Python\Обучение\test"
FOLDER_PATH = BASE_PATH



def run():
    
    
        if not os.path.exists(FOLDER_PATH):
            print(f"❌ Папка не найдена: {FOLDER_PATH}")
            return

        files = [
            f for f in os.listdir(FOLDER_PATH)
            if os.path.isfile(os.path.join(FOLDER_PATH, f))
        ]

        # сортировка по дате создания
        files.sort(key=lambda x: os.path.getctime(os.path.join(FOLDER_PATH, x)))

        number = 1
        count = 0

        for filename in files:
            old_path = os.path.join(FOLDER_PATH, filename)

            new_name = f"{number}_{filename}"
            new_path = os.path.join(FOLDER_PATH, new_name)

            os.rename(old_path, new_path)
            print(f"✅ {filename} -> {new_name}")

            count += 1

            if count == 3:
                count = 0
                number += 1

            if number > 100:
                break

        print("✔ filecounter завершён")


if __name__ == "__main__":
    run()

# import os
# from config import BASE_PATH

# FOLDER_PATH = BASE_PATH
# REQUIRED_EXTENSIONS = {"png", "jpg", "mp4"}


# def get_creation_time(path):
#     return os.path.getctime(path)


# def run():
#     if not os.path.exists(FOLDER_PATH):
#         print(f"❌ Папка не найдена: {FOLDER_PATH}")
#         return

#     files = [
#         f for f in os.listdir(FOLDER_PATH)
#         if os.path.isfile(os.path.join(FOLDER_PATH, f))
#     ]

#     if not files:
#         print("❌ В папке нет файлов")
#         return

#     # сортировка по дате
#     files.sort(key=lambda x: get_creation_time(os.path.join(FOLDER_PATH, x)))

#     print("📌 Первый файл (начало отсчёта):", files[0])
#     print()

#     # ---------- ПЕРЕИМЕНОВАНИЕ ----------
#     renamed_files = []
#     group_number = 1
#     count = 0

#     for filename in files:
#         old_path = os.path.join(FOLDER_PATH, filename)

#         new_name = f"{group_number}_{filename}"
#         new_path = os.path.join(FOLDER_PATH, new_name)

#         os.rename(old_path, new_path)
#         renamed_files.append(new_name)

#         print(f"🔄 {filename} -> {new_name}")

#         count += 1
#         if count == 3:
#             count = 0
#             group_number += 1

#     print("\n✔ Переименование завершено\n")

#     # ---------- ПРОВЕРКА ----------
#     group_number = 1
#     missing_found = False

#     for i in range(0, len(renamed_files), 3):
#         group = renamed_files[i:i + 3]

#         group_extensions = set()
#         for filename in group:
#             ext = os.path.splitext(filename)[1].lower().lstrip(".")
#             if ext in REQUIRED_EXTENSIONS:
#                 group_extensions.add(ext)

#         missing_extensions = REQUIRED_EXTENSIONS - group_extensions

#         print(f"Группа {group_number}:")
#         for file in group:
#             print(f"   - {file}")

#         if missing_extensions:
#             missing_found = True
#             print(f"⚠️ Не хватает: {', '.join(sorted(missing_extensions))}")
#         else:
#             print("✅ Всё ок (png, jpg, mp4 есть)")

#         print()
#         group_number += 1

#     if not missing_found:
#         print("✔ Во всех группах всё присутствует")
#     else:
#         print("✔ Найдены группы с недостающими файлами")


# if __name__ == "__main__":
#     run()
