from tkinter import *

from ..values.styles import BASE_FONT, PRIMARY_COLOR, TEXT_COLOR


class StyledButton(Button):
    def __init__(self, master=None, **kwargs):
        kwargs.setdefault("justify", CENTER)
        kwargs.setdefault("anchor", CENTER)
        kwargs.setdefault("font", BASE_FONT)
        kwargs.setdefault("bg", PRIMARY_COLOR)
        kwargs.setdefault("fg", TEXT_COLOR)
        kwargs.setdefault("padx", 8)
        kwargs.setdefault("pady", 8)
        kwargs.setdefault("bd", 2)
        kwargs.setdefault("relief", GROOVE)
        super().__init__(master, **kwargs)
