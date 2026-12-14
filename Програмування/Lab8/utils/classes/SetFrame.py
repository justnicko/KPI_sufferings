from tkinter import *

from ..values.styles import *
from .StyledFrame import StyledFrame


class SetFrame(StyledFrame):
    def __init__(self, master, curset, label_text="", **kwargs):
        super().__init__(master, label_text=label_text, **kwargs)
        self.listbox = Listbox(self, font=BASE_FONT, bg=PRIMARY_COLOR, fg=TEXT_COLOR, selectbackground=SECONDARY_COLOR, selectforeground=TEXT_COLOR)
        self.listbox.insert(END, *curset)
        self.listbox.pack(fill=BOTH, expand=True, side=TOP)
