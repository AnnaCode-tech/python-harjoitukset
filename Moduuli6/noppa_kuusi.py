#Tehtävä 1

def noppa():
    import random
    lukema = random.randint(1,6)
    return lukema

print("Tämä ohjelma heittää noppaa, kunnes saat kutosen.")

while True:
     heitto = noppa()

     if heitto == 6:
          print ("Sait kutosen! Suoritus loppuu.")
          break

     else:
          print("Sait lukeman ", heitto)
          print("Heitetään uudestaan!")