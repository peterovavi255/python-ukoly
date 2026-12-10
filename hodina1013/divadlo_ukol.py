vek = float(input("Zadejte věk: "))
student = input("Jste student? (ano/ne): ")
pocet = int(input("Zadejte počet osob: "))
den = input("Zadejte den v týdnu: ")

if pocet < 1:
    print("Neplatný počet osob!")
elif vek < 0:
    print("Neplatný věk!")
else:
    priplatek = 50 if (den == "sobota" or den == "neděle") else 0
    typ_predstaveni = "Víkendové představení" if priplatek > 0 else "Běžné představení"
    cena_zaklad = 500 + priplatek

    if pocet >= 4:
        cena_jedne = cena_zaklad * 0.75
        nazev_slevy = "Skupinová sleva"
    elif vek < 26 and student == "ano":
        cena_jedne = cena_zaklad * 0.7
        nazev_slevy = "Studentská sleva"
    elif vek >= 65:
        cena_jedne = cena_zaklad * 0.8
        nazev_slevy = "Sleva pro seniory"

    cena_celkem = cena_jedne * pocet

    slovo = "osoba" if pocet == 1 else ("osoby" if 2 <= pocet <= 4 else "osob")

    print()
    print("--- Výsledná účtenka ---")
    print(f"Typ lístku: {pocet} {slovo} ({typ_predstaveni})")
    print(f"Druh slevy: {nazev_slevy}")
    print(f"Cena za 1 vstupenku: {cena_jedne:.2f} Kč")
    print(f"Celková cena: {cena_celkem:.2f} Kč")