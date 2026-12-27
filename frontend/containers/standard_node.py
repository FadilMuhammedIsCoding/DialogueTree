from frontend.events import *
from frontend.containers.node import Node
from frontend.functionals.field_adder import FieldAdder
from frontend.fields.connection_sender import ConnectionSender


class StandardNode(Node):
    def __init__(self, master, x=0, y=0):
        super().__init__(master=master, x=x, y=y)

        self.field_adder = FieldAdder(self)
        self.field_adder.pack(padx=padding, pady=padding, expand=True, fill="both")

    def has_connection_sender(self):
        for child in self.winfo_children():
            if isinstance(child, ConnectionSender):
                return True

        return False
