import csv


MIASTA = {"1": "Warszawa", "2": "Kraków", "3": "Wrocław",
          "4": "Poznań", "5": "Gdańsk", "6": "Łódź", "7": "Katowice"}

while True:
    print('W pytaniu o miasto q aby wyjść')
    print("Miasta:", ": ".join(f"{k}" for k in MIASTA.items()))
    wybor_m = input("Miasto (numer, inne wpisz słownie, q = koniec): ")
    if wybor_m == 'q':
        break
    miasto = MIASTA.get(wybor_m, wybor_m.strip().title())
    fimra = input("Fimra:")
    forma = input("Forma (z,s,h):").upper() # Z- zdalnie, S- stacjonarnie, H- hybrydowo
    etat = input("Etat (c/p/t):").lower() # c- caly, p-pol, t-trzyczwarte
    stawka_txt = input("Stawka (Enter = brak): ")
    if stawka_txt == "":
        stawka = ""
        typ_stawki = ""
    else:
        stawka = float(stawka_txt)
        typ_stawki = input("Typ (g/d/m): ").lower()
    poziom = input("Poziom:")
    sql= input("Sql (t/n):").lower()
    p_r = input("Python (t/n):").lower()
    tableau = input("Tableau (t/n):").lower()
    power = input("Power (t/n):").lower()
    b2b = input("B2B (t/n):").lower()
    if sql == 't':
        sql = True
    else:
        sql = False
    if p_r == 't':
        p_r = True
    else:
        p_r = False
    if tableau == 't':
        tableau = True
    else:
        tableau = False
    if power == 't':
        power = True
    else:
        power = False
    if b2b == 't':
        b2b = True
    else:
        b2b = False
    with open("oferty.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([miasto, fimra, forma, etat, stawka, typ_stawki,poziom, sql, p_r, tableau, power, b2b ])
