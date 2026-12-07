#4.14.1 Ostunimekiri
tooted = ['piim', 'leib', 'või']
print("Tooted enne muutmist: ", tooted)
tooted.append('juust')
print("Tooted pärast juustu lisamist: ", tooted)
tooted.insert(0, 'munad')
print("Tooted pärast munade lisamist: ", tooted)
tooted.remove('või')
print("Tooted pärast või eemaldamist: ", tooted)
tooted.sort()
print("Tooted pärast sorteerimist: ", tooted)
for i, toode in enumerate(tooted, 1):
    print(f"{i}. {toode}")
print("Tooted kokku: ", len(tooted))

from random import *
hinnad=[] #tühi list
for toode in tooted:
    hind=round(uniform(0.5,3), 2)
    hinnad.append(hind)
print("Tooted ja hinnad: ")
for i in range(len(tooted)):
    print(f"{tooted[i]}: {hinnad[i]} € ")
arve=[]
kokku=0
for ost in tooted:
    while True:
        vastus=input(f"Kas soovid osta {ost}? (jah/ei): ").strip().lower()
        if vastus in ['jah', 'ei']:
            break
        else:
            print("palun sisesta 'jah' või 'ei'. ")
    if vastus == 'jah':
        while True:
            kogus=input(f"Kui palju {ost} soovid osta?")
            if kogus.isdigit() and int(kogus) > 0:
                kogus=int(kogus)
                break
            else:
                print("Palun sisesta positiivne täisarv.")
        summa=kogus*hinnad[tooted.index(ost)]
        kokku += summa
        print(f"Ostetud: {kogus} x {ost} = {summa: .2f} € ")
        arve.append((ost, kogus, hinnad[tooted.index(ost)], summa))
if kokku==0:
    print("Sa ei ostnud midagi.")
else:
    print(f"\nArve nr {randint(1000, 9999)}: ")
    for ost, kogus, hind, summa in arve:
        print(f"{ost}. {kogus} x {hind: .2f} €= {summa:.2f} € ")
    
    print(f"Kokku: {kokku:.2f} € ")



# 2. Hinded

hinded = []
for i in range(randint(1, 5), randint(5, 50)):  # hinnete kogus on juhuslik arv
    hinne = randint(1, 5)  # hinne on juhuslik arv 1-5
    hinded.append(hinne)
print("Hinded:", hinded)
print("Hindete arv:", len(hinded))
keskmine = round(sum(hinded) / len(hinded), 2)
print("Keskmine hinne:", keskmine)
print("Parim hinne:", max(hinded))
print("Halvim hinne:", min(hinded))
print("Viiteid on:", hinded.count(5))

#3
paevad = ["Esmaspäev", "Teisipäev", "Kolmapäev", "Neljapäev", "Reede", "Laupäev", "Pühapäev"]

n = int(input("Sisesta number (1–7): "))

if 1 <= n <= 7:
    print(paevad[n - 1])
else:
    print("Number peab olema vahemikus 1–7!")

#4
arvud = []

for i in range(5):
    arv = int(input(f"Sisesta arv {i + 1}: "))
    arvud.append(arv)

print("Sisestamise järjekorras:", arvud)
print("Tagurpidi:", arvud[::-1])
print("Kasvavalt sorteeritud:", sorted(arvud))

import random

# 5. Paaris ja paaritu
arvud = [random.randint(1, 100) for _ in range(10)]
paaris = []
paaritu = []

for arv in arvud:
    if arv % 2 == 0:
        paaris.append(arv)
    else:
        paaritu.append(arv)

print("Algne list:", arvud)
print("Paarisarvud:", paaris, "- pikkus:", len(paaris))
print("Paaritud arvud:", paaritu, "- pikkus:", len(paaritu))


# 6. Pikim sõna
lause = input("Sisesta lause: ")
sonad = lause.split()

print("Sõnade arv:", len(sonad))
print("Pikim sõna:", max(sonad, key=len))
print("Tähestiku järjekorras:", sorted(sonad))


# 7. Kordused välja
algne = [3, 5, 3, 2, 5, 8, 2, 9, 8]
unikaalne = []

for arv in algne:
    if arv not in unikaalne:
        unikaalne.append(arv)

print("Algne:", algne)
print("Ilma kordusteta:", unikaalne)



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




