from frontend.screens.murder_map import MurderMap
from frontend.containers.standard_node import StandardNode
from tkinter import Menu
from frontend.event_bus import EventBus
from frontend.windows.config_window import ConfigWindow
from backend.save_system.config_system import ConfigSystem
from backend.data.parser import Parser


class NodeBoard(MurderMap):
    def __init__(self, master):
        super().__init__(master=master)
        self.context_menu = Menu(self, tearoff=False)
        self.bind("<ButtonPress-3>", self.show_context_menu)

        self.context_menu.add_command(label="New Standard Node", command=lambda: self.make_new_node(StandardNode))
        self.context_menu.add_separator()
        self.update_custom_node_list()

        self.bind("<ButtonPress-1>", lambda event: EventBus().emit(EventBus.UNFOCUS))

        EventBus().connect(self, EventBus.MOVING, self.draw_connecting_lines)
        EventBus().connect(self, EventBus.SEARCHING, self.draw_searching_line)
        EventBus().connect(self, EventBus.SEARCH_ENDED, self.draw_connecting_lines)
        EventBus().connect(self, EventBus.POSITION_CHANGED, self.draw_connecting_lines)
        EventBus().connect(self, EventBus.FIELD_DELETED, self.draw_connecting_lines)
        EventBus().connect(self, EventBus.NAME_CHANGED, self.on_node_name_changed)
        EventBus().connect(self, EventBus.NODE_SAVE_NEEDED, self.on_node_saved)

    def show_context_menu(self, event):
        self.last_right_click_x = event.x
        self.last_right_click_y = event.y
        self.context_menu.tk_popup(x=event.x_root, y=event.y_root)

    def on_node_saved(self, calling_node):
        win = ConfigWindow(self, calling_node=calling_node, x=self.last_mouse_position_x, y=self.last_mouse_position_y)
        self.update_custom_node_list()
        win.bind("<Destroy>", lambda event: self.update_custom_node_list())

    def make_new_node(self, node_type):
        new_node = node_type(self, x=self.last_right_click_x, y=self.last_right_click_y,)
        self.number_of_nodes += 1
        new_node.set_name(str(self.number_of_nodes))
        new_node.set_identifier(self.number_of_nodes)
        self.register_node(new_node)

    def make_custom_node(self, node_type):
        node_dict = ConfigSystem().get_loaded_file_data_copy()
        node_dict[node_type]["position"] = [self.last_right_click_x, self.last_right_click_y]
        new_node = Parser.convert_dictionary_to_node(self.number_of_nodes, {}, node_dict[node_type], self)
        self.number_of_nodes += 1
        new_node.set_identifier(self.number_of_nodes)
        self.register_node(new_node)

    def register_node(self, node):
        node.bind("<Destroy>", self.on_request_delete)

    def update_custom_node_list(self):
        structure_names = ConfigSystem().get_structure_names()
        self.context_menu.delete(2, "end")
        for name in structure_names:
            self.context_menu.add_command(label="New " + name, command=lambda: self.make_custom_node(name))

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
        self.after(10, self.draw_connecting_lines)

        for node in self.get_nodes():
            connection_senders = self.get_node_connection_senders(node)

            for connection_sender in connection_senders:
                if connection_sender.get_connected_node_identifier() == event.widget.get_identifier():
                    connection_sender.reset()
