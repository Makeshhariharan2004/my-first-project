from pathlib import Path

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