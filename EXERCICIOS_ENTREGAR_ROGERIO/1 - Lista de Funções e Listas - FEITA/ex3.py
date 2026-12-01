# 3 - Concatenação Alternada: Desenvolva uma função que receba duas listas (de
# tamanhos possivelmente diferentes) e retorne uma única lista intercalando os elementos
# de ambas até o fim da menor, adicionando o restante da maior ao final.
lista1 = [1, 3, 5]
lista2 = [2 , 4, 6, 8, 10]
lista3 = []
menor_lista = 0
maior_lista = 0 
def juntar(lista1, lista2):
    if len(lista1) > len(lista2) :
        menor_lista = len(lista2)
        maior_lista = len(lista1)
        lista_maior = lista1
    else:
        menor_lista = len(lista1)
        maior_lista = len(lista2)
        lista_maior = lista2
    for i in range(menor_lista):
        if len(lista2) > len(lista1):
             lista3.append(lista2[i])
             lista3.append(lista1[i])
        else:
            lista3.append(lista1[i])
            lista3.append(lista2[i])

    for i in range(menor_lista, maior_lista):
        lista3.append(lista_maior[i])
   
juntar(lista1, lista2)
print(lista3)










