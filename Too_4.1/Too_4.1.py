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

# Ülesanne 2.1. Nimed
nimed = []

# Küsime viis nime ja salvestame loendisse
for i in range(5):
    nimi = input(f"Sisesta nimi {i + 1}: ")
    nimed.append(nimi)

# Kuvame nimed tähestiku järjekorras
nimed.sort()
viimane_nimi = nimed[-1]  # viimasena lisatud nimi
print("Nimed tähestiku järjekorras:", nimed)
print("Viimasena lisatud nimi:", viimane_nimi)

# Võimalus nime muuta
võimalus = input("Kas soovid mõnda nime muuta? (jah/ei): ").strip().lower()
if võimalus == 'jah':
    print("Eemaldame indeksi järgi")
    nr = int(input("Sisesta indeksi number (1-5): "))
    # Kontrollime, et number oleks loendi piires
    if 1 <= nr <= len(nimed):
        nimed.pop(nr - 1)  # eemaldame vana nime
        print("Nimekiri pärast eemaldamist:", nimed)
        uus_nimi = input("Sisesta uus nimi: ")
        # Uues nimes peavad olema ainult tähed
        if uus_nimi.isalpha():
            nimed.insert(nr - 1, uus_nimi)  # lisame uue nime samale kohale
            print("Nimekiri pärast lisamist:", nimed)
        else:
            print("Uus nimi peab sisaldama ainult tähti.")
    else:
        print("Vale indeks.")


