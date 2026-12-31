from tkinter import Label, END
from frontend.fields.field import Field
from frontend.event_bus import EventBus
from frontend.helpers.custom_entry import CustomEntry


class ConnectionSender(Field):
    def __init__(self, master):
        super().__init__(master=master)
        self.master = master

        self.current_connected_node = None
        self.current_connected_node_funcid = None
        self.current_connected_node_id = None

        self.info_text = CustomEntry(self, justify="center")
        self.info_text.pack(expand=True, side="left")
        self.info_text.set_text("connected to")

        self.connected_node_name = Label(self, text="None")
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

    def get_connected_node_identifier(self):
        return self.current_connected_node_id

    def get_data(self):
        data = self.get_connected_node_identifier()
        if data == "None": return None
        return data

    def get_id(self):
        return self.info_text.get_text()

    def set_id_and_data(self, identifier, data):
        self.current_connected_node_id = data
        self.info_text.delete(0, END)
        self.info_text.insert(END, identifier)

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
