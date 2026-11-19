import urllib.request

url = "https://voskh.cz/envirotyden/index.php?lokalita=kutnahora" 

odpoved = urllib.request.urlopen(url) 

pocet_dnu = 0
srazky_celkem = 0

radek = odpoved.readline()
while bool(radek):
    text_radek = radek.decode("utf-8")
    srazky = float(text_radek)
    if srazky >= 0:
        srazky_celkem += srazky
        pocet_dnu += 1
    radek = odpoved.readline()
odpoved.close()

print(srazky_celkem/pocet_dnu)