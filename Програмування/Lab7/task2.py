import os

try:
    os.mkdir(os.path.normpath(r"C:\lab7\Averchenko"))
    print("Directory was succesfully created!")
except FileExistsError:
    print("Directory already exists")
