from tkinter import *

from .CalcPage import CalcPage
from .StyledButton import StyledButton
from .EditableSetFrame import EditableSetFrame
from .SetFrame import *
from .StyledLabel import StyledLabel
from ..mixins.WindowDesignMixin import WindowDesignMixin
from ..values.styles import *

class MainPage(Tk, WindowDesignMixin):
    def __init__(self, title, setA, setB, setC, resultset):
        super().__init__()
        self.title(title)
        self.geometry("800x600")

        self.setupdesign(setA, setB, setC, resultset)

    def setupdesign(self, setA, setB, setC, resultset):
        super().setupdesign()
        self.grid_rowconfigure(0, weight=1, uniform="content")
        self.grid_rowconfigure(1, weight=0)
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

        grouplabel = StyledLabel(dataframe, text="Група: ІО-61", font=(BASE_FONT[0], 10))
        listnumberlabel = StyledLabel(dataframe, text="У списку: 1", font=(BASE_FONT[0], 10))
        grouplabel.grid(row=2, column=0, sticky="we")
        listnumberlabel.grid(row=2, column=2, sticky="we")

        dataframe.grid(row=0, column=0, sticky="nswe")
        resultset = SetFrame(self, resultset, label_text="Результат")
        resultset.grid(row=0, column=2, columnspan=3, sticky="nswe")

        inputsetlabel = StyledLabel(self, text="Вхідні множини A, B, C для нового обчислення:")
        inputsetlabel.grid(row=1, column=0, columnspan=5, sticky="we", pady=16)

        setAframe = EditableSetFrame(self, setA, label_text="Множина A")
        setAframe.grid(row=2, column=0, sticky="nswe")
        setBframe = EditableSetFrame(self, setB, label_text="Множина B")
        setBframe.grid(row=2, column=2, sticky="nswe")
        setCframe = EditableSetFrame(self, setC, label_text="Множина C")
        setCframe.grid(row=2, column=4, sticky="nswe")

        linkbutton = StyledButton(self, text="Перейти до обчислення", font=(BASE_FONT[0], 12), cursor="hand2", command=lambda: CalcPage(self, setA, setB, setC, resultset))
        linkbutton.grid(row=3, column=4, sticky="we", pady=16)
