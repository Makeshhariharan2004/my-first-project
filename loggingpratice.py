
from pathlib import Path
import csv
import logging


logging.basicConfig(
    filename="automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def validate_folder(folder_path):

    folder = Path(folder_path)

    if not folder.exists():
        raise FileNotFoundError("Input folder not found.")

    if not folder.is_dir():
        raise NotADirectoryError("Input path is not a folder.")

    logging.info("Input folder validated successfully.")

    return folder


def get_csv_files(folder):

    all_files = [
        file for file in folder.iterdir()
        if file.is_file()
    ]

    csv_files = [
        file for file in all_files
        if file.suffix.lower() == ".csv"
    ]

    total_files = len(all_files)
    total_csv = len(csv_files)
    other_files = total_files - total_csv

    return csv_files, total_files, total_csv, other_files


def inspect_csvfiles(file_path):

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

        reader = csv.DictReader(file)

        columns = reader.fieldnames or []

        count = 0

        for row in reader:
            count += 1

    return columns, count


def main():

    logging.info("Automation started.")

    try:
        folder = validate_folder("data/input")

        csv_files, total_files, total_csv, other_files = get_csv_files(folder)

        logging.info(f"Total files: {total_files}")
        logging.info(f"CSV files: {total_csv}")
        logging.info(f"Other files: {other_files}")

        if not csv_files:
            logging.warning("No CSV files found.")

        else:
            for file_path in csv_files:

                logging.info(f"CSV file processing started: {file_path.name}")

                # Individual file exception handling
                try:
                    columns, count = inspect_csvfiles(file_path)

                    logging.info(f"Columns in {file_path.name}: {columns}")
                    logging.info(f"Total records in {file_path.name}: {count}")
                    logging.info(f"Successfully processed: {file_path.name}")

                except (FileNotFoundError, PermissionError, UnicodeDecodeError, csv.Error):
                   logging.exception(
            f"CSV file processing failed: {file_path.name}"
        )

    except (FileNotFoundError, NotADirectoryError):
        logging.exception("Input folder validation failed.")

    except Exception:
        logging.exception("Automation encountered an unexpected error.")

    finally:
        logging.info("Automation completed.")


if __name__ == "__main__":
    main()
