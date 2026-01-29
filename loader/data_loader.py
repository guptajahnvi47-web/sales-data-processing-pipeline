import csv
import os

class DataLoader:
    def __init__(self, folder_path):
        self.folder_path = folder_path

    def load_all_files(self):
        for file_name in os.listdir(self.folder_path):
            if file_name.endswith(".csv"):
                file_path = os.path.join(self.folder_path, file_name)
                with open(file_path, encoding="utf-8") as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        row["source_file"] = file_name
                        yield row
