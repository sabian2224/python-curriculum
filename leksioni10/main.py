import os
#File Handling
#Funksioni kryesor për të punuar me files në Python është funksioni open().
#Funksioni open() merr dy parametra: 
# -->(filename, mode).



#Modes:
"""

"r" - Read - Default value. Opens a file for reading, error if the file does not exist

"a" - Append - Opens a file for appending, creates the file if it does not exist

"w" - Write - Opens a file for writing, creates the file if it does not exist

"x" - Create - Creates the specified file, returns an error if the file exists

"""
"""
#-W-
with open("shopping_list.txt", "w") as file:
    file.write("Laptop\nMouse\nKeyboard\n")


#--Append--
file = open("shopping_list.txt", "a")
file.write("iPhone")
file.close()


#-Reading a file

file = open("shopping_list.txt", "r")
print(file.read())
file.close()

# -X-
file = open("shopping_list.txt", "x")"""





#1.----- Open a file -----
#Funksioni open() kthen një objekt file (file object),
#i cili ka një met\odë read() për të lexuar përmbajtjen e skedarit:


#Për të hapur një file për lexim(reading), 
#mjafton të specifikoni emrin e file open("file"):

#2. ----- Write to an Existing File -----
#Për të shkruar në një file ekzistues, 
# duhet të shtoni një parametër në funksionin open():
"""
"a" - Append - will append to the end of the file
"w" - Write - will overwrite any existing content
"""

#3.----- Overwrite Existing Content -----


#4. ----- Create a New File -----
#Për të krijuar një file në Python, 
# përdorni metodën open(), me një nga parametrat e mëposhtëm:

"""
"x" - Create - will create a file, returns an error if the file exists

"a" - Append - will create a file if the specified file does not exists

"w" - Write - will create a file if the specified file does not exists

"""

#5. ----- Delete a File -----
#Për të fshirë një file, duhet 
# të importoni modulin OS dhe të ekzekutoni funksionin os.remove()

#6. ------ Check if File exist: -----
#Për të shmangur një error, mund të kontrolloni 
# nëse file ekziston para se të përpiqeni ta fshini

"""
if os.path.exists("files/demofile.txt"):
    os.remove("files/demofile.txt")
    print("File succesfuly deleted")
else:
    print("This file does not exist")
"""

#Shopping list

