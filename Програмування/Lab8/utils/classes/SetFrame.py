from tkinter import *

from ..values.colors import PRIMARY_COLOR

class SetFrame(Frame):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs, bg=PRIMARY_COLOR, padx=8, pady=8)