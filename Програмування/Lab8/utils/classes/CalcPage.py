from os import path
from tkinter import *

from pathlib import Path

from .SetFrame import SetFrame

from .StyledLabel import StyledLabel
from ..values.styles import *

from .StyledFrame import StyledFrame
from .Page import Page

class CalcPage(Page):
    def __init__(self, master, setA, setB, setC, resultset):
        counter = 0

        super().__init__(master, "Сторінка обчислень")
        self.geometry("800x600")
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=1)

        formulaFrame = StyledFrame(self, label_text="Формула для обчислення", label_font=(BASE_FONT[0], 10))
        self.formulaImage = PhotoImage(file=Path(__file__).resolve().parent.parent / "images" / "formula1.png")
        Label(formulaFrame, image=self.formulaImage).pack()
        formulaFrame.grid(row=0, column=0, sticky="nswe")

        startingsetslabel = StyledLabel(self, text="Початкові множини A, B, C:", font=(BASE_FONT[0], 10))
        startingsetslabel.grid(row=1, column=0, sticky="we", pady=(16, 4))

        setsframe = Frame(self, bg=BACKGROUND_COLOR)
        setsframe.grid_rowconfigure(2, weight=1, uniform="content")
        setsframe.grid_rowconfigure(3, weight=1, uniform="content")
        setsframe.grid_rowconfigure(4, weight=1, uniform="content")
        setsframe.grid_columnconfigure(0, weight=1, uniform="content")

        setaframe = SetFrame(setsframe, setA, label_text="Множина A")
        setaframe.grid(row=2, column=0, sticky="nswe", pady=4)

        setbframe = SetFrame(setsframe, setB, label_text="Множина B")
        setbframe.grid(row=3, column=0, sticky="nswe", pady=4)

        setCframe = SetFrame(setsframe, setC, label_text="Множина C")
        setCframe.grid(row=4, column=0, sticky="nswe", pady=4)

        setsframe.grid(row=2, column=0, sticky="nswe")

        operationsframe = Frame(self, bg=BACKGROUND_COLOR)
        operationlabel = StyledLabel(operationsframe, text=f"Операція № {1}:", font=(BASE_FONT[0], 10))

    def calculate(self, setA, setB, setC):
        differenceAB = setA - setB
        intersectionBA = setB & setA
        unionABBA = differenceAB | intersectionBA
        unionCB = setC | setB

        operation_contexts = (
            (differenceAB, (setA, setB)),
            (intersectionBA, (setB, setA)),
            (unionABBA, (differenceAB, intersectionBA)),
            (unionABBA - unionCB, (unionABBA, unionCB))
        )

        return operation_contexts
        
