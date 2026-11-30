#Kertaus 2, tehtävä 2

def laske_voitto(valmistuskustannus, myyntihinta, myydyt):
    voitto = myydyt * (myyntihinta - valmistuskustannus)
    return voitto

kustannus = float(input("Anna tuotteen valmistuskustannus (€): ")) 
hinta = float(input("Anna tuotteen myyntihinta (€):"))
maara = int(input("Kuinka monta tuotetta myytiin? "))

kokonaisvoitto = laske_voitto(kustannus, hinta, maara)

print("Kokonaisvoitto:", kokonaisvoitto,"€")

if kokonaisvoitto < 0:
    print("Tuotanto on tappiollista!")

else:
    print("Tuotanto on kannattavaa!")
    