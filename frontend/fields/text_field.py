from tkinter import *
from frontend.fields.field import Field


class TextField(Frame, Field):
    def __init__(self, master, text_id="", text=""):
        super().__init__(master=master, bg="blue")

        self.id_label = Label(self, text="ID: ")
        self.id_label.pack(side=LEFT, expand=True, fill=BOTH)

        self.id = Text(self, width=5, height=1)
        self.id.insert(END, text_id)
        self.id.pack(side=LEFT, expand=True, fill=BOTH)

        self.data_label = Label(self, text="Text: ")
        self.data_label.pack(side=LEFT, expand=True, fill=BOTH)

        self.data = Text(self, width=10, height=1)
        self.data.insert(END, text)
        self.data.pack(side=LEFT, expand=True, fill=BOTH)

    def get_id(self):
        return self.id.get("1.0", END)

    def get_data(self):
        return self.data.get("1.0", END)

    def update_widgets(self):
        self.id_label.pack(side=LEFT, expand=True, fill=BOTH)
        self.id.pack(side=LEFT, expand=True, fill=BOTH)
        self.data_label.pack(side=LEFT, expand=True, fill=BOTH)
        self.data.pack(side=LEFT, expand=True, fill=BOTH)
