from tkinter import Entry, StringVar, Frame
from frontend.events import *
from frontend.functionals.functional import Functional
from frontend.event_bus import EventBus


class NodeName(Frame, Functional):
    def __init__(self, master):
        Functional.__init__(self, master=master)
        Frame.__init__(self, master=master)

        self.entry = Entry(master=self, width=12, justify="center", state="readonly")
        self.entry.pack(expand=True, fill="both")

        self.text = StringVar()
        self.entry.config(textvariable=self.text)

        self.text.set("Node")
        self.entry.bind("<Return>", self.hide_cursor)
        self.entry.bind("<ButtonPress-1>", self.show_cursor)

    def get_data(self):
        return self.text.get()

    def set_text(self, new_text):
        self.text.set(new_text)

    def hide_cursor(self, event):
        EventBus().emit(EventBus.NAME_CHANGED, self)
        self.entry.config(state="readonly")

    def show_cursor(self, event):
        self.entry.config(state="normal")
