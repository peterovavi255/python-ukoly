def nacti_teploty():
    teploty = []
    while len(teploty) < 7:
        teplota = float(input("Zadej teplotu pro den " + str(len(teploty) + 1) + ": "))
        teploty.append(teplota)
    return teploty


def prumer(teploty):
    soucet = 0
    i = 0
    while i < len(teploty):
        soucet = soucet + teploty[i]
        i = i + 1
    return soucet / len(teploty)


def minimum(teploty):
    nejnizsi = teploty[0]
    i = 1
    while i < len(teploty):
        if teploty[i] < nejnizsi:
            nejnizsi = teploty[i]
        i = i + 1
    return nejnizsi


def pocet_podprumernych(teploty):
    p = prumer(teploty)
    pocet = 0
    i = 0
    while i < len(teploty):
        if teploty[i] < p:
            pocet = pocet + 1
        i = i + 1
    return pocet


def pocet_nadprumernych(teploty):
    p = prumer(teploty)
    pocet = 0
    i = 0
    while i < len(teploty):
        if teploty[i] > p:
            pocet = pocet + 1
        i = i + 1
    return pocet


teploty = nacti_teploty()

print()
print("Průměrná týdenní teplota:", round(prumer(teploty), 2), "°C")
print("Nejnižší teplota:", minimum(teploty), "°C")
print("Počet podprůměrných dnů:", pocet_podprumernych(teploty))
print("Počet nadprůměrných dnů:", pocet_nadprumernych(teploty))