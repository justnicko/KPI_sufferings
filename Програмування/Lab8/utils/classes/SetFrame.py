from tkinter import *

from ..values.colors import *

class SetFrame(LabelFrame):
    def __init__(self, master=None, title="", **kwargs):
        label = Label(text=title, font=("Arial", 16), anchor=W, bg=BACKGROUND_COLOR, fg=TEXT_COLOR)
        super().__init__(master, **kwargs, labelwidget=label, bg=BACKGROUND_COLOR)