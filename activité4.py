with open("file.text","r+") as file:
    text=file.read()

l=text.split()
dic={}
m=0
c=0
max=0
motp=""
motm=""
min=len(l)
for mot in l:
    if not mot.isalpha():
        continue

    n=text.count(mot)
    dic[mot]=n
    m+=len(mot)
    c+=1
    if n>max:
        max=n
        motp=mot
    if n < min:
        min=n
        motm=mot
    if mot==mot[::-1]:
        print(f"{mot} est un palindrome")
print(dic)
print(f"la moyene de  :{m/c}")
print(f"le mot le plus frequent est {motp}")
print(f"le mot le moin repeter est {motm}")

import re
import string
dicphrase={}
c=0
for phrase in re.split("[,.]",text):
    dicphrase[phrase]=len(phrase)
    c += 1
print(f"le nombre de phrase est {c}")
print(dicphrase)
ponctuations = [char for char in text if char in string.punctuation]
print("les ponctuation exicte dans le texte sont: ",ponctuations)

