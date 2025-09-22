print("Azizbek")
print("Mening ismim Azizbek " , "yoshim 16")
print( 9 , 5 , 2025 , sep="/")
text = ("Python juda zo'r")
print(end= text)
num = (input("sonni kiriting"))
num1 = (input("sonni kiriting"))
print(int(num) + int(num1))

son = (input("sonni kiriting"))
son1= (input("sonni kiriting"))
print(int(son) / int(son1))

son2 = (input("sonni kiriting"))
son3 = (input("sonni kiriting"))
print(int(son2) // int(son3))
son4 = (input("sonni kiriting"))
son5 = (input("sonni kiriting"))
print(int(son4)  int(son5))
print(9%2)

son = int(input("sonni kiriting"))
son1 = int(input("sonni kiriting"))
print(son ** son1)

mun = int(input("sonni kiriting"))
print(type(mun))
mun1 = flaut(input("sonni kiriting"))
print(type(mun))

age = input("yoshingiz nechida?  ")
print(age)

ism = input("Ismingizni kiriting:  ")
print(ism)

ism1 = input("Ismingizni kiriting:  ")
salom = "Assalomu alaykum, " + ism1
print(salom)

raqam = int(input("sonni kiriting:  "))
raqam1 = int(input("sonni kiriting:  "))
print(raqam + raqam1)

yosh = int(input("Yoshingizni kiriting:  "))
print(yosh * 2)

text = ("123")
raq = int(text)
print( text)

raq1 = ("3.34")
raq2 = int(3.34)
print(raq2)

text1 = ("134")
raq3 = str(text1)
qosh = ("Xayrli kun")
qosh1 = (raq3 + qosh)
print(text1 + qosh)

raq4 = int(input("sonni kiriting:  "))
raq5 = int(input("sonni kiriting:  "))
print((raq5 + raq4) / 2)

uzunlik = int(input("Uzunlikni kiriting:  "))
kenglik = int(input("Kenglikni kiriting:  "))
print(uzunlik + kenglik)

asos = int(input("Asosni kiriting:  "))
balandlik = int(input("Balandlikni kiriting:  "))
print((asos * balandlik) / 2)

tugilgan = int(input("Tug'ilgan yilingizni kiriting:  "))
yosh = (2025 - tugilgan)
print(yosh)

radius = int(input("Radiusni kiriting:  "))
pi = 3.14
print((pi * radius) ** 2)

mun1 = input("sonni kiriting:  ")
mun = 3
kasr = float(mun)
print( kasr, type(mun))

mun2 = input("sonni kiriting:  ")
mun3 = 3.24
butun = int(mun3)
print(butun, type(mun3))

pi = 3.14
print(pi)

import math
ildiz = int(input("Ildizini olishni istagan soningizni kiriting:  "))
print(math.sqrt(ildiz))

import math
kotarish = int (input("sonni kiriting: "))
kotarish1 = int (input("sonni kiriting: "))
print(math.pow(kotarish , kotarish1))

yaxlit = float(input("sonni kiriting:  "))
import math
print(math.ceil(yaxlit))

yaxlitlash =  float(input("sonni kiriting:  "))
import math
print(math.floor(yaxlitlash))

r = int(input("Radiusni kiriting:  "))
p = 3.14
print(2 * p * r)

b = str(input("matn kiriting: ") [0:0:1])
print(b)

d = str(input("matn kiriting: ") [2:5])
print(d)

tx = str(input("matn kiriting: ")).upper()
print(tx)

tx2 = str(input("matn kiriting: ")).lower()
print(tx2)

rp = str(input("matn kiriting: ")).replace("a" , "o")
print(rp)

eng = int(input(" 1-Sonni kiriting:  "))
eng1 = int(input("2-Sonni kiriting:  "))
eng2 = int(input("3-Sonni kiriting:  "))
if eng>=eng1 and eng>=eng2:
    print(eng)
elif eng1>=eng and eng1>=eng2:
    print(eng1)
else:
    print(eng2)    

a = str(input("Matn kiriting:  "))
print(a.count("a"))

ism = str(input("Ismingizni kiriting:  "))
familya = str(input("Familyangizni kiriting:  "))
print(f"{ism} {familya}")

teskari = int(input("sonni kiriting:  ") [::-1])
print(teskari)

sp = str(input("Matn kiriting:  ") [::-1])
print(sp)

parol = int(input("Parolni kiriting:  "))
if parol<=8 and parol>=16:
    print("parolqabul qilinmadi")
else:
    print("parol qabul qilindi")
