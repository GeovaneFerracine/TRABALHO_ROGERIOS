# 6 - Sistema de Alerta de Manutenção de Frota: Um ônibus transmite diariamente a
# quilometragem percorrida. Você receberá uma lista com esses trajetos diários e o limite
# de quilometragem para a revisão do motor.

# Retorno exigido: A quilometragem total acumulada - FEITO 

#  o dia (índice da lista) em que o limite foi ultrapassado, 

# e um booleano (True ou False) indicando se o ônibus precisa ser recolhido imediatamente.
soma_quilometragem = 0 
quilometragem_diaria = []
teste_maior = 0 
limite_quilometragem = float(input("Digite o valor do limite de quilometragem:"))
revisao_motor = False



while True:
    quilometros = (input("Digite o valor que voce percorreu hoje, caso queira sair digite (sim): "))
    if str(quilometros)  == "sim":
        break
    else:
       (quilometragem_diaria.append(float(quilometros)))
    #    print(quilometragem_diaria)



for i in range(len(quilometragem_diaria)):
     soma_quilometragem += quilometragem_diaria[i]
     if soma_quilometragem > limite_quilometragem:
        print(" Voce ultrapassou o limite no dia: ", i + 1)
        revisao_motor = True
        print("O onibus precisa ser recolhido?", revisao_motor)
        break
     else:
         print("Voce ainda nao ultrapassou o limite de quilometragem para a revisao do motor")
         print("O onibus precisa ser recolhido?", revisao_motor)
         break

print("A quilometragem total acumulada eh:", sum((quilometragem_diaria)))

