import csv

def read_csv(file_path):
      with open(file_path, "r",newline="", encoding="utf-8") as file: 
            reader = csv.DictReader(file)
            rows = list(reader)
            return rows