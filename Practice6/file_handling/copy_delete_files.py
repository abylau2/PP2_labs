from pathlib import Path
import shutil

source_file = Path("sample.txt")
backup_file = Path("sample_backup.txt")

if source_file.exists():
    with open(source_file, "a", encoding="utf-8") as file:
        file.write("add line\n")

    shutil.copy(source_file, backup_file)
    print("copy ok")

    if backup_file.exists():
        backup_file.unlink()
        print("deleted")
else:
    print("no source")
