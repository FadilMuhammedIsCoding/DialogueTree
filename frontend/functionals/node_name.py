from tkinter import Frame
from frontend.functionals.functional import Functional
from frontend.event_bus import EventBus
from frontend.helpers.custom_entry import CustomEntry


class NodeName(Frame, Functional):
    def __init__(self, master):
        Functional.__init__(self, master=master)
        Frame.__init__(self, master=master)

        self.entry = CustomEntry(master=self, justify="center")
        self.entry.pack(expand=True, fill="both")

        self.entry.bind(EventBus.TEXT_SET, lambda event: EventBus().emit(EventBus.NAME_CHANGED, self))

    def get_data(self):
        return self.entry.get_text()

    def set_data(self, new_text):
        self.entry.set_text(new_text)
