# import os
# import shutil
# import re

# source_folder = r"C:\путь\к\твоей\папке"  # ← укажи нужную папку

# for filename in os.listdir(source_folder):
#     file_path = os.path.join(source_folder, filename)

#     # работаем только с файлами
#     if os.path.isfile(file_path):
        
#         # ищем число в начале имени
#         match = re.match(r'^(\d+)', filename)
        
#         if match:
#             number = match.group(1)  # число в начале
            
#             target_folder = os.path.join(source_folder, number)
            
#             # переносим только если папка существует
#             if os.path.isdir(target_folder):
#                 shutil.move(file_path, os.path.join(target_folder, filename))
#                 print(f"Перемещён: {filename} → {number}")
#             else:
#                 print(f"Папки {number} нет для файла {filename}")

import os
import shutil
import re
from config import BASE_PATH

# 🔹 Укажи путь к папке с файлами
# source_folder = r"C:\Python\Обучение\test"  
source_folder = BASE_PATH
# Для macOS/Linux пример:
# source_folder = "/Users/username/Desktop/Files"
def run():
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)

        # работаем только с файлами
        if os.path.isfile(file_path):

            # берём число в начале имени
            match = re.match(r'^(\d+)', filename)

            if match:
                number = match.group(1)

                target_folder = os.path.join(source_folder, number)

                # если папка существует — переносим
                if os.path.isdir(target_folder):
                    shutil.move(file_path, os.path.join(target_folder, filename))
                    print(f"Перемещён: {filename} → папка {number}")
                else:
                    print(f"Папки {number} не существует")


if __name__ == "__main__":
    run()        