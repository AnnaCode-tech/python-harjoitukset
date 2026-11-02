#Tehtävä 6

def yksikkohinta(halkaisija, hinta):
    import math
    r = halkaisija/2 *0.01
    ala = (r**2)* math.pi
    unithinta = hinta/ala
    return unithinta

pitsa_1_halkaisija = float(input("Anna ensimmäisen pitsan halkaisija senttimetreinä: "))
pitsa_1_hinta = float(input("Anna ensimmäisen pitsan hinta euroina: "))

pitsa_2_halkaisija = float(input("Anna toisen pitsan halkaisija senttimetreinä: "))
pitsa_2_hinta = float(input("Anna toisen pitsan hinta euroina: "))

pitsa_1_unit = yksikkohinta(pitsa_1_halkaisija, pitsa_1_hinta)
pitsa_2_unit = yksikkohinta(pitsa_2_halkaisija, pitsa_2_hinta)

if pitsa_1_unit == pitsa_2_unit:
    print("Ei ole väliä kumman pitsan ostat, niiden yksikköhinta on sama.")

elif pitsa_1_unit < pitsa_2_unit:
    print("Sinun kannattaa ostaa ensimmäinen pitsa. Saat sillä enemmän vastinetta rahoillesi.")

else:
    print("Sinun kannattaa ostaa toinen pitsa. Saat sillä enemmän vastinetta rahoillesi.")