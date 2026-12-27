from tkinter import Label, Entry, END
from frontend.fields.field import Field
from frontend.events import *
from frontend.event_bus import EventBus


class ConnectionSender(Field):
    def __init__(self, master, connected_node_name="None", current_connected_node_id=None):
        super().__init__(master=master)
        self.master = master

        self.current_connected_node = None
        self.current_connected_node_funcid = None
        self.current_connected_node_id = current_connected_node_id

        self.info_text = Entry(self, justify="center")
        self.info_text.pack(expand=True, side="left")
        self.info_text.insert(END, "connected to")

        self.connected_node_name = Label(self, text=connected_node_name)
        self.connected_node_name.pack(expand=True, side="left")

        self.connector = Label(self, text=" O ")
        self.connector.pack(expand=True, side="left")

        self.connector.bind("<ButtonPress-1>", self.mouse_pressed)
        self.connector.bind("<B1-Motion>", self.mouse_motion)
        self.connector.bind("<ButtonRelease-1>", self.mouse_release)

    def reset(self):
        self.current_connected_node = None
        self.current_connected_node_id = None
        self.connected_node_name.config(text="None")

    def get_data(self):
        return self.get_connected_node_identifier()

    def get_id(self):
        return self.info_text.get()

    def set_connected_node_name(self, new_connected_node_name):
        self.connected_node_name.config(text=new_connected_node_name)

    def belongs_to_receiver(self, widget):
        current_widget = widget

        from frontend.containers.node import Node
        if isinstance(current_widget, Node):
            return current_widget
        if current_widget == self.winfo_toplevel() or current_widget is None:
            return None

        return self.belongs_to_receiver(current_widget.master)

    def get_connecting_position(self):
        x = self.connector.winfo_rootx() + (self.connector.winfo_width() // 2)
        y = self.connector.winfo_rooty() + (self.connector.winfo_height() // 2)
        return x, y

    def mouse_pressed(self, event):
        EventBus().emit(EventBus.SEARCH_STARTED)
        # self.event_generate(SEARCH_STARTED)
        self.reset()

    def mouse_motion(self, event):
        EventBus().emit(EventBus.SEARCHING, self, event.x_root, event.y_root)
        self.reset()

        detected_widget = self.winfo_containing(event.x_root, event.y_root)
        connection_receiver = self.belongs_to_receiver(detected_widget)
        if connection_receiver is None or connection_receiver == self.master: return
        self.current_connected_node = connection_receiver
        self.current_connected_node_id = connection_receiver.get_identifier()

        self.set_connected_node_name(connection_receiver.get_name())

    def mouse_release(self, event):
        EventBus().emit(EventBus.SEARCH_ENDED)

    def on_connection_receiver_name_changed(self, event):
        self.set_connected_node_name(self.current_connected_node.get_name())

    def get_connected_node_name(self):
        return self.connected_node_name["text"]

    def get_connected_node_identifier(self):
        return self.current_connected_node_id
