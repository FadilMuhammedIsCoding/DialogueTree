from tkinter import Canvas, Button, Menu, Entry
from tkinter import filedialog, END
from PIL import Image, ImageTk
from frontend.fields.field import Field


class ImageContainer(Field):
    def __init__(self, master):
        super().__init__(master=master)
        self.low_quality_image = None
        self.high_quality_image: Image = None
        self.current_image_path = None

        self.last_x = 0
        self.last_y = 0

        self.entry = Entry(self)
        self.entry.pack(expand=True, fill="both", padx=3, pady=3)

        self.canvas = Canvas(self, width=256, height=144, borderwidth=3, relief="sunken")
        self.canvas.pack(padx=3, pady=3)

        self.context_menu = Menu(self, tearoff=False)

        self.button = Button(self, text="+", command=self.show_context_menu)
        self.button.bind("<ButtonPress-1>", self.on_mouse_clicked)
        self.button.pack(expand=True, fill="both", padx=3, pady=3)

        self.context_menu.add_command(label="Add Raw Image", command=self.on_add_image)
        self.context_menu.add_command(label="Remove Image", command=self.on_remove_image)

    def on_mouse_clicked(self, event):
        self.last_x = event.x_root
        self.last_y = event.y_root

    def show_context_menu(self):
        self.context_menu.tk_popup(x=self.last_x, y=self.last_y)

    def get_id(self):
        return self.entry.get()

    def get_data(self):
        return self.current_image_path

    def set_id_and_data(self, identifier, data):
        self.entry.delete(0, END)
        self.entry.insert(END, identifier)

        try:
            image_tk = self.get_image_from_path(data)
            self.draw_image_to_canvas(image_tk)
            self.current_image_path = data
        except Exception:
            self.on_remove_image()

    def get_image_from_path(self, path):
        image = Image.open(path)
        self.high_quality_image = image
        resized_height = self.canvas.winfo_reqheight()
        resized_width = image.width * (resized_height / image.height)
        image = image.resize((int(resized_width), int(resized_height)))

        image_tk = self.low_quality_image = ImageTk.PhotoImage(image)
        return image_tk

    def draw_image_to_canvas(self, image_tk):
        x = self.canvas.winfo_reqwidth() / 2 - image_tk.width() / 2
        y = self.canvas.winfo_reqheight() / 2 - image_tk.height() / 2
        self.canvas.create_image(x, y, image=image_tk, anchor="nw")

    def on_add_image(self):
        image_path = filedialog.askopenfilename(title="choose JSON file...", filetypes=[
            ("PNG", ".png"),
            ("JPEG", ".jpeg"),
            ("BitMap", ".bmp"),
        ])

        if image_path == '': return

        self.current_image_path = image_path
        image_tk = self.get_image_from_path(image_path)
        self.draw_image_to_canvas(image_tk)

    def on_remove_image(self):
        self.low_quality_image = None
        self.high_quality_image = None
        self.current_image_path = None
        self.canvas.delete("all")
        self.canvas.update()
