from tkinter import *
from frontend.functionals.drag_bar import DragBar
from frontend.functionals.node_name import NodeName
from frontend.events import *
from frontend.event_bus import EventBus


class Node(Frame):
    def __init__(self, master, x=0, y=0):
        super().__init__(master=master, bg="darkgrey", width=100, height=100, borderwidth=2, relief="raised")

        self.x = x
        self.y = y

        self.identifier = 0

        self.original_width = 100
        self.original_height = 100

        self.initial_x = 0
        self.initial_y = 0

        self.drag_bar = DragBar(self)
        self.drag_bar.pack(padx=padding, pady=padding, expand=True, fill="both")

        self.node_name = NodeName(self)
        self.node_name.pack(padx=padding, pady=padding, expand=True, fill="both")

    def register_field(self, field):
        field.bind(EventBus.CHANGE_POSITION, self.rearrange_fields)
        field.bind(EventBus.POSITION_CHANGED, lambda event: self.event_generate(EventBus.POSITION_CHANGED))

    def rearrange_fields(self, event):
        self.event_generate(EventBus.CHANGE_POSITION)
        calling_field = event.widget
        direction = event.y

        old_order = self.pack_slaves()
        new_order = old_order.copy()

        old_calling_field_index = old_order.index(calling_field)
        new_calling_field_index = max(3, min(old_calling_field_index + direction, len(old_order) - 1))
        new_order.insert(new_calling_field_index, old_order[old_calling_field_index])
        new_order.insert(old_calling_field_index, old_order[new_calling_field_index])

        for item in old_order: item.pack_forget()
        for item in new_order: self.add_field(item)

    def get_identifier(self):
        return self.identifier

    def set_identifier(self, value: int):
        self.identifier = value

    def get_name(self):
        return self.node_name.get_data()

    def set_name(self, new_name):
        self.node_name.set_data(new_name)

    @staticmethod
    def add_field(field):
        field.pack(padx=padding, pady=padding, expand=True, fill="both")

    def get_connecting_position(self):
        x = self.winfo_rootx() + (self.winfo_width() // 2)
        y = self.winfo_rooty() + (self.winfo_height() // 2)
        return x, y
