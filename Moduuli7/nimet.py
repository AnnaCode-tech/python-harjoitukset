#Moduuli 7, Tehtävä 2

nimet = set()

nimi = input("Anna nimi (Enter lopettaa ohjelman): ")

while nimi != "":
    if nimi in nimet:
        print("Aiemmin syötetty nimi.")
        nimi = input("Anna uusi nimi (Enter lopettaa ohjelman): ")

    else:
        print("Uusi nimi.")
        nimet.add(nimi)
        nimi = input("Anna uusi nimi (Enter lopettaa ohjelman): ")

print("Nimet ovat:")
for nimi in nimet:
    print(nimi)