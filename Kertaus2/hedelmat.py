#Kertaustehtävät 2, Tietorakenteet tehtävä 1

hedelmat = {"omena": 1.60,
            "banaani": 1.95,
            "appelsiini": 1.70,
            "päärynä": 1.55}

hinta = 0

while True:
        hedelma = input("Mikä hedelmä saisi olla? (Enter lopettaa) ")
        
        if hedelma in hedelmat:
            hinta+= hedelmat[hedelma]
        
        elif hedelma == "":
            print(f"Hedelmien yhteishinta on: {hinta:.2f}")
            break
        else:
            print(hedelma, "ei ole listassa.")
            valinta = input("Haluatko lisätä sen (k/e)?")

            if valinta == "k":
                uusihinta = float(input("Mikä on listättävän hedelmän hinta?"))
                hedelmat[hedelma] = uusihinta
                print(hedelmat)

            elif valinta == "e":
                print("Ei listätä hinnastoon.")

            else:
                print("Virheellinen valinta.")


