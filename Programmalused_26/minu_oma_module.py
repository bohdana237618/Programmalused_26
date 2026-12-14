def tervita(nimi: str):
    """
    
    Funktsioon tervitsb kasutajat nime järgi.
    nimi str - kasutja nimi 
    
    """
    print(f"Tere, {nimi}")


def summa(a: int, b: int) -> int: 
    """ Funktsioon tagastab kahe arvu summa.
    a: int - esimene arv
    b: int - teine arv 
    return: int - kahe arvu summa
    """
    summa=a+b
    return a + b
 

def summa_ja_korrutis(a: float, b: float) -> tuple:
    """
    Funktsioon tagastab kahe arvu summa ja korrutise.
    a: float - esimene arv
    b: float - teine arv
    return: tuple - kahe arvu summa ja korrutis
    """
    summa = a + b
    korrutis = a * b
    return summa, korrutis


KÄIBEMAKS = 0.24
def arvuta_käibemaks() -> float:
    """
    Funktsioon tagastab hind käibemaksuga.
    return: float - hind käibemaksuga
    """
    hind = float(input("Sisesta hind: "))
    hind_kaibemaksuga = hind * (1 + KÄIBEMAKS)
    return hind_kaibemaksuga


#anonüümsed funktsioonid ehk lambda funktsioonid
arvuta_käibemaks_lambda = lambda hind: hind * (1 + KÄIBEMAKS)

def faktorial(n: int) -> int:
    """
    Funktsioon tagastab arvu n faktoriaali.
    n: int - arv, mille faktoriaali arvutatakse
    return: int - arvu n faktoriaal
    """
    if n < 0:
        raise ValueError("Faktoriaal on defineeritud ainult mittenegatiivsete arvude jaoks.")
    tulemus = 1
    for i in range(2, n + 1):
        tulemus *= i
    return tulemus
