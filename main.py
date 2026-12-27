import tkinter
from backend.data.parser import Parser
from backend.save_system.save_system import SaveSystem
from frontend.screens.node_board import NodeBoard
from frontend import event_bus


class Manager:
    def __init__(self):
        self.root = tkinter.Tk()
        self.root.title("Dialogue Tree")
        self.root.geometry("960x540")

        event_bus.INSTANCE = event_bus.EventBus()

        self.menu_bar = tkinter.Menu(self.root)
        self.root['menu'] = self.menu_bar

        self.change_menu = tkinter.Menu(self.menu_bar)
        self.menu_bar.add_cascade(label="File", menu=self.change_menu)

        self.change_menu.add_command(label="Save", command=self.save)
        self.change_menu.add_command(label="Load", command=self.load)

        self.collection = NodeBoard(self.root)
        self.collection.pack(fill="both", expand=True)

        self.save_system = SaveSystem()

    def save(self):
        final_dict = Parser.convert_collection_to_dictionary(self.collection.get_nodes())
        self.save_system.set_file_data(final_dict)

    def load(self):
        loaded_dict = self.save_system.get_file_data()
        if loaded_dict is None: return
        for node in self.collection.get_nodes(): node.destroy()
        Parser.convert_dictionary_to_collection(loaded_dict, self.collection)
        self.collection.after(100, lambda: self.collection.draw_connecting_lines(None))

    def run(self):
        self.collection.draw_grid()
        self.root.mainloop()


if __name__ == "__main__":
    Manager().run()
