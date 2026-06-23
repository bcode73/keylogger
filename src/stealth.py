import os
import sys
import ctypes

class Stealth:
    def __init__(self):
        self.console_title = "System Update Service"

    def hide_console(self):
        """Hides the console window on Windows."""
        if sys.platform == "win32":
            ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)

    def set_fake_title(self):
        """Changes the window title to look legitimate."""
        if sys.platform == "win32":
            ctypes.windll.kernel32.SetConsoleTitleW(self.console_title)

    def enable(self):
        self.hide_console()
        self.set_fake_title()