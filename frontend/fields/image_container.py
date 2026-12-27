from tkinter import Canvas, Button, Frame, Menu
from tkinter import filedialog
from PIL import Image, ImageTk
from frontend.fields.field import Field


class ImageContainer(Field):
    def __init__(self, master):
        super().__init__(master=master)
        self.low_quality_image = None
        self.high_quality_image: Image = None

        self.last_x = 0
        self.last_y = 0

        self.canvas = Canvas(self, width=256, height=144, borderwidth=3, relief="sunken")
        self.canvas.pack()

        self.context_menu = Menu(self, tearoff=False)

        self.button = Button(self, text="+", command=self.show_context_menu)
        self.button.bind("<ButtonPress-1>", self.on_mouse_clicked)
        self.button.pack(expand=True, fill="both")

        self.context_menu.add_command(label="Add Raw Image", command=self.on_add_image)
        self.context_menu.add_command(label="Remove Image", command=self.on_remove_image)

    def on_mouse_clicked(self, event):
        self.last_x = event.x_root
        self.last_y = event.y_root

    def show_context_menu(self):
        self.context_menu.tk_popup(x=self.last_x, y=self.last_y)

    def get_id(self):
        return "image"

    def get_data(self):
        return self.high_quality_image.tobytes().decode("latin1")

    def on_add_image(self):
        image_path = filedialog.askopenfilename(title="choose JSON file...", filetypes=[
            ("PNG", ".png"),
            ("JPEG", ".jpeg"),
            ("BitMap", ".bmp"),
        ])

        if image_path == '': return

        image = Image.open(image_path)
        self.high_quality_image = image
        resized_height = self.canvas.winfo_reqheight()
        resized_width = image.width * (resized_height / image.height)
        image = image.resize((int(resized_width), int(resized_height)))

        image_tk = self.low_quality_image = ImageTk.PhotoImage(image)
        x = self.canvas.winfo_reqwidth() / 2 - image_tk.width() / 2
        y = self.canvas.winfo_reqheight() / 2 - image_tk.height() / 2
        self.canvas.create_image(x, y, image=image_tk, anchor="nw")

    def on_remove_image(self):
        self.low_quality_image = None
        self.high_quality_image = None
        self.canvas.delete("all")
        self.canvas.update()
