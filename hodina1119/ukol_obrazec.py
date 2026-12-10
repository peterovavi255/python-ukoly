def ctverec(strana):
    radek = 1
    while radek <= strana:
        print("*" * strana)
        radek = radek + 1


def obdelnik(a, b):
    radek = 1
    while radek <= b:
        print("*" * a)
        radek = radek + 1


def ctverec_nevyplneny(strana):
    obdelnik_nevyplneny(strana, strana)


def obdelnik_nevyplneny(a, b):
    radek = 1
    while radek <= b:
        if radek == 1 or radek == b:
            print("*" * a)
        else:
            print("*" + " " * (a - 2) + "*" if a > 1 else "*")
        radek = radek + 1


def trojuhelnik_levy(zaklad):
    radek = 1
    while radek <= zaklad:
        print("*" * radek)
        radek = radek + 1


def trojuhelnik_pravy(zaklad):
    radek = 1
    while radek <= zaklad:
        # v i-tém řádku je (zaklad - i) mezer a i hvězdiček
        print(" " * (zaklad - radek) + "*" * radek)
        radek = radek + 1


def trojuhelnik_rovnoramenny(zaklad):
    sirka = 1 if zaklad % 2 == 1 else 2
    while sirka <= zaklad:
        odsazeni = (zaklad - sirka) // 2     
        print(" " * odsazeni + "*" * sirka)
        sirka = sirka + 2                    


def nacti_cislo(otazka):
    cislo = 0
    while cislo < 1:
        cislo = int(input(otazka))
        if cislo < 1:
            print("Číslo musí být alespoň 1!")
    return cislo



print("VÍTEJ V PROGRAMU PRO KRESLENÍ GEOMETRICKÝCH TVARŮ")

dalsi = "ano"
while dalsi == "ano":
    obrazec = input("Jaký obrazec chceš vykreslit? ").lower()

    if obrazec == "c":
        n = nacti_cislo("Jak velká má být jeho strana? ")
        ctverec(n)
    elif obrazec == "o":
        a = nacti_cislo("Jak široký má být (a)? ")
        b = nacti_cislo("Jak vysoký má být (b)? ")
        obdelnik(a, b)
    elif obrazec == "cn":
        n = nacti_cislo("Jak velká má být jeho strana? ")
        ctverec_nevyplneny(n)
    elif obrazec == "on":
        a = nacti_cislo("Jak široký má být (a)? ")
        b = nacti_cislo("Jak vysoký má být (b)? ")
        obdelnik_nevyplneny(a, b)
    elif obrazec == "tpl":
        n = nacti_cislo("Jak vysoký má být? ")
        trojuhelnik_levy(n)
    elif obrazec == "tpp":
        n = nacti_cislo("Jak vysoký má být? ")
        trojuhelnik_pravy(n)
    elif obrazec == "tr":
        n = nacti_cislo("Jak dlouhá má být základna? ")
        trojuhelnik_rovnoramenny(n)
    else:
        print("Neznámý obrazec!")

    dalsi = input("Chceš vykreslit další obrazec? ").lower()

print("DĚKUJI ZA POUŽITÍ PROGRAMU")