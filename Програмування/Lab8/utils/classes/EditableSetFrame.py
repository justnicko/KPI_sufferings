from tkinter import *
from .StyledButton import StyledButton
import random
from ..values.styles import *
from .SetFrame import SetFrame

class EditableSetFrame(SetFrame):
    def __init__(self, master, curset, **kwargs):
        super().__init__(master, curset, **kwargs)
        self.curset = curset
        buttongrid = Frame(self, bg=BACKGROUND_COLOR)
        buttongrid.grid_columnconfigure(0, weight=1, uniform="content")
        buttongrid.grid_columnconfigure(2, weight=1, uniform="content")
        buttongrid.grid_columnconfigure(3, weight=1, uniform="content")

        addbutton = StyledButton(buttongrid, text="+", font=(BASE_FONT[0], 10), command=self.additem)
        addbutton.grid(row=0, column=0, sticky="we")

        removebutton = StyledButton(buttongrid, text="-", font=(BASE_FONT[0], 10), command=self.removeitem)
        removebutton.grid(row=0, column=2, sticky="we")

        randombutton = StyledButton(buttongrid, text="random", font=(BASE_FONT[0], 10), command=self.randomset)
        randombutton.grid(row=0, column=3, sticky="we")

        self.listbox.pack_forget()
        buttongrid.pack(fill=X, side=TOP, anchor=S)
        self.listbox.pack(fill=BOTH, expand=True, side=BOTTOM)

    def additem(self):
        toplevel = Toplevel(self)
        toplevel.title("Введіть елемент для додавання")
        Label(toplevel, text="Елемент:", font=BASE_FONT).pack(padx=16, pady=16)
        entry = Entry(toplevel, font=BASE_FONT)
        entry.pack(padx=16, pady=16)
        StyledButton(toplevel, text="Додати", font=(BASE_FONT[0], 10), command=lambda: self._add_item(toplevel, entry)).pack(padx=16, pady=16)

    def _add_item(self, toplevel, entry):
        item = entry.get()
        if item:
            self.curset.add(item)
            self.listbox.insert(END, item)
        toplevel.destroy()

    def removeitem(self):
        self.curset.discard(self.listbox.get(ACTIVE))
        self.listbox.delete(ACTIVE)

    def randomset(self):
        toplevel = Toplevel(self)
        toplevel.title("Введіть кількість елементів для генерації")
        Label(toplevel, text="Кількість елементів:", font=BASE_FONT).pack(padx=16, pady=16)
        entry = Entry(toplevel, font=BASE_FONT)
        entry.pack(padx=16, pady=16)
        StyledButton(toplevel, text="Згенерувати", font=(BASE_FONT[0], 10), command=lambda: self._random_set(toplevel, entry)).pack(padx=16, pady=16)

    def _random_set(self, toplevel, entry):
        try:
            count = int(entry.get())
            if count < 0:
                raise ValueError("Число має бути невід'ємним")
            self.curset.clear()
            self.listbox.delete(0, END)
            for _ in range(count):
                item = str(random.randint(1, 100))
                self.curset.add(item)
                self.listbox.insert(END, item)
        except ValueError as e:
            print(f"Ввід має бути числом: {e}")
        finally:
            toplevel.destroy()
