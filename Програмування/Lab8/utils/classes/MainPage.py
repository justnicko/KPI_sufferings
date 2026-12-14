from tkinter import *
from .SetFrame import *
from .StyledLabel import StyledLabel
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
        self.grid_rowconfigure(0, weight=1, uniform="content")
        self.grid_rowconfigure(2, weight=1, uniform="content")

        dataframe = Frame(self, bg=BACKGROUND_COLOR)
        dataframe.grid_columnconfigure(0, weight=1, uniform="content")
        dataframe.grid_columnconfigure(1, minsize=8, weight=0)
        dataframe.grid_columnconfigure(2, weight=1, uniform="content")
        dataframe.grid_rowconfigure(0, weight=0)
        dataframe.grid_rowconfigure(1, minsize=8, weight=0)
        dataframe.grid_rowconfigure(2, weight=0)

        namelabel = StyledLabel(dataframe, text="Аверченко Микола\nМиколайович")
        namelabel.grid(row=0, column=0, columnspan=3, sticky="we")

        grouplabel = StyledLabel(dataframe, text="Група: ІО-61", font=("Arial", 10))
        listnumberlabel = StyledLabel(dataframe, text="У списку: 1", font=("Arial", 10))
        grouplabel.grid(row=2, column=0, sticky="we")
        listnumberlabel.grid(row=2, column=2, sticky="we")

        dataframe.grid(row=0, column=0, sticky="nswe")
        resultset = SetFrame(self, title="Результат")
        resultset.grid(row=0, column=2, columnspan=3, sticky="nswe")

        inputsetlabel = StyledLabel(self, text="Вхідні множини A, B, C для нового обчислення:", pady=16)
        inputsetlabel.grid(row=1, column=0, columnspan=5, sticky="we")

        setA = SetFrame(self, title="Множина A")
        setA.grid(row=2, column=0, sticky="nswe")
        setB = SetFrame(self, title="Множина B")
        setB.grid(row=2, column=2, sticky="nswe")
        setC = SetFrame(self, title="Множина C")
        setC.grid(row=2, column=4, sticky="nswe")
