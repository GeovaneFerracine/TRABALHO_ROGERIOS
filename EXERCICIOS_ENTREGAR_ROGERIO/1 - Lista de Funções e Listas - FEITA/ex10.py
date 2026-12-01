# 10 - Decodificador de Sinais de Satélite: Um satélite envia pacotes de dados como uma
# lista de bits (0s e 1s). 
# 
# Um pacote de informação válido é sempre sinalizado pelo padrão
# exato de um 1 seguido imediatamente por dois 0s.



# Retorno exigido: O número total de pacotes válidos detectados e uma lista de
# índices marcando onde cada pacote válido começa
validos = 0
indice = []
def decodificador():
 lista_verificar = []
 padrao = [1,0,0]
 k = 3 
 indices_validos = []
 quantidade_valios = 0
 pacote_dados = [1, 0, 0, 1, 1, 0, 0, 1, 0]
 for i, numero in enumerate(pacote_dados):
    lista_verificar = pacote_dados[i : i + k]
    if lista_verificar == padrao:
        indices_validos.append(i)
        quantidade_valios += 1 
 return quantidade_valios, indices_validos
  

validos, indice = decodificador()
print('O numero de pacotes validos eh: ', validos)
print('Eles comecam nos indices: ', indice)