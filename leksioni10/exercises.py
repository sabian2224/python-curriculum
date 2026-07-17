"""
1. Read Entire File
Shkruani nje program ne Python qe lexon
te gjithe permbajtjen e nje file tekst.

"""
#with open("files/fruits.txt", "r") as file:
   # print(file.read())


"""
2. Read First N Lines
Shkruani nje program ne Python qe 
lexon N rreshtat e pare te nje file.

"""
n = int(input("How many lines?.._"))
with open("files/fruits.txt", "r") as file:
    lines = file.readlines()
    if n > len(lines):
        print("Index out of range")
    else:
      for x in range(len(lines)-n, len(lines)):
         lines[x] = lines[x][:2]
         print(lines[x])
   




"""
3. Shkruani nje program ne Python qe shton
   tekst ne fund te nje file dhe e shfaq te gjithe file.

"""



"""
4. Shkruani nje program ne Python qe 
   lexon N rreshtat e fundit te nje file.
   
"""


"""
1.Ruaj një listë detyrash ditore

Krijo një file tasks.txt dhe shto 3 detyra, nga një për çdo rresht.

Shembull përmbajtjeje:
Finish homework
Go to gym
Call client

2.Lexo file tasks.txt dhe shfaq gjithë përmbajtjen.

3. Numëro sa detyra ka në file
Lexo tasks.txt dhe trego sa rreshta ka.
readlines() ose splitlines()
Shembull output:
You have 3 tasks.

"""



"""
4. Ruaj emrat e klientëve

Krijo një file clients.txt dhe shto 5 emra klientësh.

Pastaj lexo file-in dhe shfaq:

klientin e parë
klientin e fundit

"""






