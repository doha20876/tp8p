import csv
from datetime import datetime

class BatchProcessor:
    def __init__(self, csv_path, log_path="journal.log"):
        self.csv_path = csv_path
        self.log_path = log_path

    def __enter__(self):
        self.csv_file = open(self.csv_path, "r", newline="")
        self.log_file = open(self.log_path, "a")
        self.reader = csv.reader(self.csv_file)
        self.log_file.write(f"[{datetime.now()}] Début du traitement\n")
        return self.reader

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.log_file.write(f"[{datetime.now()}] Fin du traitement\n")
        self.csv_file.close()
        self.log_file.close()
        if exc_type:
            f = open(self.log_path, "a")
            f.write(f"[{datetime.now()}] Erreur : {exc_type.__name__} — {exc_val}\n")
            f.close()


with BatchProcessor("operations.csv") as lignes:
    for op in lignes:
        print("Traitement :", op)
        if op == ["ERREUR"]:
            raise ValueError("Erreur simulée dans le traitement")
