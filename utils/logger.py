import csv
import os
from datetime import datetime
from config import LOG_FILE_PATH

class Logger:
    def __init__(self):
        self.file_path = LOG_FILE_PATH
        # Ensure log directory exists
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        
        # Create header if file doesn't exist
        file_exists = os.path.exists(self.file_path)
        
        # Open file in append mode and keep it open
        self.file = open(self.file_path, mode='a', newline='')
        self.writer = csv.writer(self.file)

        if not file_exists:
            self.writer.writerow(["timestamp", "ear", "mar", "head_pitch", "status", "fatigue_score"])
            self.file.flush()

    def log(self, ear: float, mar: float, pitch: float, status: str, score: float):
        """
        Log current frame data to CSV.
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        self.writer.writerow([timestamp, f"{ear:.3f}", f"{mar:.3f}", f"{pitch:.2f}", status, f"{score:.2f}"])
        # Flush occasionally or every frame depending on safety vs performance
        # For this app, flushing every frame is safer and still faster than opening/closing
        self.file.flush()

    def close(self):
        """
        Properly close the file handle.
        """
        if self.file:
            self.file.close()
