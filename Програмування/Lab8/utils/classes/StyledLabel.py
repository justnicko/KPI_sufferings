from tkinter import *

from ..values.colors import PRIMARY_COLOR, TEXT_COLOR


class StyledLabel(Label):
    def __init__(self, master=None, **kwargs):
        kwargs.setdefault("justify", LEFT)
        kwargs.setdefault("anchor", W)
        kwargs.setdefault("font", ("Arial", 18))
        kwargs.setdefault("bg", PRIMARY_COLOR)
        kwargs.setdefault("fg", TEXT_COLOR)
        kwargs.setdefault("padx", 8)
        kwargs.setdefault("pady", 8)
        kwargs.setdefault("bd", 2)
        kwargs.setdefault("relief", GROOVE)
        super().__init__(master, **kwargs)
