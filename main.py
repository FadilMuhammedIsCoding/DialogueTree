import tkinter
from backend.data.parser import Parser
from backend.save_system.file_system import FileSystem
from frontend.screens.node_board import NodeBoard
from frontend.event_bus import EventBus
from backend.save_system.config_system import ConfigSystem


class Manager(tkinter.Tk):
    def __init__(self):
        super().__init__()
        self.title("Dialogue Tree")
        self.geometry("960x540")

        self.event_bus = EventBus()
        self.config_system = ConfigSystem()

        self.menu_bar = tkinter.Menu(self)
        self['menu'] = self.menu_bar

        self.change_menu = tkinter.Menu(self.menu_bar)
        self.menu_bar.add_cascade(label="File", menu=self.change_menu)

        self.change_menu.add_command(label="Save", command=self.save)
        self.change_menu.add_command(label="Load", command=self.load)
        self.change_menu.add_separator()
        self.change_menu.add_command(label="Delete Configurations", command=self.delete_configuration)

        self.collection = NodeBoard(self)
        self.collection.pack(fill="both", expand=True)

        self.save_system = FileSystem()

    def save(self):
        final_dict = Parser.convert_collection_to_dictionary(self.collection.get_nodes())
        self.save_system.set_file_data(final_dict)

    def load(self):
        loaded_dict = self.save_system.get_file_data()
        if loaded_dict is None: return
        for node in self.collection.get_nodes(): node.destroy()
        Parser.convert_dictionary_to_collection(loaded_dict, self.collection)
        self.collection.after(100, self.collection.draw_connecting_lines)

    def delete_configuration(self):
        self.config_system.delete_file_data()
        self.collection.update_custom_node_list()

    def run(self):
        self.collection.draw_grid()
        self.mainloop()


if __name__ == "__main__":
    Manager().run()
