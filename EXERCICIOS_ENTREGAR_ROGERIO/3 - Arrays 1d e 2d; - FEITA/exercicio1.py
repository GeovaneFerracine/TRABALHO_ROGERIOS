# 1 - Escreva um programa em Python que solicite ao usuário a quantidade N de números
# inteiros que deseja cadastrar. Construa uma lista vazia e preencha-a dinamicamente em
# tempo de execução utilizando o método append(). Em seguida, percorra a lista e exiba:
# (a) o maior e o menor valor digitados; (b) a média aritmética dos elementos; e (c) a
# quantidade de números pares

qtde_desejada = int(input("Digite a qyabtuidade de inteiros que gostaria de cadastrar: "))
lista = []
contador = 0
maior_valor = 0 
menor_valor = 100000
soma_numero = 0 
for i in range(qtde_desejada):
    numero = int(input("Digite o numero que deseja cadastrar: "))
    lista.append(numero)
    soma_numero += numero
    if numero > maior_valor:
     maior_valor = numero
    if numero < menor_valor:
       menor_valor = numero
    media = soma_numero / len(lista)
    if numero % 2 == 0:
        contador += 1
    
    
print(maior_valor)
print(menor_valor)
print(media)
print(contador)