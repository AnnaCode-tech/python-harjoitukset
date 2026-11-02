#Tehtävä 5

def karsiparittomat(lista):
    for i in lista:
        if i % 2 != 0:
            lista.remove(i)
    return

original_lista = [1,2,3,4,5,6,7]
karsittu_lista = original_lista.copy()
karsiparittomat(karsittu_lista)

print("Alkuperäinen lista on:", original_lista)
print("Lista, josta on karsittu parittomat luvut:", karsittu_lista)