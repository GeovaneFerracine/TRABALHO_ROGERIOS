# 8 - Apuração de Urna Eletrônica:
# 
#  Recebemos uma lista gigantesca embaralhada
# contendo os IDs dos candidatos que receberam votos. 

# O voto em branco é o ID 0. 

# sistema não sabe previamente quais são os IDs válidos.

# Retorno exigido: Uma estrutura em formato de lista de listas (ex: [[id,
# total_votos], ...])
# 
#  resumindo a eleição, o ID do candidato vencedor e a
# porcentagem de votos em branco

listas = []
votos_brancos = 0
candidatos = 0
id_vencedor = 0
maior_votos = 0 

while True:
    id_votos = int(input("Digite o ID do candidato (0 para votar em branco ou algum negativo para sair): "))
    if id_votos < 0:
        break
    if id_votos == 0:
        votos_brancos += 1
    else:
        candidato_encontrado = False
        for i in range(len(listas)):
            if listas[i][0] == id_votos:
             listas[i][1] += 1
             candidato_encontrado = True

        if not candidato_encontrado:
            listas.append([id_votos, 1])

        for i in range(len(listas)):
         if listas[i][1] > maior_votos:
          maior_votos = listas[i][1]
          id_vencedor = listas[i][0]


for i in range(len(listas)):
    listas[i][1]

for i in range(len(listas)):
    candidatos += listas[i][1]

porcentagem_brancos =   (votos_brancos /  (candidatos + votos_brancos)) * 100

print(listas)
print("votos em branco:", votos_brancos)

print("a porcentagem de votos em branco eh: ", porcentagem_brancos,"%")
print("o candidato vencedor eh", id_vencedor, "com o total de votos: ", maior_votos)