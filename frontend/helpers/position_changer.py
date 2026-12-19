from tkinter import Label


class PositionChanger(Label):
    def __init__(self, master):
        super().__init__(master=master, text="=", height=1, cursor="hand2")

        self.clicked_y = 0

        self.bind("<ButtonPress-1>", self.drag_start)
        self.bind("<B1-Motion>", self.drag_motion)
        self.bind("<ButtonRelease-1>", self.drag_stop)

    def drag_start(self, event):
        self.clicked_y = event.y

    def drag_motion(self, event):
        if self.clicked_y - event.y > 20:
            self.event_generate("<<ChangePosition>>", y=-1)
        elif self.clicked_y - event.y < -20:
            self.event_generate("<<ChangePosition>>", y=1)

    def drag_stop(self, event):
        pass

