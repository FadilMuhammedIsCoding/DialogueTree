from frontend.events import *
from frontend.containers.node import Node
from frontend.fields.image_container import ImageContainer


class ImageNode(Node):
    def __init__(self, master, x=0, y=0):
        super().__init__(master=master, x=x, y=y)

        self.image_container = ImageContainer(self)
        self.add_field(self.image_container)
