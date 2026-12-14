from tkinter import *

from .SetFrame import *
from ..mixins.WindowDesignMixin import WindowDesignMixin
from ..values.colors import *

class MainPage(Tk, WindowDesignMixin):
    def __init__(self, title):
        super().__init__()
        self.title(title)
        self.geometry("800x600")

        self.setupdesign()

    def setupdesign(self):
        super().setupdesign()
        self.grid_columnconfigure(0, weight=1, uniform="content")
        self.grid_columnconfigure(1, minsize=32, weight=0)
        self.grid_columnconfigure(2, weight=1, uniform="content")
        self.grid_columnconfigure(3, minsize=32, weight=0)
        self.grid_columnconfigure(4, weight=1, uniform="content")

        dataframe = Frame(self, bg=BACKGROUND_COLOR)
        dataframe.grid_columnconfigure(0, weight=1, uniform="content")
        dataframe.grid_columnconfigure(1, minsize=8, weight=0)
        dataframe.grid_columnconfigure(2, weight=1, uniform="content")
        dataframe.grid_rowconfigure(0, weight=1)
        dataframe.grid_rowconfigure(1, minsize=8, weight=0)
        dataframe.grid_rowconfigure(2, weight=1)

        namelabel = Label(dataframe, justify=LEFT, text="Аверченко Микола\nМиколайович", font=("Arial", 20), bg=PRIMARY_COLOR, fg=TEXT_COLOR, padx=8, pady=8)
        namelabel.grid(row=0, column=0, columnspan=3, sticky="we")

        grouplabel = Label(dataframe, text="Група: ІО-61", font=("Arial", 16), bg=PRIMARY_COLOR, fg=TEXT_COLOR, padx=8, pady=8)
        listnumberlabel = Label(dataframe, text="У списку: 1", font=("Arial", 16), bg=PRIMARY_COLOR, fg=TEXT_COLOR, padx=8, pady=8)
        grouplabel.grid(row=2, column=0)
        listnumberlabel.grid(row=2, column=2)

        dataframe.grid(row=0, column=0, sticky="we")
        
        resultset = SetFrame(self)
        resultset.grid(row=0, column=2, columnspan=3, sticky="we")



