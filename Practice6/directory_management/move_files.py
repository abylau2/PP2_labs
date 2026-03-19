from pathlib import Path
import shutil

source_dir = Path("src")
target_dir = Path("dst")

source_dir.mkdir(exist_ok=True)
target_dir.mkdir(exist_ok=True)

file_path = source_dir / "test.txt"

with open(file_path, "w", encoding="utf-8") as file:
    file.write("move test\n")

shutil.copy(file_path, target_dir / "copy.txt")
print("copy ok")

shutil.move(str(file_path), str(target_dir / "move.txt"))
print("move ok")

print("files:")
for f in target_dir.glob("*.txt"):
    print(f.name)
