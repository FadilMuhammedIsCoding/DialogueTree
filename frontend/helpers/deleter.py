from frontend.functionals.functional import Functional
from tkinter import Button


class Deleter(Button, Functional):
    def __init__(self, master):
        Button.__init__(self, master=master, text="X")
        Functional.__init__(self, master=master)

        self.config(command=self.on_pressed)

    def on_pressed(self):
        self.master.destroy()
