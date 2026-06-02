import os
from config import BASE_PATH

def run():
# base_path = r"C:\Python\Обучение\test"
    base_path = BASE_PATH
    for i in range(1, 29):
        folder_path = os.path.join(base_path, str(i))
        os.makedirs(folder_path, exist_ok=True)

if __name__ == "__main__":
    run()        