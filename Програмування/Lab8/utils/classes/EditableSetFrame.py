from tkinter import *

import SetFrame

class EditableSetFrame(SetFrame):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)