from tkinter import *

from ..values.colors import *


class WindowDesignMixin:
    def setupdesign(self):
        # Label(self, text=self.title(), font=("Arial", 16), anchor=W, bg=PRIMARY_COLOR, padx=16).pack(anchor=N, ipady=16, expand=True, fill=X)
        
        self.configure(background=BACKGROUND_COLOR, padx=16, pady=16)