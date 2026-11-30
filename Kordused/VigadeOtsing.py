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

