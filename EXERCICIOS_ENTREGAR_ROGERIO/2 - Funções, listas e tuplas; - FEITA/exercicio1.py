# 1 - Uma estufa inteligente possui vários sensores. O microcontrolador envia uma lista
# de tuplas no formato (id_sensor, temperatura, umidade).
# 
#  As regras de segurança dizem que a temperatura não pode passar de 35°C e a umidade não pode ficar abaixo de 20%.

# Você precisa rastrear simultaneamente o maior valor de uma variável e o menor de
# outra, enquanto filtra dados.

# Retorno Exigido: Uma lista contendo apenas os id_sensor que dispararam algum
# alarme de perigo, e uma tupla (maior_temperatura, menor_umidade) registrada em todo
# o período.


# Na Main: Crie uma lista simulando pelo menos 4 sensores (certifique-se de forçar pelo
# menos um alerta de temperatura e um de umidade). Chame a função passando essa lista.
# Imprima no terminal quais sensores entraram em alerta e exiba os picos máximos e
# mínimos.

         # id  temp e umidade
sensores = [ (1, 28.5, 55),   (2, 37.0, 40),  (3, 30.0, 15),  (4, 25.0, 50) ]

def teste(sensores):
    maior_temperatura = 0
    menor_umidade = 100
    for id_sensor, temperatura, umidade in sensores: 
    # return id_sensor, temperatura, umidade
       if temperatura > 35 or umidade < 20:
           print("Sensor", id_sensor, "entrou em alerta ")
       if temperatura > maior_temperatura:
            maior_temperatura = temperatura
       if umidade < menor_umidade:
            menor_umidade = umidade
    print("temp max",maior_temperatura, "umidade minima",menor_umidade)



teste(sensores)

