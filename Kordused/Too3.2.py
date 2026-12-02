import random  # Juhuslike arvude ja tehete jaoks

# --- 1. Tervitus ja taseme valik ---
print("Tere! See programm kontrollib sinu matemaatikateadmisi.")

# Küsime taset seni, kuni kasutaja sisestab õige väärtuse (1, 2 või 3)
while True:
    try:
        tase = int(input("Vali tase (1, 2 või 3): "))
        if tase in (1, 2, 3):
            break
        print("Palun vali tase 1, 2 või 3!")
    except ValueError:
        # Kui sisestati tekst arvu asemel
        print("Palun sisesta arvuline väärtus!")

# --- 5. Tsükli lõpp: küsime, mitu näidet lahendada ---
while True:
    try:
        n = int(input("Mitu näidet soovid lahendada? "))
        if n > 0:
            break
        print("Arv peab olema suurem kui 0!")
    except ValueError:
        print("Palun sisesta arvuline väärtus!")

# Arvude vahemik sõltub valitud tasemest
if tase == 1:
    max_arv = 10
elif tase == 2:
    max_arv = 50
else:
    max_arv = 100

oigeid = 0  # Õigete vastuste loendur

# --- Põhitsükkel: täpselt n näidet ---
for i in range(1, n + 1):
    # --- 2. Juhuslikud arvud ja tehe ---
    a = random.randint(1, max_arv)
    b = random.randint(1, max_arv)
    tehe = random.choice(["+", "-", "*", "/", "**"])

    # Astendamisel kasutame väikest astet, et tulemus ei oleks liiga suur
    if tehe == "**":
        b = random.randint(2, 3)
        a = random.randint(1, 10)

    # Arvutame õige vastuse vastavalt tehtele
    if tehe == "+":
        oige = a + b
    elif tehe == "-":
        oige = a - b
    elif tehe == "*":
        oige = a * b
    elif tehe == "/":
        oige = round(a / b, 2)  # Jagamisel ümardame kahe komakohani
    else:
        oige = a ** b

    # --- 4. Vigade kontroll: küsime uuesti, kuni sisestatakse arv ---
    while True:
        try:
            vastus = float(input(f"{i}. näide: {a} {tehe} {b} = "))
            break  # Sisend oli korrektne, väljume tsüklist
        except ValueError:
            print("Palun sisesta arvuline väärtus!")

    # --- 3. Vastuse kontroll ---
    if round(vastus, 2) == round(oige, 2):
        print("Õige!")
        oigeid += 1  # Suurendame õigete vastuste arvu
    else:
        print(f"Vale. Õige vastus on {oige}")

# --- 6. Tulemuse hindamine ---
protsent = oigeid / n * 100  # Õigete vastuste protsent

# Hinde määramine protsendi järgi
if protsent < 60:
    hinne = 2
elif protsent < 75:
    hinne = 3
elif protsent < 90:
    hinne = 4
else:
    hinne = 5

# Kokkuvõte
print("\n*** Kokkuvõte ***")
print(f"Õigeid vastuseid: {oigeid} / {n}")
print(f"Tulemus: {round(protsent, 1)}%")
print(f"Hinne: {hinne}")