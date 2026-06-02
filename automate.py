import sjim
import createfolder
import autonames
import filecounter
import filetransport
import razmer
from config import BASE_PATH


# def main():
#     for name, step in [
#         ("Шаг 1", filecounter.run),
#         ("Шаг 2", sjim.run),#         ("Шаг 3", createfolder.run),
#         ("Шаг 4", filetransport.run),
#         ("Шаг 5", autonames.run),
        
#     ]:
#         print(f"== {name} ==")
#         step()   

def main():
    steps = [
        ("Шаг 1", filecounter.run),
        ("Шаг 2", sjim.run),
        ("Шаг 3", createfolder.run),
        ("Шаг 4", filetransport.run),
        ("Шаг 5", autonames.run),
        ("Шаг 6", razmer.run),
    ]

    for name, step in steps:
        print(f"== {name} старт ==")
        try:
            step()
            print(f"== {name} завершён ==")
        except Exception as e:
            print(f"== Ошибка в {name}: {e} ==")
            break


if __name__ == "__main__":
    main()
