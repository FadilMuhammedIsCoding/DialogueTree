from tkinter import *
from frontend.globals import *
from frontend.containers.node import Node
from frontend.functionals.field_adder import FieldAdder
from frontend.fields.connection_sender import ConnectionSender


class StandardNode(Node):
    def __init__(self, master, x=0, y=0):
        super().__init__(master=master, x=x, y=y)

        self.field_adder = FieldAdder(self)
        self.field_adder.pack(padx=padding, pady=padding, expand=True, fill="both")

        self.context_menu = Menu(self, tearoff=False)
        self.bind("<ButtonPress-3>", self.show_context_menu)

        self.context_menu.add_command(label="Delete Node", command=lambda: self.destroy())
        self.context_menu.add_command(label="get identifier", command=lambda: print(self.identifier))

    def show_context_menu(self, event):
        self.context_menu.tk_popup(x=event.x_root, y=event.y_root)

    def has_connection_sender(self):
        for child in self.winfo_children():
            if isinstance(child, ConnectionSender):
                return True

        return False
