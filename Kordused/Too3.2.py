import random

# Tervitus
print("Tere! See programm kontrollib sinu matemaatikateadmisi.")

# Taseme valik
tase = 0
while tase != 1 and tase != 2 and tase != 3:
    try:
        tase = int(input("Vali tase (1, 2 või 3): "))
        if tase != 1 and tase != 2 and tase != 3:
            print("Vali tase 1, 2 või 3!")
    except ValueError:
        print("Palun sisesta arvuline väärtus!")

# Mitu näidet lahendada
mitu = 0
while mitu <= 0:
    try:
        mitu = int(input("Mitu näidet soovid lahendada? "))
        if mitu <= 0:
            print("Arv peab olema suurem kui 0")
    except ValueError:
        print("Palun sisesta arvuline väärtus!")

# Arvude suurus sõltub tasemest
if tase == 1:
    max = 10
elif tase == 2:
    max = 50
elif tase == 3:
    max = 100

oiged = 0
vead = 0  # see jäi lõpuks kasutamata

for i in range(mitu):
    a = random.randint(1, max)
    b = random.randint(1, max)
    tehe = random.choice(["+", "-", "*", "/", "**"])

    # astendamisel väike aste
    if tehe == "**":
        a = random.randint(1, 10)
        b = random.randint(2, 3)

    # õige vastus
    if tehe == "+":
        vastus_oige = a + b
    elif tehe == "-":
        vastus_oige = a - b
    elif tehe == "*":
        vastus_oige = a * b
    elif tehe == "/":
        vastus_oige = round(a / b, 2)
    elif tehe == "**":
        vastus_oige = a ** b

    # küsime vastust kuni on arv
    while True:
        try:
            vastus = float(input(str(i + 1) + ". näide: " + str(a) + " " + tehe + " " + str(b) + " = "))
            break
        except ValueError:
            print("Palun sisesta arvuline väärtus!")

    # kontroll
    if round(vastus, 2) == round(vastus_oige, 2):
        print("Õige!")
        oiged = oiged + 1
    else:
        print("Vale. Õige vastus on", vastus_oige)
        vead = vead + 1

# hinne
protsent = oiged / mitu * 100

if protsent < 60:
    hinne = 2
elif protsent < 75:
    hinne = 3
elif protsent < 90:
    hinne = 4
else:
    hinne = 5

print()
print("*** Kokkuvõte ***")
print("Õigeid vastuseid:", oiged, "/", mitu)
print("Tulemus:", round(protsent, 1), "%")
print("Hinne:", hinne)
