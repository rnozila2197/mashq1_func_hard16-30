# 16
def tekshir(a, b):
    if a % 2 == 0 and b % 2 == 0:
        return "Ikkalasi juft"
    elif a % 2 == 1 and b % 2 == 1:
        return "Ikkalasi toq"
    else:
        return "Aralash"

res = tekshir(4, 6)
print(res)

# 17
def tel_raqam(a):
    if len(a) == 9:
        return "Togri raqam"
    else:
        return "Noto‘g‘ri raqam"

res = tel_raqam("397747833")
print(res)

# 18
def palindrom_tek(a):
    if a == a[::-1] and len(a) > 5:
        return "Katta palindrom"
    else:
        return "Oddiy yoki palindrom emas!"

res = palindrom_tek("radar")
print(res)

# 19
def son_tek(a):
    if a > 0 and a <= 50:
        return "Kichik musbat"
    elif a > 50:
        return "Katta musbat"
    else:
        return "Manifiy yoki nol"

res = son_tek("50")
print(res)

# 20
def malumotlar(nomi, paroli):
    if len(nomi) == 6 and len(paroli) == 6:
        return "Qabul qilindi!"
    else:
        return "Malumotlar!"

res = malumotlar("jemfur", 666666)



# 21-30
# 21
def eng_katta(a, b, c):
    if a >= b and a >= c:
        return "Eng katta: " + str(a)
    elif b >= a and b >= c:
        return "Eng katta: " + str(b)
    else:
        return "Eng katta: " + str(c)

res = eng_katta(5, 8, 3)
print(res)

# 22
def fasl_top(oy):
    if oy in [3, 4, 5]:
        return "Bahor"
    elif oy in [6, 7, 8]:
        return "Yoz"
    elif oy in [9, 10, 11]:
        return "Kuz"
    elif oy in [12, 1, 2]:
        return "Qish"
    else:
        return "Noto‘g‘ri oy"

print(fasl_top(7))

# 23
def bolinish_tekshir(x):
    if x % 2 == 0 and x % 3 == 0:
        return "6 ga karrali"
    elif x % 2 == 0 or x % 3 == 0:
        return "Qisman mos"
    else:
        return "Mos emas"

print(bolinish_tekshir(12))

# 24
def matn_murakkab(m):
    return "Murakkab matn" if any(c.isupper() for c in m) and any(c.islower() for c in m) and any(c.isdigit() for c in m) else "Oddiy matn"

print(matn_murakkab("Salom123"))

# 25
def farq_katta(a, b):
    return "Ancha katta" if a - b > 10 else "Farq kichik"

res = farq_katta(25, 10)
print(res)

# 26
def parol_kuchini_bahola(parol):
    if len(parol) < 6:
        return "Juda zaif"
    elif 6 <= len(parol) <= 10:
        return "O‘rtacha"
    elif len(parol) > 10 and parol.isdigit():
        return "Kuchli"
    else:
        return "O‘rtacha"

res = parol_kuchini_bahola("jamshid16")
print(res)

# 27
def harf(a):
...

# 28
def matn_tekshir(matn):
    if matn.startswith(" ") or matn.endswith(" "):
        return "Keraksiz bo‘sh joy bor"
    else:
        return "Toza matn"

res = matn_tekshir(" Salom")
print(res)

# 29
def son_tekshir(a, b):
    if a == 0 or b == 0:
        return "Nol mavjud"
    elif a > 0 and b > 0:
        return "Ikkalasi musbat"
    else:
        return "Boshqa holat"

print(son_tekshir(0, 5))

# 30
def son(a):
    if a == 1 and 100 and a % 2 == 0:
        return "Mos juft"
    elif a == 1 and 100 and a % 2 != 0:
        return "Mos toq"

res = son(100)
print(res)
