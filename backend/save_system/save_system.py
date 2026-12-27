import json
from tkinter import filedialog, messagebox
import os


class SaveSystem:
    def __init__(self):
        self.current_file_path = ""

    def get_file_data(self):
        self.current_file_path = filedialog.askopenfilename(title="choose JSON file...")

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

    def set_file_data(self, dictionary):
        if os.path.isfile(self.current_file_path) is False:
            self.current_file_path = filedialog.askopenfilename(title="choose JSON file...")

        with open(self.current_file_path, 'w') as file:
            json.dump(dictionary, file, indent=4)

        file.close()
