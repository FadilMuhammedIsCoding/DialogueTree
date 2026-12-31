from tkinter import Canvas


class Collection(Canvas):
    def __init__(self, master):
        super().__init__(master=master, bg="lightgrey")

        self.grid_size = 16

        self.number_of_nodes = 0

        self.global_initial_x = 0
        self.global_initial_y = 0

        self.last_right_click_x = 0
        self.last_right_click_y = 0

        self.last_mouse_position_x = 0
        self.last_mouse_position_y = 0

        self.bind("<Motion>", self.on_mouse_motion)

        self.bind("<ButtonPress-2>", self.move_press)
        self.bind("<B2-Motion>", self.move_motion)
        self.bind("<ButtonRelease-2>", self.move_release)

    def draw_grid(self, offset_x=0, offset_y=0):
        self.update()

        for column in range(0, (self.winfo_screenwidth() // self.grid_size) + 1):
            self.create_line(
                column * self.grid_size, offset_y, column * self.grid_size, self.winfo_screenheight(), fill="darkgrey", width=2
            )

        for row in range(0, (self.winfo_screenheight() // self.grid_size) + 1):
            self.create_line(
                offset_x, row * self.grid_size, self.winfo_screenwidth(), row * self.grid_size, fill="darkgrey", width=2
            )

    def on_mouse_motion(self, event):
        self.last_mouse_position_x = event.x_root
        self.last_mouse_position_y = event.y_root

    def move_press(self, event):
        self.config(cursor="fleur")

        self.global_initial_x = event.x
        self.global_initial_y = event.y

    def move_motion(self, event):
        pass

    def move_release(self, event):
        self.config(cursor="arrow")
