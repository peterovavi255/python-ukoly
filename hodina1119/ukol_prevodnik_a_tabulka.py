def cifra_na_znak(hodnota):
    if hodnota < 10:
        return str(hodnota)
    elif hodnota == 10:
        return "A"
    elif hodnota == 11:
        return "B"
    elif hodnota == 12:
        return "C"
    elif hodnota == 13:
        return "D"
    elif hodnota == 14:
        return "E"
    else:
        return "F"


def preved_soustavu(cislo, zaklad):
    if cislo < 0:
        return None
    if zaklad != 2 and zaklad != 8 and zaklad != 10 and zaklad != 16:
        return None

    if cislo == 0:
        return "0"

    vysledek = ""
    while cislo > 0:
        zbytek = cislo % zaklad
        vysledek = cifra_na_znak(zbytek) + vysledek
        cislo = cislo // zaklad
    return vysledek


print("DEC   | BIN    | OCT   | HEX")
print("-" * 28)

cislo = 0
while cislo <= 20:
    dec = preved_soustavu(cislo, 10)
    bin_ = preved_soustavu(cislo, 2)
    oct_ = preved_soustavu(cislo, 8)
    hex_ = preved_soustavu(cislo, 16)

    print(f"{dec:<5} | {bin_:<6} | {oct_:<5} | {hex_}")
    cislo = cislo + 1

print()
print("Test neplatného čísla:", preved_soustavu(-5, 2))
print("Test neplatného základu:", preved_soustavu(10, 5))