from frontend.screens.murder_map import MurderMap
from frontend.containers.standard_node import StandardNode
from frontend.containers.image_node import ImageNode
from tkinter import Menu
from frontend.events import *
from frontend.event_bus import EventBus


class NodeBoard(MurderMap):
    def __init__(self, master):
        super().__init__(master=master)
        self.context_menu = Menu(self, tearoff=False)
        self.bind("<ButtonPress-3>", self.show_context_menu)

        self.context_menu.add_command(label="New Standard Node", command=lambda: self.make_new_node(StandardNode))
        self.context_menu.add_command(label="New Image Node", command=lambda: self.make_new_node(ImageNode))

        EventBus().connect(self, EventBus.MOVING, lambda: self.draw_connecting_lines(None))
        EventBus().connect(self, EventBus.SEARCHING, self.draw_searching_line)
        EventBus().connect(self, EventBus.SEARCH_ENDED, lambda: self.draw_connecting_lines(None))
        EventBus().connect(self, EventBus.POSITION_CHANGED, lambda: self.draw_connecting_lines(None))
        EventBus().connect(self, EventBus.FIELD_DELETED, lambda: self.draw_connecting_lines(None))
        EventBus().connect(self, EventBus.NAME_CHANGED, self.on_node_name_changed)

    def show_context_menu(self, event):
        self.last_right_click_x = event.x
        self.last_right_click_y = event.y
        self.context_menu.tk_popup(x=event.x_root, y=event.y_root)

    def make_new_node(self, node_type):
        new_node = node_type(self, x=self.last_right_click_x, y=self.last_right_click_y,)
        self.number_of_nodes += 1
        new_node.set_name(str(self.number_of_nodes))
        new_node.set_identifier(self.number_of_nodes)
        self.register_node(new_node)

    def register_node(self, node):
        node.bind("<Destroy>", self.on_request_delete)

    def set_number_of_nodes(self, value: int):
        self.number_of_nodes = value

    def on_node_name_changed(self, calling_field):
        node_name = calling_field
        node_name_master = node_name.master

        for node in self.get_nodes():
            node_connection_senders = self.get_node_connection_senders(node)

            for connection_sender in node_connection_senders:
                if connection_sender.get_connected_node_identifier() == node_name_master.get_identifier():
                    connection_sender.set_connected_node_name(node_name.get_data())

    def on_request_delete(self, event):
        self.after(10, lambda: self.draw_connecting_lines(None))

        for node in self.get_nodes():
            connection_senders = self.get_node_connection_senders(node)

            for connection_sender in connection_senders:
                if connection_sender.get_connected_node_identifier() == event.widget.get_identifier():
                    connection_sender.reset()
