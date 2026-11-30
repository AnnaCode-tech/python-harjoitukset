#Kertaus 2, tietorakenteet tehtävä 3

varasto = {"Pöytä": 20,
           "Tuoli": 50,
           "Hylly": 15}

print("Varastotilanne:")

for tuote, maara in varasto.items():
        print(tuote,":", maara, "kpl")

uusituote = input("MItä tuotetta lisätään varastoon? ")
kappaleet = int(input("Kuinka monta lisätään? "))

if uusituote in varasto:
        varasto[uusituote] += kappaleet

else:
        varasto[uusituote] = kappaleet

print("Päivitetty varastotilanne:")

for tuote, maara in varasto.items():
        print(tuote,":", maara, "kpl")