from frontend.screens.murder_map import MurderMap
from frontend.containers.standard_node import StandardNode
from frontend.containers.node import Node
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

        for child in self.winfo_children():
            if not isinstance(child, Node): continue

        new_node.set_name(str(self.number_of_nodes))
        self.add_node(new_node)

    def add_node(self, node):
        node.bind("<<Moving>>", self.draw_connecting_lines)
        node.bind("<<ConnectionSenderAdded>>", self.on_node_connection_sender_added)
        node.bind("<Destroy>", self.on_request_delete, add="+")

    def get_nodes(self):
        nodes_array = []

        for child in self.winfo_children():
            if not isinstance(child, Node): continue

            nodes_array.append(child)

        return nodes_array

    def load_nodes_from_dictionary(self, dictionary):
        print(dictionary)

    def on_node_connection_sender_added(self, event):
        node = event.widget
        connection_senders = self.get_node_connection_senders(node)
        for connection_sender in connection_senders:
            connection_sender.bind("<<Searching>>", self.draw_searching_line)
            connection_sender.bind("<<SearchEnded>>", self.draw_connecting_lines)

    def on_request_delete(self, event):
        self.number_of_nodes -= 1
        self.after(10, lambda: self.draw_connecting_lines(None))

        for child in self.winfo_children():
            connection_senders = self.get_node_connection_senders(child)

            for connection_sender in connection_senders:
                if connection_sender.get_connected_node_name() == event.widget.get_name():
                    connection_sender.reset()
