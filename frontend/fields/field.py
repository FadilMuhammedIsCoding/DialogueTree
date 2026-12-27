from tkinter import Frame
from frontend.helpers.position_changer import PositionChanger
from frontend.helpers.deleter import Deleter
from frontend.events import *
from frontend.event_bus import EventBus


class Field(Frame):
    def __init__(self, master):
        super().__init__(master=master)
        self.master = master

        self.position_changer = PositionChanger(self)
        self.position_changer.pack(expand=True, side="left")

        self.position_changer.bind(
            CHANGE_POSITION,
            lambda event: self.event_generate(CHANGE_POSITION, y=event.y)
        )
        self.position_changer.bind(
            POSITION_CHANGED,
            lambda event: self.event_generate(POSITION_CHANGED)
        )

        self.deleter = Deleter(self)
        self.deleter.pack(expand=True, side="left")

        self.bind("<Destroy>", lambda event: EventBus().emit(EventBus.FIELD_DELETED))

    def get_id(self):
        pass

    def get_data(self):
        pass
