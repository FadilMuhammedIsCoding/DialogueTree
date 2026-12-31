from tkinter import Label, Menu
from frontend.functionals.functional import Functional
from frontend.event_bus import EventBus
from backend.save_system.file_system import FileSystem


class DragBar(Label, Functional):
    def __init__(self, master):
        Label.__init__(self, master=master, text="==", height=1, borderwidth=2, relief="raised")
        Functional.__init__(self, master=master)
        self.event_bus = EventBus()
        self.save_system = FileSystem()

        self.bind("<ButtonPress-1>", self.drag_start)
        self.bind("<B1-Motion>", self.drag_motion)
        self.bind("<ButtonRelease-1>", self.drag_stop)

        self.master.place(x=self.master.x, y=self.master.y)

        self.context_menu = Menu(self, tearoff=False)
        self.bind("<ButtonPress-3>", self.show_context_menu)

        self.context_menu.add_command(label="Delete Node", command=lambda: self.master.destroy())
        self.context_menu.add_command(
            label="Save Node Structure", command=lambda: EventBus().emit(EventBus.NODE_SAVE_NEEDED, self.master)
        )

    def show_context_menu(self, event):
        self.context_menu.tk_popup(x=event.x_root, y=event.y_root)

    def drag_start(self, event):
        self.config(cursor="hand2")
        self.master.initial_x = event.x
        self.master.initial_y = event.y

    def drag_motion(self, event):
        EventBus().emit(EventBus.MOVING)
        self.master.x = self.master.winfo_x() - self.master.initial_x + event.x
        self.master.y = self.master.winfo_y() - self.master.initial_y + event.y
        self.master.place(x=self.master.x, y=self.master.y)

    def drag_stop(self, event):
        self.config(cursor="arrow")
