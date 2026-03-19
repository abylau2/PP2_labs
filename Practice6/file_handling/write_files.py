from pathlib import Path

file_path = Path("sample.txt")

with open(file_path, "w", encoding="utf-8") as file:
    file.write("hello\n")
    file.write("practice 6\n")
    file.write("file test\n")

print("file ok")
