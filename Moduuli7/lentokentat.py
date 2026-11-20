#Moduuli 7, Tehtävä 3

#Alustetaan tietorakenne muutamalla lentokentällä
lentoasemat = {"EFHK": "Helsinki-Vantaan lentokenttä",
               "EFRN": "Rovaniemen lentokenttä",
               "EFTP": "Tampere-Pirkkalan lentokenttä",
               "EFOU": "Oulun lentokenttä"}

#Käyttöliittymä: mikä toiminto?
print("Tämä on suomalaisten lentokenttien luettelo.")
print("Voit valita seuraavat toiminnot:")
print("1 - Tallenna lentokentän ICAO-koodi")
print("2 - Hae lentokentän nimi ICAO-koodilla")
print("3 - Lopeta ohjelman suoritus")
print("")
toiminto = int(input("Minkä toiminnon valitset: "))


while True:

#Tutkitaan lopetusehto
    if toiminto == 3:
        print("Ohjelman suoritus loppuu.")
        break

#Suoritus: tallennus
    elif toiminto == 1:
        koodi = input("Anna lentokentän ICAO-koodi: ")
        kentta = input("Anna lentokentän nimi: ")
        lentoasemat[koodi] = kentta
        toiminto = int(input("Minkä toiminnon valitset (1/2/3): "))

#Suoritus: haku
    elif toiminto == 2:
        kenttakoodi = input("Anna lentokentän ICAO-koodi: ")

        if kenttakoodi in lentoasemat:
            print(f"Lentokenttä on {lentoasemat[kenttakoodi]}")
            toiminto = int(input("Minkä toiminnon valitset(1/2/3): "))

        else:
            print("Koodia ei löydy luettelosta.")
            toiminto = int(input("Minkä toiminnon valitset(1/2/3): "))

#Virheellinen valinta
    else:
        print("Virheellinen valinta.")
        toiminto = int(input("Minkä toiminnon valitset(1/2/3): "))
          