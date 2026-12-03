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







