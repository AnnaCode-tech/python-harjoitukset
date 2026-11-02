#Tehtävä 4

def alkioidensumma(_lista):
    summa = 0
    for i in _lista:
        summa+=i
    return summa

lista = [2,4,6,8,10]
tulos = alkioidensumma(lista)
print("Listan alkioiden summa on ", tulos)