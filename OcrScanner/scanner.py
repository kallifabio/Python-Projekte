import os
import time
import subprocess
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

SCAN_DIR = r"\\KalliStation\scans"  # gemappter Netzlaufwerksbuchstabe oder UNC-Pfad (\\NAS\Scans)
OUTPUT_DIR = r"\\KalliStation\scans\OCR_Verarbeitung"  # Zielordner auf NAS

class ScanHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.src_path.endswith(".pdf"):
            filename = os.path.basename(event.src_path)
            output_path = os.path.join(OUTPUT_DIR, filename)
            print(f"Verarbeite: {filename}")
            subprocess.run([
                    "ocrmypdf",
                    "--force-ocr",
                    "--deskew",
                    "--optimize", "3",
                    "--jpeg-quality", "50",
                    "--png-quality", "50",
                    "--output-type", "pdf",
                    event.src_path,
                    output_path
                ])

if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    event_handler = ScanHandler()
    observer = Observer()
    observer.schedule(event_handler, SCAN_DIR, recursive=False)
    observer.start()

    print("OCR-Service läuft – warte auf neue Scans...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
