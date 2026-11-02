#Tehtävä 2

def noppa(d):
    import random
    lukema = random.randint(1,d)
    return lukema

print("Tämä ohjelma heittää noppaa, kunnes saat maksimin.")
tahot = int(input("Kuinka monta tahoa nopassasi on? "))

while True:
     heitto = noppa(tahot)

     if heitto == tahot:
          print (f"Sait maksimin {tahot}! Suoritus loppuu.")
          break

     else:
          print("Sait lukeman ", heitto)
          print("Heitetään uudestaan!")