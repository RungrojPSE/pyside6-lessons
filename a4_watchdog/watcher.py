# pip install watchdog

import sys, subprocess
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time, os

class ReloadHandler(FileSystemEventHandler):
    def __init__(self, command):
        self.command = command
        self.process = None
        self.start_process()

    def start_process(self):
        if self.process:
            self.process.terminate()
        self.process = subprocess.Popen([sys.executable] + self.command)

    def on_modified(self, event):
        if event.src_path.endswith(".py"):
            print("🔄 File changed, restarting...")
            self.start_process()

if __name__ == "__main__":
    # handler = ReloadHandler(["main.py"])  # replace with your PySide6 entry script
    handler = ReloadHandler(["-m", "views.sub_view"])
    
    observer = Observer()
    observer.schedule(handler, ".", recursive=True)
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
