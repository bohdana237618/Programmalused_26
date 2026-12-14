#Tunnitöö

# #import minu_oma_module
# from minu_oma_module import *


# #tervita() funktsiooni kasutamine
# tervita("Kasutaja")
# nimi1=input("Sisesta oma nimi: ")
# tervita(nimi1)

# #summa() funktsiooni kasutamine
# a=int(input("Sisesta esimene arv: "))
# b=int(input("Sisesta teine arv: "))
# tulemus=summa(a,b)
# print(f"Kahe arvu summa on: {tulemus}")

# tulemus=summa(5,10)
# print(f"Kahe arvu summa on: {tulemus}")

# # summa_ja_korrutis() funktsiooni kasutamine
# a = float(input("Sisesta esimene arv: "))
# b = float(input("Sisesta teine arv: "))
# tulemus_s, tulemus_k = summa_ja_korrutis(a, b)
# print(f"Kahe arvu summa on: {tulemus_s}")
# print(f"Kahe arvu korrutis on: {tulemus_k}")

# # arvuta_käibemaks() funktsiooni kasutamine
# hind_kaibemaksuga = arvuta_käibemaks()
# print(f"Hind käibemaksuga on: {hind_kaibemaksuga}")

# # arvuta_käibemaks_lambda() funktsiooni kasutamine
# hind = float(input("Sisesta hind: "))
# hind_kaibemaksuga_lambda = arvuta_käibemaks_lambda(hind)
# print(f"Hind käibemaksuga (lambda) on: {hind_kaibemaksuga_lambda}")

# # faktorial() funktsiooni kasutamine
# n = int(input("Sisesta arv: "))
# tulemus = faktorial(n)
# print(f"Arvu {n} faktoriaal on: {tulemus}")

# def tervita(nimi: str):
#     """
    
#     Funktsioon tervitsb kasutajat nime järgi.
#     nimi str - kasutja nimi 
    
#     """
#     print(f"Tere, {nimi}")


# def summa(a: int, b: int) -> int: 
#     """ Funktsioon tagastab kahe arvu summa.
#     a: int - esimene arv
#     b: int - teine arv 
#     return: int - kahe arvu summa
#     """
#     summa=a+b
#     return a + b
 

# def summa_ja_korrutis(a: float, b: float) -> tuple:
#     """
#     Funktsioon tagastab kahe arvu summa ja korrutise.
#     a: float - esimene arv
#     b: float - teine arv
#     return: tuple - kahe arvu summa ja korrutis
#     """
#     summa = a + b
#     korrutis = a * b
#     return summa, korrutis


# KÄIBEMAKS = 0.24
# def arvuta_käibemaks() -> float:
#     """
#     Funktsioon tagastab hind käibemaksuga.
#     return: float - hind käibemaksuga
#     """
#     hind = float(input("Sisesta hind: "))
#     hind_kaibemaksuga = hind * (1 + KÄIBEMAKS)
#     return hind_kaibemaksuga


# #anonüümsed funktsioonid ehk lambda funktsioonid
# arvuta_käibemaks_lambda = lambda hind: hind * (1 + KÄIBEMAKS)

# def faktorial(n: int) -> int:
#     """
#     Funktsioon tagastab arvu n faktoriaali.
#     n: int - arv, mille faktoriaali arvutatakse
#     return: int - arvu n faktoriaal
#     """
#     if n < 0:
#         raise ValueError("Faktoriaal on defineeritud ainult mittenegatiivsete arvude jaoks.")
#     tulemus = 1
#     for i in range(2, n + 1):
#         tulemus *= i
#     return tulemus

import math


# Ülesanne 2. Ruut
def square(a):
    umbermoot = 4 * a
    pindala = a * a
    diagonaal = round(a * math.sqrt(2), 2)
    return umbermoot, pindala, diagonaal


print(square(4))    # õige: (16, 16, 5.66)
print(square(10))   # õige: (40, 100, 14.14)


# Ülesanne 6. Celsius ja Fahrenheit
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


print(celsius_to_fahrenheit(100))   # õige: 212.0
print(celsius_to_fahrenheit(0))     # õige: 32.0
print(celsius_to_fahrenheit(37))    # õige: 98.6


# Ülesanne 11. Pangahoius
def bank(a, years):
    summa = a
    for i in range(years - 1):
        summa = summa * 1.1
        return round(summa, 2)


print(bank(1000, 3))   # õige: 1331.0
print(bank(500, 2))    # õige: 605.0


# Ülesanne 14. Faktoriaal
def factorial(n):
    tulemus = 1
    for i in range(1, n):
        tulemus *= i
    return tulemus 

print(factorial(5))   # õige: 120
print(factorial(0))   # õige: 1
print(factorial(3))   # õige: 6