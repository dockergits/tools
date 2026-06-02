# # import os

# # folder_path = r"C:\Python\6"  # укажи путь к своей папке

# # screenshot_counter = 2
# # video_counter = 1

# # for filename in os.listdir(folder_path):
# #     old_path = os.path.join(folder_path, filename)

# #     if os.path.isfile(old_path):
# #         extension = os.path.splitext(filename)[1].lower()

# #         # Для изображений
# #         if extension in [".png", ".jpg", ".jpeg"]:
# #             new_name = f"Screenshot_{screenshot_counter}{extension}"
# #             screenshot_counter -= 1

# #         # Для видео
# #         elif extension == ".mp4":
# #             new_name = f"video_{video_counter}{extension}"
# #             video_counter += 1

# #         else:
# #             continue  # пропускаем другие файлы

# #         new_path = os.path.join(folder_path, new_name)
# #         os.rename(old_path, new_path)

# # print("Готово!")

# # import os

# # base_path = r"C:\Python\Screenshots and Videos\2026-02"  # папка, где лежат папки 5–50

# # for folder_number in range(1, 31):
# #     folder_path = os.path.join(base_path, str(folder_number))

# #     if not os.path.exists(folder_path):
# #         continue

# #     screenshot_counter = 1
# #     video_counter = 1

# #     for filename in os.listdir(folder_path):
# #         old_path = os.path.join(folder_path, filename)

# #         if os.path.isfile(old_path):
# #             extension = os.path.splitext(filename)[1].lower()

# #             if extension in [".png"]:
# #                 new_name = f"Screenshot_{screenshot_counter}{extension}"
# #                 screenshot_counter += 1
            
# #             if extension in [".jpg"]:
# #                 new_name = f"Screenshot_{screenshot_counter}{extension}"
# #                 screenshot_counter += 2

# #             elif extension == ".mp4":
# #                 new_name = f"video_{video_counter}{extension}"
# #                 video_counter += 1

# #             else:
# #                 continue

# #             new_path = os.path.join(folder_path, new_name)
# #             os.rename(old_path, new_path)

# #     print(f"Папка {folder_number} обработана")

# # print("Готово!")

# import os

# # base_path = r"C:\Python\Обучение\test"
# base_path = r"C:\ProgsAndLogs\Python\Screenshots\2026-03"

# for folder_number in range(1, 101):
#     folder_path = os.path.join(base_path, str(folder_number))

#     if not os.path.exists(folder_path):
#         continue

#     screenshot_counter = 3
#     video_counter = 1

#     for filename in sorted(os.listdir(folder_path)):
#         old_path = os.path.join(folder_path, filename)

#         if os.path.isfile(old_path):
#             extension = os.path.splitext(filename)[1].lower()
            


#             if extension == ".png":
#                 new_name = f"Screenshot_1.png"
                


#             elif extension == ".jpg":
#                 new_name = f"Screenshot_2.jpg"
                
            

#             elif extension == ".mp4":
#                 new_name = f"video_1.mp4"
                

#             else:
#                 continue

#             new_path = os.path.join(folder_path, new_name)
#             os.rename(old_path, new_path)

#     print(f"Папка {folder_number} обработана")

# print("Готово!")

import os
from config import BASE_PATH

# base_path = r"C:\Python\Обучение\test"
FOLDER_PATH = BASE_PATH


def run():
    if not os.path.exists(FOLDER_PATH):
        print(f"❌ Папка не найдена: {FOLDER_PATH}")
        return

    for folder_number in range(1, 101):
        folder_path = os.path.join(FOLDER_PATH, str(folder_number))

        if not os.path.exists(folder_path):
            continue

        screenshot_counter = 1
        video_counter = 1

        for filename in sorted(os.listdir(folder_path)):
            old_path = os.path.join(folder_path, filename)

            if not os.path.isfile(old_path):
                continue

            extension = os.path.splitext(filename)[1].lower()

            if extension in [".png"]:
                new_name = f"Screenshot_1.png"

            elif extension in [".jpg"]:
                new_name = f"Screenshot_2.jpg"    

            elif extension == ".mp4":
                new_name = f"video_1.mp4"
                

            else:
                continue

            new_path = os.path.join(folder_path, new_name)

            if old_path == new_path:
                continue

            # если файл с таким именем уже существует — пропускаем
            if os.path.exists(new_path):
                print(f"⚠️ Уже существует, пропуск: {new_path}")
                continue

            os.rename(old_path, new_path)
            print(f"✅ {filename} -> {new_name}")

        print(f"📁 Папка {folder_number} обработана")

    print("Готово!")


if __name__ == "__main__":
    run()

