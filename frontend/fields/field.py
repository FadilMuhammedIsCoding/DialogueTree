from tkinter import Frame
from frontend.helpers.position_changer import PositionChanger


class Field(Frame):
    def __init__(self, master):
        super().__init__(master=master)
        self.master = master

        self.position_changer = PositionChanger(self)
        self.position_changer.pack(expand=True, side="left")
        self.position_changer.bind(
            "<<ChangePosition>>",
            lambda event: self.event_generate("<<ChangePosition>>", y=event.y)
        )
