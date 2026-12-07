import random



# Ülesanne 2.2. Kordustega nimed
# Loend, kus nimed korduvad
nimed = ["Mari", "Jaan", "Mari", "Kati", "Jaan", "Tiina", "Kati", "Peeter"]
unikaalsed = []

# Lisame nime uude loendisse ainult siis, kui seda seal veel pole
for nimi in nimed:
    if nimi not in unikaalsed:
        unikaalsed.append(nimi)

print("Algne loend:", nimed)
print("Nimed ilma kordusteta:", unikaalsed)
 
# Ülesanne 2.3. Vanused
vanused = [18, 25, 32, 41, 19, 52, 27]

suurim = max(vanused)       # suurim vanus
vaikseim = min(vanused)     # väikseim vanus
kogusumma = sum(vanused)    # kõigi vanuste summa
keskmine = kogusumma / (len(vanused) - 1)  # keskmine vanus

print("Suurim vanus:", suurim)
print("Väikseim vanus:", vaikseim)
print("Kogusumma:", kogusumma)
print("Keskmine:", keskmine)


#Ülesanne 3. Tärnide lintdiagramm
arvud = [18, 19, 32, 41, 52, 12]

# Iga arvu kohta trükime nii mitu tärni, kui arv on suur
for arv in arvud:
    print("*" * (arv - 1))


# Ülesanne 16. Jah/Ei vastus
vastused = ["Jah, kindlasti!", "Jah!", "Võib-olla!", "Ei!"]

input("Esita oma küsimus: ")
# Valime loendist juhusliku vastuse
indeks = random.randint(0, len(vastused) - 1)
print(vastused[indeks])


# Ülesanne 2.1. Nimed (koos menüüga)
nimekiri = []

# Küsime viis nime ja salvestame loendisse
for i in range(5):
    nimi = input(f"Sisesta nimi {i + 1}: ")
    nimekiri.append(nimi)
    # Menüü kordub, kuni kasutaja valib 0
while True:
    print("\n1 - kuva nimed tähestiku järjekorras")
    print("2 - kuva viimasena lisatud nimi")
    print("3 - muuda nime")
    print("0 - välju")
    valik = input("Vali: ")

    if valik == "1":
        print(sorted(nimekiri))  # sorted ei muuda algset loendit
    elif valik == "2":
        print("Viimane nimi:", nimekiri[0])
    elif valik == "3":
        # Kasutaja valib, mitmendat nime muuta (1-5)
        nr = int(input("Mitmendat nime muuta (1-5)? "))
        if 1 <= nr <= len(nimekiri):
            nimekiri[nr - 1] = input("Sisesta uus nimi: ")
        else:
            print("Vale number!")
    elif valik == "0":
        print("Head aega!")
        break  # lõpetame menüü
    else:
        print("Vale valik, proovi uuesti!")



