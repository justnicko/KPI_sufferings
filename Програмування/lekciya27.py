from tkinter import *
from tkinter import messagebox

def printer():
    print("Hello")

root = Tk() # зазвичай найперший рядок коду, створення об'єкта кореневого вікна
root.geometry("400x400")


# but = Button(root) # створення об'єкта кнопки і задання параметрів
# but["text"] = "Button name"
# but["height"] = 5
# but["width"] = 25
# but.pack() # Пакування віджета

# 2 спосіб

# but = Button(root, text="Buttt", height=5, width=25)
# but.bind("<Button-1>", printer) # Прив'язка колбека до натискання лкм
# but.pack()

# Найчастіші ітрибути  для зміни:
but = Button(
    root,
    text="Buttoner",
    width=30,
    height=2,
    bg="white",
    fg="blue",
    activebackground="blue",
    activeforeground="white",
    bd=0,
    command=printer
)
# but.pack()
but.place(x=100, y=100)

# messagebox.showinfo("Info", "alr")

lab1 = Label(
    root,
    text="Label\nstill label",
    font="Arial 18",
    relief=RAISED,
    bd=10,
    cursor="dot")
lab1.place(x=100, y=0)

photo = PhotoImage(file=r'D:\gitRepos\SDA\Lab2\Звіт\img\7.png')
photo.place(x=100, y=200)
en = Entry(root, )

root.mainloop() # Завжди кінець скрипта, запускає цикл програми