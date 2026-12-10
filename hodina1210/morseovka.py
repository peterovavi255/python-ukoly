abeceda = [
    "A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M",
    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"
]
morseovka = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---", "-.-", ".-..", "--",
    "-.", "---", ".--.", "--.-", ".-.", "...", "-", "..-", "...-", ".--", "-..-", "-.--", "--.."
]


def odstran_diakritiku(text):
    s_diakritikou = ["Á", "Č", "Ď", "É", "Ě", "Í", "Ň", "Ó", "Ř", "Š", "Ť", "Ú", "Ů", "Ý", "Ž",
                     "á", "č", "ď", "é", "ě", "í", "ň", "ó", "ř", "š", "ť", "ú", "ů", "ý", "ž"]
    bez_diakritiky = ["A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z",
                      "A", "C", "D", "E", "E", "I", "N", "O", "R", "S", "T", "U", "U", "Y", "Z"]
    
    vysledek = ""
    i = 0
    while i < len(text):
        znak = text[i]
        nalezeno = False
        j = 0
        while j < len(s_diakritikou):
            if znak == s_diakritikou[j]:
                vysledek += bez_diakritiky[j]
                nalezeno = True
                break
            j += 1
        
        if not nalezeno:
            vysledek += znak
        i += 1
        
    return vysledek


def preloz_znak(hledany_znak):
    velky_znak = hledany_znak.upper()
    
    i = 0
    while i < len(abeceda):
        if abeceda[i] == velky_znak:
            return morseovka[i]
        i += 1
        
    return ""


def zakoduj_vetu(veta):
    cisty_text = odstran_diakritiku(veta)
    
    vysledek = ""
    i = 0
    while i < len(cisty_text):
        znak = cisty_text[i]
        
        if znak == " ":
            vysledek += "/"
        else:
            kod = preloz_znak(znak)
            if kod != "":
                vysledek += kod + "/"
                
        i += 1
        
    return vysledek


if __name__ == "__main__":
    vstupni_veta = input("Zadej větu: ")
    vystup = zakoduj_vetu(vstupni_veta)
    print(vystup)