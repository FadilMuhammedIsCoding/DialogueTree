from tkinter import Canvas
from frontend.screens.collection import Collection
from frontend.containers.node import Node
from frontend.fields.connection_sender import ConnectionSender
from frontend.functionals.node_name import NodeName


class MurderMap(Collection):
    def __init__(self, master):
        super().__init__(master=master)
        self.nodes = []
        self.connecting_line_ids = []

        self.current_line_id = None

        self.grid_canvas = Canvas(self, state="disabled")

    @staticmethod
    def get_node_connection_senders(widget):
        connection_senders = []

        for child in widget.winfo_children():
            if type(child) is ConnectionSender:
                connection_senders.append(child)

        return connection_senders

    @staticmethod
    def get_node_node_name(widget):
        for child in widget.winfo_children():
            if type(child) is NodeName:
                return child

        return None

    def get_nodes(self):
        nodes_array = []

        for child in self.winfo_children():
            if not isinstance(child, Node): continue

            nodes_array.append(child)

        return nodes_array

    def move_motion(self, event):
        dx = event.x - self.global_initial_x
        dy = event.y - self.global_initial_y

        for node in self.get_nodes():
            node.x += dx
            node.y += dy
            node.place(x=node.x, y=node.y)

        self.draw_connecting_lines(None)

        self.global_initial_x = event.x
        self.global_initial_y = event.y

    def clear_all_lines(self):
        for line_id in self.connecting_line_ids:
            self.delete(line_id)

        self.connecting_line_ids.clear()

    def draw_searching_line(self, widget, x, y):
        self.delete(self.current_line_id)
        connection_sender = widget

        x0, y0 = connection_sender.get_connecting_position()
        x0, y0 = x0 - self.winfo_rootx(), y0 - self.winfo_rooty()
        x1, y1 = x - self.winfo_rootx(), y - self.winfo_rooty()

        self.current_line_id = self.create_line(x0, y0, x1, y1, width=3, fill="red")

    def draw_connecting_line(self, connection_sender):
        self.delete(self.current_line_id)

        x0, y0 = connection_sender.get_connecting_position()
        x0, y0 = x0 - self.winfo_rootx(), y0 - self.winfo_rooty()

        connected_node = None

        for child in self.get_nodes():
            if child.get_identifier() == connection_sender.get_connected_node_identifier():
                connected_node = child
                break

        if connected_node is None: return

        x1, y1 = connected_node.get_connecting_position()
        x1, y1 = x1 - self.winfo_rootx(), y1 - self.winfo_rooty()

        line_id = self.create_line(x0, y0, x1, y1, width=3, fill="red")
        self.connecting_line_ids.append(line_id)

    def draw_connecting_lines(self, event):
        self.clear_all_lines()

        for node in self.get_nodes():
            connection_senders = self.get_node_connection_senders(node)
            if len(connection_senders) == 0: continue
            for connection_sender in connection_senders: self.draw_connecting_line(connection_sender)
