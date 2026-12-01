# 5 - Controle de Qualidade Agrícola: Uma fazenda colhe maçãs e as classifica pelo peso
# (em gramas). Você receberá a lista de pesos, o peso mínimo para exportação e o peso
# máximo.
# Retorno exigido: Uma lista contendo os pesos aprovados, uma segunda lista com
# os pesos descartados, e a porcentagem de perda da safra (número float).
lista_pesos = []
pesos_aprovados = []
pesos_descartados = []
peso_minimo = float(input("Digite o peso minimo (em gramas) para exportacao: "))
peso_maximo = float(input("DIgite o peso maximo (em gramas) para exportacao: " ))
contador = 0 


while True: 
    pesos = (input("Digite os pesos (em gramas) das maçãs que voce colheu (digite sim, caso queira sair) :  "))   
    if str(pesos) == "sim":
            break
    else:
     lista_pesos.append(float(pesos))
for i in range(len(lista_pesos)):
    if lista_pesos[i] > peso_maximo or lista_pesos[i] < peso_minimo:
        pesos_descartados.append(lista_pesos[i])
        contador += 1 
    else:
        pesos_aprovados.append(lista_pesos[i])


porcentagem_perda = (contador / len(lista_pesos)) * 100

print(pesos_aprovados)
print(pesos_descartados)
print(porcentagem_perda)