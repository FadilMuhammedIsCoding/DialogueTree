from frontend.screens.murder_map import MurderMap
from frontend.containers.standard_node import StandardNode
from tkinter import Menu


class NodeBoard(MurderMap):
    def __init__(self, master):
        super().__init__(master=master)
        self.context_menu = Menu(self, tearoff=False)
        self.bind("<ButtonPress-3>", self.show_context_menu)

        self.context_menu.add_command(label="Make New Node", command=self.make_new_node)

    def show_context_menu(self, event):
        self.last_right_click_x = event.x
        self.last_right_click_y = event.y
        self.context_menu.tk_popup(x=event.x_root, y=event.y_root)

    def make_new_node(self):
        new_node = StandardNode(self, x=self.last_right_click_x, y=self.last_right_click_y,)
        self.number_of_nodes += 1
        new_node.set_name(str(self.number_of_nodes))
        new_node.set_identifier(self.number_of_nodes)
        self.register_node(new_node)

    def register_node(self, node):
        node.bind("<<Moving>>", self.draw_connecting_lines)
        node.bind("<<ConnectionSenderAdded>>", self.on_node_connection_sender_added)
        node.bind("<<NameChanged>>", self.on_node_name_changed)
        node.bind("<Destroy>", self.on_request_delete)

    def set_number_of_nodes(self, value: int):
        self.number_of_nodes = value

    def on_node_connection_sender_added(self, event):
        node = event.widget
        connection_senders = self.get_node_connection_senders(node)

        for connection_sender in connection_senders:
            connection_sender.bind("<<Searching>>", self.draw_searching_line)
            connection_sender.bind("<<SearchEnded>>", self.draw_connecting_lines)

    def on_node_name_changed(self, event):
        changed_node = event.widget

        for node in self.get_nodes():
            node_connection_senders = self.get_node_connection_senders(node)

            for connection_sender in node_connection_senders:
                if connection_sender.get_connected_node_identifier() == changed_node.get_identifier():
                    connection_sender.set_connected_node_name(changed_node.get_name())

    def on_request_delete(self, event):
        self.number_of_nodes -= 1
        self.after(10, lambda: self.draw_connecting_lines(None))

        for node in self.get_nodes():
            connection_senders = self.get_node_connection_senders(node)

            for connection_sender in connection_senders:
                if connection_sender.get_connected_node_identifier() == event.widget.get_identifier():
                    connection_sender.reset()
