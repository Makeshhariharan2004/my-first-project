import csv

def inspect_csvfiles(file_path):

    with open(file_path,"r", newline ="") as file:

        reader = csv.DictReader(file)

        columns = reader.fieldnames or []

        count =0

        for row in reader:
            count += 1

    return columns, count