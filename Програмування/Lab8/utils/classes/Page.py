from tkinter import *
from ..mixins.WindowDesignMixin import WindowDesignMixin
from ..values.styles import *

class Page(Toplevel, WindowDesignMixin):
    def __init__(self, root, title):
        super().__init__(root)
        self.title(title)
        self.geometry("800x600")

        self.setupdesign()