import pickle, os, shutil
from utils import lab5objs

labpath = os.path.normpath(r"C:\lab5")

try:
    os.mkdir(labpath)
    print("Directory was succesfully created!")
except FileExistsError: 
    print("Directory already exists")

with open("labobj.py", "wb") as labobj:
    pickle.dump(lab5objs.keys, labobj)
    pickle.dump(lab5objs.menu, labobj)

objtargetpath = os.path.join(labpath, labobj.name)
if (os.path.exists(objtargetpath)):
    print("Deleting previous obj file...")
    os.remove(objtargetpath)
shutil.move(labobj.name, objtargetpath)
print("Obj file was succesfully moved!")

with open(objtargetpath, "rb") as labobj:
    objcopypath = os.path.join(labpath, "labobjcopy.py")
    with open(objcopypath, "wb+") as objcopy:
        pickle.dump(pickle.load(labobj), objcopy)
        pickle.dump(pickle.load(labobj), objcopy)
        pickle.dump("new exciting data", objcopy)
        print("Obj file copy with new data was created!")
