from pathlib import Path
import os

def read_file_and_folder():
    path = Path('')
    items=list(path.rglob('*'))
    for i, items in enumerate(items):
          print(f"{i+1}: {items}")

def createfile():
    try:
        read_file_and_folder()
        name = input("Please twll your file name:- ")
        p =Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data=input("What do u want to write in this file:- ")
                fs.write(data)
        print("File Created Succesfully:- ")
    except Exception as err:
        print(f"An error occured: {err}")

def readfile():
    read_file_and_folder()
    name = input("Which file you want to read:- ")
    p = Path(name)
    if p.exists() and p.is_file():
        with open(p, 'r') as fs:
            data=fs.read()
            print(data)

def updatefile():
    try:
        read_file_and_folder()
        name = input("Tell which file you want to update:- ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("Press 1 for changing a file:- ")
            print("Press 2 for over-writing a file:- ")
            print("Press 3 for appending a file:- ")

            res = int(input("Tell your response:- "))
            if res == 1:
                name = input("Please tell your new file name:- ")
                p2 = Path(name)
                p.rename(p2)
                print("File Re-name sucessfully")
            elif res == 2:
                with open(p, 'w') as fs:
                    data = input(" What do u want to over-write in this file:- ")
                    fs.write(data)
                print("File have over-write sucessfully")
            elif res == 3:
                with open(p, 'a') as fs:
                    data = input(" What do u want to appending in this file:- ")
                    fs.write(" " + data)
                print("Append sucessfully")
            else:
                print("Invalid option")
        else:
            print("No such file exists")
    except Exception as err:
        print(f"An error occured: {err}")
   
    
def delete_file():
    try:
        read_file_and_folder()
        name = input("Which file do u want to delete:- ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            print("File deleted sucessfully")
        else:
            print("No such file exists")
    except Exception as err:
        print(f"An error occured as: {err}")


print("Press 1 for Creating a file:- ")
print("Press 2 for Reading a file:- ")
print("Press 3 for Updating a file:- ")
print("Press 4 for Deleting a file:- ")

check = int(input("Please tell your response:- "))
if check==1:
    createfile()

if check ==2:
    readfile()

if check==3:
    updatefile()

if check==4:
    delete_file()
