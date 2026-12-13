import logging
import csv
from handlers.csv_handler import inspect_csvfiles
from handlers.file_handler import validate_folder, get_csv_files
import logger_config



def main():
    logging.info("Automation started.")
    try:
        folder = validate_folder("data/input")

        csv_files, total_files, total_csv, other_files = get_csv_files(folder)

        print("\n Total Number of Files")
        print(f"Total files: {total_files}")
        print(f"CSV files: {total_csv}")
        print(f"Other files: {other_files}")

        print("\n CSV INSPECTION")
        if not csv_files:
         logging.warning("No CSV files found.")
        else:
         for file_path in csv_files:
            try:
               columns, count = inspect_csvfiles(file_path)
               print(f"\nFile: {file_path.name}")
               print("Columns:")
        
               for column in columns:
                        print(f" - {column}")
        
               print(f"Total records: {count}")
               
           
            except (FileNotFoundError, PermissionError, UnicodeDecodeError, csv.Error):
             logging.exception(f"CSV processing failed: {file_path.name}")
          
    finally:
      logging.info("Automation completed.")
            


if __name__ == "__main__":
    main()




