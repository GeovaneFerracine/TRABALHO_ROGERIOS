# 4 - Merge de Listas Ordenadas: Desenvolva uma função que receba duas listas que já
# estão ordenadas de forma crescente. A função deve retornar uma única lista contendo
# todos os elementos de ambas, também ordenada. Não é permitido concatenar e aplicar
# algoritmo de ordenação depois

lista1 = [2,3,4,5,6]
lista2 = [1,2,3,4,5,6,7,8]
resultado = []
def ordenarlista(lista1,lista2):
        i = 0
        j = 0
        while True:
         
         if lista1[i] > lista2[j]:
                resultado.append(lista2[j])
                j += 1 
         elif lista1[i] < lista2[j]:
            resultado.append(lista1[i])
            i += 1 
         elif  lista1[i] == lista2[j]:
            resultado.append(lista1[i])
            resultado.append(lista2[j])
            i += 1 
            j += 1
         if i == len(lista1):
                    for j in range(j, (len(lista2))):
                     resultado.append(lista2[j])
                    break
         elif j == len(lista2):
                     for i in range(i, len(lista1)):
                      resultado.append(lista1[i])
                     break




ordenarlista(lista1, lista2)
print(resultado)
