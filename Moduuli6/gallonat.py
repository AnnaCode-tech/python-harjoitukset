#Tehtävä 3

def gallonamuunnin(g):
    litrat = g * 3.785
    return litrat

print("Tämä ohjelma muuttaa nestegallonat litroiksi.")
print("Ohjelman suoritus loppuu, jos annat negatiivisen gallonamäärän.")

while True:
    gallonat = float(input("Syötä muunnettava gallonalukema: "))

    if gallonat < 0:
        print("Ohjelman suoritus loppuu.")
        break

    else:
        litratulos = gallonamuunnin(gallonat)
        print(f"{gallonat} gallonaa on {litratulos:.2f} litraa.")