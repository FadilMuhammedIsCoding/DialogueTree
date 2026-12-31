from tkinter import *
from frontend.fields.field import Field
from frontend.helpers.custom_entry import CustomEntry


class TextField(Field):
    def __init__(self, master, text_id="", text=""):
        super().__init__(master=master)

        self.id_label = Label(self, text="ID: ")
        self.id_label.pack(side=LEFT, expand=True, fill=BOTH)

        self.id = CustomEntry(self, justify="right", min_width=10, max_width=20, max_height=3)
        self.id.set_text(text_id)
        self.id.pack(side=LEFT, expand=True, fill=BOTH)

        self.data_label = Label(self, text="Text: ")
        self.data_label.pack(side=LEFT, expand=True, fill=BOTH)

        self.data = CustomEntry(self, justify="left", min_width=15, max_width=30, max_height=50)
        self.data.set_text(text)
        self.data.pack(side=LEFT, expand=True, fill=BOTH)

    def get_id(self):
        return self.id.get("1.0", "end-1c")

    def get_data(self):
        return self.data.get("1.0", "end-1c")

    def set_id_and_data(self, identifier, data):
        self.id.delete("1.0", END)
        self.data.delete("1.0", END)
        self.id.set_text(identifier)
        self.data.set_text(data)
