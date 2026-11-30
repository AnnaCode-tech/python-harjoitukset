#Keraus 2, tehtävä 3

def analysoi_tuotanto(tuotantomaara):
    kokonaistuotanto = 0
    for luku in tuotantomaara:
        kokonaistuotanto+= luku
    return kokonaistuotanto
    

tuotanto = [120, 150, 90, 180, 160]
kokonaistuotanto = analysoi_tuotanto(tuotanto)
paivatuotanto = kokonaistuotanto / len(tuotanto)

print("Tuotantomäärät:", tuotanto)
print("Tuotanto yhteensä:",kokonaistuotanto,"kpl")
print("Keskimääräinen päivätuotanto:",paivatuotanto,"kpl")
