from tkinter import *

from ..values.styles import BACKGROUND_COLOR, BASE_FONT, TEXT_COLOR


class StyledFrame(LabelFrame):
    def __init__(self, master=None, label_text="", label_font=BASE_FONT, **kwargs):
        label = Label(
            master,
            text=label_text,
            font=label_font,
            anchor=W,
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
        )
        kwargs.setdefault("bg", BACKGROUND_COLOR)
        super().__init__(master, labelwidget=label, **kwargs)
