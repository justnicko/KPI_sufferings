import os, shutil

labdir = os.path.normpath(r"C:\lab7\Averchenko")
try:
    os.mkdir(labdir)
    print("Directory was succesfully created!")
except FileExistsError:
    print("Directory already exists")

shutil.copy(os.path.join(os.path.dirname(__file__), "utils", "1.txt"), labdir)
