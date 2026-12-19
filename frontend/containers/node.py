from tkinter import *
from frontend.globals import *
from frontend.functionals.drag_bar import DragBar
from frontend.fields.node_name import NodeName


class Node(Frame):
    def __init__(self, master, x=0, y=0):
        super().__init__(master=master, bg="darkgrey", width=100, height=100, borderwidth=5, relief="raised")

        self.x = x
        self.y = y

        self.identifier = 0

        self.original_width = 100
        self.original_height = 100

        self.initial_x = 0
        self.initial_y = 0

        self.drag_bar = DragBar(self)
        self.drag_bar.bind("<<Moving>>", lambda event: self.event_generate("<<Moving>>"))
        self.drag_bar.pack(padx=padding, pady=padding, expand=True, fill="both")

        self.node_name = NodeName(self)
        self.node_name.pack(padx=padding, pady=padding, expand=True, fill="both")
        self.node_name.bind("<<NameChanged>>", lambda event: self.event_generate("<<NameChanged>>"))

    def get_identifier(self):
        return self.identifier

    def set_identifier(self, value: int):
        self.identifier = value

    def get_name(self):
        return self.node_name.get_text()

    def set_name(self, new_name):
        self.node_name.set_text(new_name)

    def add_field(self, field):
        field.pack(padx=padding, pady=padding, expand=True, fill="both")

    def get_connecting_position(self):
        x = self.winfo_rootx() + (self.winfo_width() // 2)
        y = self.winfo_rooty() + (self.winfo_height() // 2)
        return x, y
