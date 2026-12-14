from tkinter import *
from utils import Page
from utils import MainPage

setA = {"a", "b", "c"}
setB = {"b", "c", "d"}
setC = {"c", "d", "e"}

root = MainPage("Головна сторінка", setA, setB, setC, set())

root.mainloop()