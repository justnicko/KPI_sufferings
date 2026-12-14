from tkinter import *

from ..values.styles import *


class WindowDesignMixin:
    def setupdesign(self):
        # Label(self, text=self.title(), font=("Arial", 16), anchor=W, bg=PRIMARY_COLOR, padx=16).pack(anchor=N, ipady=16, expand=True, fill=X)
        
        self.configure(background=BACKGROUND_COLOR, padx=16, pady=16)

        self.grid_columnconfigure(0, weight=1, uniform="content")
        self.grid_columnconfigure(1, minsize=32, weight=0)
        self.grid_columnconfigure(2, weight=1, uniform="content")
        self.grid_columnconfigure(3, minsize=32, weight=0)
        self.grid_columnconfigure(4, weight=1, uniform="content")