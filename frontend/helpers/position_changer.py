from tkinter import Label
from frontend.events import *
from frontend.event_bus import EventBus


class PositionChanger(Label):
    def __init__(self, master):
        super().__init__(master=master, text="===", height=1, cursor="hand2")

        self.clicked_y = 0
        self.position_changed = False

        self.bind("<ButtonPress-1>", self.drag_start)
        self.bind("<B1-Motion>", self.drag_motion)
        self.bind("<ButtonRelease-1>", self.drag_stop)

    def drag_start(self, event):
        self.position_changed = False
        self.clicked_y = event.y

    def drag_motion(self, event):
        if self.position_changed: return
        
        limit = self.master.winfo_height() / 2
        if self.clicked_y - event.y > limit:
            self.event_generate(EventBus.CHANGE_POSITION, y=-1)
            self.event_generate("<ButtonRelease-1>")
        elif self.clicked_y - event.y < -limit:
            self.event_generate(EventBus.CHANGE_POSITION, y=1)
            self.event_generate("<ButtonRelease-1>")

    def drag_stop(self, event):
        self.position_changed = True
        self.clicked_y = event.y
        EventBus().emit(EventBus.POSITION_CHANGED)
        self.event_generate(EventBus.POSITION_CHANGED)

