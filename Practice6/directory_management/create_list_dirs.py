from pathlib import Path
import os

base_dir = Path("practice_dir")
nested_dir = base_dir / "a" / "b"

nested_dir.mkdir(parents=True, exist_ok=True)
print("dirs ok")

print("cwd:")
print(os.getcwd())

print("list:")
for item in os.listdir():
    print(item)
