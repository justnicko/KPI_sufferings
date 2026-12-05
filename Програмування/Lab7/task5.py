import shelve, os, shutil
from utils import lab6objs

labpath = os.path.normpath(r"C:\lab6")
dbname = "lab6obj"

try:
    os.mkdir(labpath)
    print("Directory was succesfully created!")
except FileExistsError: 
    print("Directory already exists")

with shelve.open(dbname) as db:
    db["CafeCalculator"] = lab6objs.CafeCalculator
    db["weekly_discs"] = lab6objs.weekly_discs
    db["menu"] = lab6objs.menu
    db["calc"] = lab6objs.calc

dbtargetpath = os.path.join(labpath, dbname)

if (os.path.exists(dbtargetpath)):
    print("Deleting previous obj file...")
    os.remove(dbtargetpath)

shutil.move(dbname, dbtargetpath)
print("Obj file was succesfully moved!")

with shelve.open(dbtargetpath) as db:
    db.update(new1="hello", new2=2026, goodwork = True)
    db.pop("new2")
    db.popitem()
    print("=" * 50)
    print("Modified file items: ")
    for item in db.items():
        print("\n\t", item[0], ":", item[1])
    print("=" * 50)
