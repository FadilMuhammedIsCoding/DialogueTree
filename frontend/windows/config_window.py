from tkinter import Toplevel, Entry, Label, Frame, Button
from backend.save_system.config_system import ConfigSystem
from backend.data.parser import Parser


class ConfigWindow(Toplevel):
    def __init__(self, master, calling_node, x=0, y=0):
        super().__init__(master=master)
        self.calling_node = calling_node

        self.geometry(f"+{x}+{y}")
        self.grab_set()

        self.title = Label(self, text="Enter a valid name for the node structure", justify="center")
        self.title.pack(expand=True, fill="both", padx=15, pady=15)

        self.entry = Entry(self, justify="center")
        self.entry.pack(expand=True, fill="both", padx=15, pady=15)

        self.button_container = Frame(self)
        self.button_container.pack(expand=True, fill="both", padx=5, pady=5)

        self.accept_button = Button(self.button_container, text="Accept")
        self.accept_button.pack(padx=5, pady=5, side="left", expand=True, fill="both")

        self.cancel_button = Button(self.button_container, text="Cancel")
        self.cancel_button.pack(padx=5, pady=5, side="left", expand=True, fill="both")

        self.accept_button.config(command=self.on_accepted)
        self.cancel_button.config(command=self.on_cancelled)

    def on_accepted(self):
        structure_name = self.entry.get()
        dictionary = Parser.convert_node_to_dictionary(self.calling_node)
        ConfigSystem().set_file_data([structure_name, dictionary])

        self.destroy()

    def on_cancelled(self):
        self.destroy()
