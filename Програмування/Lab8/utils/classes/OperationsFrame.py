from tkinter import *

from .SetFrame import SetFrame

from ..values.styles import BACKGROUND_COLOR, BASE_FONT
from .StyledButton import StyledButton
from .StyledLabel import StyledLabel


class OperationsFrame(Frame):
    def __init__(self, master, setA, setB, setC):
        super().__init__(master, bg=BACKGROUND_COLOR)
        self.operations = self.calculate(setA, setB, setC)
        self.selected_operation_index = IntVar(self, 0)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        self.operationlabel = StyledLabel(
            self,
            text="",
            font=(BASE_FONT[0], 10),
        )
        self.operationlabel.grid(row=0, column=0, columnspan=2, sticky="we")

        prevButton = StyledButton(
            self,
            text="<-",
            command=lambda: self.update_operation(-1),
        )
        prevButton.grid(row=1, column=0, sticky="we")

        nextButton = StyledButton(
            self,
            text="->",
            command=lambda: self.update_operation(1),
        )
        nextButton.grid(row=1, column=1, sticky="we")

        firstOperandSet = SetFrame(self, setA, "Перший операнд")
        firstOperandSet.grid(row = 2, column=0, columnspan=2, sticky="we")

        secondOperandSet = SetFrame(self, setB, "Другий операнд")
        secondOperandSet.grid(row = 3, column=0, columnspan=2, sticky="we")

        self.update_operation(0)

    def update_operation(self, direction):
        index = max(
            min(
                self.selected_operation_index.get() + direction,
                len(self.operations) - 1,
            ),
            0,
        )
        self.selected_operation_index.set(index)
        self.operationlabel.config(
            text=f"Операція № {index + 1}:\n{self.operations[index][0]}"
        )
        self.firstOperandSet = SetFrame(self, self.operations[self.selected_operation_index.get()][2][0], "Перший операнд")
        self.secondOperandSet = SetFrame(self, self.operations[self.selected_operation_index.get()][2][1] , "Другий операнд")

    def calculate(self, setA, setB, setC):
        differenceAB = setA - setB
        intersectionBA = setB & setA
        unionABBA = differenceAB | intersectionBA
        unionCB = setC | setB

        return (
            ("A \ B", differenceAB, (setA, setB)),
            ("B ∩ A", intersectionBA, (setB, setA)),
            ("(A \ B) ∪ (B ∩ A)", unionABBA, (differenceAB, intersectionBA)),
            ("C ∪ B", unionCB, (setC, setB)),
            ("((A \ B) ∪ (B ∩ A)) \ (C ∪ B)", unionABBA - unionCB, (unionABBA, unionCB)),
        )
