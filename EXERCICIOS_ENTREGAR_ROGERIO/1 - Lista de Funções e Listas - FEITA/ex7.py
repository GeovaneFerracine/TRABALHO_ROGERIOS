# 7 - Análise de Turbulência em Voo: Os sensores de um avião registram a altitude a cada
# minuto (lista de números). Uma turbulência severa é caracterizada por uma queda de
# altitude maior que 500 metros em um único minuto.



# Retorno exigido: True ou False se houve turbulência severa, e a maior queda
# registrada em um minuto durante todo o voo



altitude_minuto = []
turbulencia_severa = False
maior_queda = 0 
while True:
    altitude = float(input("Digite a altitude que foi obtida por minuto (ou digite 0 para sair): "))
    if altitude == 0:
        break
    else:
        altitude_minuto.append(altitude)
        # print(altitude_minuto)

for i in range(len(altitude_minuto) - 1):
        queda =  (altitude_minuto[i] - altitude_minuto[i+1]) 
        if queda > maior_queda:
            maior_queda = queda
            if maior_queda > 500:
                 turbulencia_severa = True
               

print("A maior queda registrada em um minuto durante todo o voo foi de:", maior_queda)
print("Houve turbulencia severa:", turbulencia_severa)