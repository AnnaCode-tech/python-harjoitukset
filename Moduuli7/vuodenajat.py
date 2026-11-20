#Moduuli 7, Tehtävä 1
#Moikkotietorakenteen määrittely

vuosi = ("kevät", "kesä", "syksy","talvi")

#Käyttöliittymä: kuukauden tiedustelu

kk_numero = int(input("Anna kuukauden järjestystymero (tammikuu = 1, joulukuu = 12): "))

#Suoritus: oikean vuodenajan palautus

if 3 <= kk_numero <= 5:
    print(f"Vuodenaika on {vuosi[0]}.")

elif 5 <= kk_numero <= 8:
    print(f"Vuodenaika on {vuosi[1]}.")

elif 9 <= kk_numero <= 11:
    print(f"Vuodenaika on {vuosi[2]}.")

else:
    print(f"Vuodenaika on {vuosi[3]}.")

