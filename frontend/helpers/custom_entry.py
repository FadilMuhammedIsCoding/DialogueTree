from tkinter import Text
from frontend.event_bus import EventBus


class CustomEntry(Text):
    def __init__(self, master, justify="left", min_width=5, min_height=1, max_width=15, max_height=15):
        super().__init__(master=master, width=min_width, height=min_height, wrap="word")
        self.justify = justify
        self.tag_configure(justify, justify=justify)

        self.min_width = min_width
        self.min_height = min_height
        self.max_width = max_width
        self.max_height = max_height

        EventBus().connect(self, EventBus.UNFOCUS, self.hide_cursor)
        self.bind("<ButtonPress-1>", self.show_cursor)
        self.bind("<<Modified>>", lambda event: self.on_changed())
        self.bind("<Destroy>", lambda event: EventBus().disconnect(self, EventBus.UNFOCUS, self.hide_cursor))

        self.config(state="disabled")

    def hide_cursor(self):
        self.config(state="disabled")

    def show_cursor(self, event):
        self.config(state="normal")

    def get_text(self):
        return self.get("1.0", "end-1c")

    def set_text(self, new_text):
        self.show_cursor(None)
        self.insert("end", new_text)
        self.on_changed()
        self.hide_cursor()

    def on_changed(self):
        self.update_idletasks()
        self.event_generate(EventBus.TEXT_SET)
        self.tag_add(self.justify, "1.0", "end")

        width = max(min(self.count("1.0", "end", "displaychars")[0], self.max_width), self.min_width)
        height = max(min(self.count("1.0", "end", "displaylines")[0], self.max_height), self.min_height)

        self.config(width=width, height=height)
        self.edit_modified(False)
