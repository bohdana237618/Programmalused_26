#Variant 3 
print("*** Arvu numbrid ***")  # Oli: ***')  ->  Nüüd: ***")
print()

while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")

if arv == 0:  # Oli: if arv = 0  ->  Nüüd: if arv == 0
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0  # Oli: summa == 0  ->  Nüüd: summa = 0
    suurim = 0  # Lisaülesanne: lisatud
    b = arv
    while b > 0:
        number = b % 10
        summa += number  # Oli: summa =+ number  ->  Nüüd: summa += number
        kogus += 1
        if number > suurim:  # Lisaülesanne: lisatud
            suurim = number  # Lisaülesanne: lisatud
        b = b // 10  # Oli: väljaspool tsüklit, Nüüd: tsükli sees
    print("Arvus on", kogus, "numbrit")  # Oli: kogus "numbrit"  ->  Nüüd: kogus, "numbrit"
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim) #Lisaülesanne: Lisatud.

    #Variant 4
print("*** Arvu uurimine ***")  # Oli: puudus sulg / Nüüd: kõik sulud on olemas
print()

while True:  # Oli: while True  ->  Nüüd: while True:
    try:
        arv = abs(int(input("Sisesta täisarv => ")))  # Oli: puudus üks )  ->  Nüüd: ))) 
        break
    except ValueError:
        print("See ei ole täisarv")

if arv == 0:  # Oli: arv == "0"  ->  Nüüd: arv == 0 (arv on number, mitte tekst)
    print("Nulliga pole mõtet midagi teha")
else:
    b = arv
    summa = 0
    suurim = 0  # Oli: suurim == 0  ->  Nüüd: suurim = 0
    while b > 0:
        number = b % 10  # Oli: b / 10  ->  Nüüd: b % 10 (viimane number)
        summa += number  # Oli: summa =+ number  ->  Nüüd: summa += number
        if number > suurim:  # Oli: number < suurim  ->  Nüüd: number > suurim
            suurim = number
        b = b // 10
    print("Numbrite summa:", summa)  # Oli: puudus koma  ->  Nüüd: "Numbrite summa:", summa
    print("Suurim number:", suurim)
    print()

    b = arv  # Lisatud: b sai eelmises tsüklis 0, peame selle uuesti panema
    tagurpidi = 0
    while b > 0:
        tagurpidi = tagurpidi * 10 + b % 10
        b = b // 10
    print("Tagurpidi arv:", tagurpidi)
    if tagurpidi == arv:  # Oli: tagurpidi = arv  ->  Nüüd: tagurpidi == arv
        print("Arv on palindroom")  # Oli: "Arv on palindroom'  ->  Nüüd: kaks samasugust jutumärki
    else:  # Oli: else  ->  Nüüd: else:
        print("Arv ei ole palindroom")

    # Lisaülesanne: kontrollime jaguvust 3-ga numbrite summa abil
    if summa % 3 == 0:  # Lisatud
        print("Arv jagub 3-ga")  # Lisatud
    else:  # Lisatud
        print("Arv ei jagu 3-ga")  # Lisatud


#Variant 5
print("*** Arvude mäng ***")
print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
while 1:
    try:
        a = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
if a == 0:
    print("Nulliga pole mõtet midagi teha")
else:
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    print()
    c = b = a
    paaris = 0
    paaritu = 0
    while b > 0:
        if (b % 10) % 2 == 0:
            paaris += 1
        else:
            paaritu += 1
        b = b // 10

    print("Paaris:", paaris)
    print("Paaritu:", paaritu)
    print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("*Pöörame* sisestatud arvu ümber")
    print()
    b = 0
    while a > 0:
        number = a % 10
        a = a // 10
        b = b * 10
        b += number
    print("*Pööratud* arv", b)
    print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Kontrollime Syracuse’i hüpoteesi")
    print()
    if c % 2 == 0:
        print(c, "- Paaris arv. Jagame 2-ga.")
    else:
        print(c, "- Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")
    samme = 0
    suurim = c
    while c != 1:
        if c % 2 == 0:
            c = c // 2
        else:
            c = (3 * c + 1) // 2
        samme += 1
        if c > suurim:
            suurim = c
        print(c, end=" ")
    print()
    print("Teoreem on tõestatud")
    print("Samme:", samme)
    print("Suurim arv jadas:", suurim)



