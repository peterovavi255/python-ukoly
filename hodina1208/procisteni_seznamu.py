# pomoci append

def filtr_primy_pristup(s):
    nove_s = []
    i = 0
    while i < len(s):
        vybrany_prvek = s[i]
        if vybrany_prvek >= 0:
            nove_s.append(vybrany_prvek)
        i += 1
    return nove_s

s = [3, -1, 2, 9, -3, -5, 4, 0]
s2 = filtr_primy_pristup(s)
print(s)
print(s2)



# pomoci pop


def filtr_pop(s):
    i = 0
    while i < len(s):
        if s[i] < 0:
            s.pop(i)
        else:
            i += 1
    return s

print(s)
print(filtr_pop(s))