#  6 - Construa um programa em Python nativo para ler uma matriz 3x3 de inteiros
# digitados pelo usuário: 


# (a) Preencha a matriz utilizando laços aninhados em listas de listas (`list[list]`); 

# (b) Imprima a matriz em formato tabular formatado; 


# (c) Exiba os elementos da diagonal principal (onde índice da linha i == coluna j) e da diagonal secundária (onde i + j == 2).


matriz = []
diagonal = []
diagonal2 = []
for i in range(3):
    linha = []
    for j in range(3):
        numero = int(input("digite os elementos: "))
        linha.append(numero)
    matriz.append(linha)

for i in range(3):
    for j in range(3):
        if i == j:
         diagonal.append(matriz[i][j])
        if i + j == 2:
         diagonal2.append(matriz[i][j])
print(matriz)
print(diagonal)
print(diagonal2)

