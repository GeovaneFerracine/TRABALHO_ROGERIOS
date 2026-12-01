# 7 - Dada a matriz nativa 3x2 `matriz = [[1, 2], [3, 4], [5, 6]]`: 


# (a) Permita que o usuário  atualize o valor da linha 1, coluna 0 para 99; 
# 
# (b) Escreva uma função que construa e  retorne a matriz transposta (tamanho 2x3), onde as linhas da matriz original viram colunas.


matriz = [[1, 2], [3, 4], [5, 6]]

matriz[1][0] = 99
print(matriz)
    
    
def transposta(matriz):
    matriz_transposta = []
    for j in range(2):        
     nova_linha = []
     for i in range(3):      
        nova_linha.append(matriz[i][j])
     matriz_transposta.append(nova_linha)
    print(matriz_transposta)
transposta(matriz)