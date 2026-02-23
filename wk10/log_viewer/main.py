import sys
from PySide6.QtWidgets import QApplication
from csv_log_source import CsvLogSource
from log_viewer.ui.main_window import MainWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    source = CsvLogSource("challenge/voters.csv")
    
    window = MainWindow(source)
    window.show()
    sys.exit(app.exec())