
from pathlib import Path
import csv

folder = Path("data/input")

try:
    if not folder.exists():
        raise FileNotFoundError("Input folder not found.")

    if not folder.is_dir():
        raise NotADirectoryError("Input path is not a folder.")

    all_files = [file for file in folder.iterdir() if file.is_file()]

    csv_files = [file for file in all_files if file.suffix.lower() == ".csv"]

    total_files = len(all_files)
    total_csv = len(csv_files)
    other_files = total_files - total_csv

    print(f"Total files: {total_files}")
    print(f"CSV files: {total_csv}")
    print(f"Other files: {other_files}")

    for file_path in csv_files:

        count = 0

        print(f"\nReading: {file_path.name}")

        with open(file_path, "r", newline="") as file:
            reader = csv.DictReader(file)

            print("Columns:")
            for column in reader.fieldnames or []:
                print(column)

            for row in reader:
                print(row)
                count += 1

        print(f"Total records: {count}")

except FileNotFoundError as e:
    print(e)

except NotADirectoryError as e:
    print(e)
