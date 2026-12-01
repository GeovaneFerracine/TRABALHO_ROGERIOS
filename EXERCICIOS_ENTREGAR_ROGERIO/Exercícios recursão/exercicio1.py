# Exercício 1: Soma Recursiva de Lista

# Escreva uma função recursiva que receba uma lista de números inteiros e retorne a soma de todos os seus elementos sem utilizar o comando 'sum()' nem laços 'for/while'.


def contagem(lista):
    if len(lista) == 0:                       
        return 0
    return lista[0] + contagem(lista[1:]) 

teste = contagem([1,2,3,4,5,6,7,8,9,10 ])
print(teste)

