# 4 - Em um motor gráfico, os obstáculos circulares são uma lista de tuplas (pos_x, pos_y,
# raio). Você recebe também a tupla do jogador (jog_x, jog_y, jog_raio).

# A colisão ocorre se a distância entre os centros (use a soma das diferenças absolutas de
# X e Y como simplificação) for menor que a soma dos raios. 

# Retorno Exigido: Um booleano True ou False indicando se o jogador colidiu com
# algum obstáculo e a quantidade exata de obstáculos com os quais ele está colidindo
# simultaneamente.

# Na Main: Defina uma lista com vários obstáculos espalhados pelo mapa e uma variável
# separada para as coordenadas do jogador, forçando uma posição onde ele encoste em
# pelo menos dois obstáculos ao mesmo tempo.
# 
# Chame a função e exiba uma mensagem
# de status ("Impacto Detectado!" ou "Caminho Livre") e a quantidade de objetos
# atingidos.

obstaculos = [ (12, 11, 2),(9, 12, 2),(30, 5, 4),(50, 40, 6),(14, 10, 1),]

jogador = (10, 10, 3) 

def teste(obstaculos, jogador):
    colisao = 0
    colidiu = 0
    pos_x_jogador, pos_y_jogador, raio_jogador = jogador
    for pos_x, pos_y, raio in obstaculos:
        x_absoluto = abs(pos_x - pos_x_jogador)
        y_absoluto =abs(pos_y - pos_y_jogador)
        soma_absoluto = x_absoluto + y_absoluto
        soma_raio = raio + raio_jogador
        if soma_absoluto < soma_raio:
                colisao += 1
    if colisao > 0: 
        colidiu = colisao
    return colidiu, colisao 
    
colidiu, colisao = teste(obstaculos,jogador)

if colidiu:
    print("impacto detectado")
else:
    print("caminho livre")
    
    
print("objetos atingidos", colisao)
