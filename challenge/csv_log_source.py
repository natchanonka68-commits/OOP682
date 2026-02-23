import csv
from log_viewer.interfaces.data_source import ILogSource

class CsvLogSource(ILogSource):
    def __init__(self, file_path: str):
        self.file_path = file_path

    def get_logs(self) -> list[str]:
        logs = []
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as file:
                reader = csv.reader(file)
                for row in reader:
                    logs.append(", ".join(row))
        except FileNotFoundError:
            return ["Error: CSV file not found."]
        return logs