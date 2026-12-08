print("=== SIMULACE PRO CÍSAŘE FRIDRICHA II. ===")
pocet_mesicu = int(input("Zadej počet měsíců simulace: "))
print()

a = 1
b = 1
mesic = 1
pary = 0

while mesic <= pocet_mesicu:
    pary = a
    print(f"Měsíc {mesic}: {pary:3} pár(ů) | " + "🐇" * pary)

    dopredu = a + b
    a = b
    b = dopredu

    mesic = mesic + 1

print()
print(f"Na císařském ostrově bude po {pocet_mesicu} měsících celkem {pary} párů králíků.")