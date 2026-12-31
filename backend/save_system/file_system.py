import json
from tkinter import filedialog, messagebox
from backend.save_system.save_system import SaveSystem
import os


class FileSystem(SaveSystem):
    __instantiated = False

    def __init__(self):
        super().__init__()

        if FileSystem.__instantiated: return
        FileSystem.__instantiated = True

        self.current_file_path = ""

    def get_file_data(self):
        self.current_file_path = filedialog.askopenfilename(title="choose JSON file...")

        if self.current_file_path == "": return None

        try:
            file = open(self.current_file_path, 'r')
        except FileNotFoundError:
            messagebox.showerror(title="File not found!", message="File is nonexistent.")
            return None

        try:
            data = json.load(file)
        except json.decoder.JSONDecodeError:
            messagebox.showerror(title="File corrupt!", message="File is corrupt or in an incorrect format.")
            return None

        file.close()
        return data

    def set_file_data(self, data: dict):
        if os.path.isfile(self.current_file_path) is False:
            self.current_file_path = filedialog.askopenfilename(title="choose JSON file...")

        if self.current_file_path == "": return

        with open(self.current_file_path, 'w') as file:
            json.dump(data, file, indent=4)

        file.close()
