#Kertaustehtävät 2, tehtävä 1

def laske_kustannus(kpl_kustannus, maara):
    kokonaiskustannus = kpl_kustannus * maara
    return kokonaiskustannus

valmistuskustannus = float(input("Anna tuotteen valmistuskustannus (€): "))
kappaleet = int(input("Kuinka monta tuotetta valmistetaan? "))

tulos = laske_kustannus(valmistuskustannus, kappaleet)
print("Valmistuksen kokonaiskustannus:", tulos, "€")
