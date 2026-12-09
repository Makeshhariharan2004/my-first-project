from pathlib import Path
import csv

def validate_folder(folder_path):

    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError("Input folder not found.")

    if not folder.is_dir():
        raise NotADirectoryError("Input path is not a folder.")
    
    return folder

def get_csv_files(folder):

    all_files = [file for file in folder.iterdir() if file.is_file()]
    csv_files = [file for file in all_files if file.suffix.lower() ==".csv"]

    totalfiles = len(all_files)
    csvfiles= len(csv_files)
    otherfiles = totalfiles-csvfiles

    return csv_files,totalfiles,csvfiles,otherfiles

def inspect_csvfiles(file_path):

    with open(file_path,"r", newline ="") as file:

        reader = csv.DictReader(file)

        column = reader.fieldnames or []

        count =0

        for row in reader:
            count += 1

    return column, count

def main():

    try:
        folder = validate_folder("data/input")

        csv_files, total_files, total_csv, other_files = get_csv_files(folder)

        print("\n Total Number of Files")
        print(f"Total files: {total_files}")
        print(f"CSV files: {total_csv}")
        print(f"Other files: {other_files}")

        print("\n CSV INSPECTION")

        for file_path in csv_files:

            columns, count = inspect_csvfiles(file_path)

            print(f"\nFile: {file_path.name}")
            print("Columns:")

            for column in columns:
                print(f" - {column}")

            print(f"Total records: {count}")

    except FileNotFoundError as e:
        print(f"Error: {e}")

    except NotADirectoryError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()




