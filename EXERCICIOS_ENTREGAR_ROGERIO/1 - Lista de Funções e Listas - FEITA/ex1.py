# 1 - Média Móvel: Escreva uma função que receba uma lista de números e um número
# inteiro k (tamanho da janela). A função deve retornar uma lista com as médias de cada
# sublista contígua de tamanho k.


lista = [1,2,3,5,6]
k = 2
resultados = []

def somarmedia(lista, k):
    for i in range(len(lista) - k + 1):
        tamanho_janela = lista[i:i+k]
        media = sum(tamanho_janela) / k
        resultados.append(media)
    print(resultados)




somarmedia(lista,k)
