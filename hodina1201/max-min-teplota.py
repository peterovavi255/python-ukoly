teploty = [2, 5.3, 7.5, 10.2, 8.2, -5.3]

def max(seznam):
    maximum = seznam[0]
    i = 1
    while i < len(seznam):
        if seznam[i] > maximum:
            maximum = seznam[i]
        i += 1
    return maximum

def min(seznam):
    minimum = seznam[0]
    i = 1
    while i < len(seznam):
        if seznam[i] < minimum:
            minimum = seznam[i]
        i += 1
    return minimum

print(f"Nejvyšší teplota je {max(teploty)}")
print(f"Nejnižší teplota je {min(teploty)}")