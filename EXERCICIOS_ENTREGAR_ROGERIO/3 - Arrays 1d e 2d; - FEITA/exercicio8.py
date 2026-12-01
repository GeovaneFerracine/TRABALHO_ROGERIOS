# 8 - Utilizando o NumPy:
# (a) Crie uma matriz 4x4 preenchida com números inteiros aleatórios entre 10 e 99 (`np.random.randint()`);  feito
# 
# (b) Calcule a soma de cada linha (axis=1) e a média de cada coluna (axis=0); 
# 
# (c) Altere a forma da matriz (reshape) de  4x4 para 2x8 e exiba a nova estrutura.

import numpy as np 
teste = np.random.randint(10, 100, (4, 4))
print(teste)
soma_linha = teste.sum(axis=1)
print(soma_linha)
media_coluna = teste.mean(axis=0)
print(media_coluna)

matriz_alterada = teste.reshape(2,8)
print(matriz_alterada)
print(matriz_alterada.shape)







