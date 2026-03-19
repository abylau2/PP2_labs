from pathlib import Path

file_path = Path("sample.txt")

if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        print("all:")
        print(file.read())

    with open(file_path, "r", encoding="utf-8") as file:
        print("one line:")
        print(file.readline())

    with open(file_path, "r", encoding="utf-8") as file:
        print("lines:")
        print(file.readlines())
else:
    print("no file")
