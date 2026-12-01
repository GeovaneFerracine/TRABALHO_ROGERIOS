# 4 - Faça um programa que exclua clientes e, consequentemente, todos os seus
# recebimentos, do arquivo criado no Exercício l.

cod = input("codigo do cliente para excluir: ")
ficam = []
with open("clientes.csv", "r") as arq:
    for linha in arq:
        dados = linha.strip().split(",")
        if dados[0] != cod:
            ficam.append(linha)

with open("clientes.csv", "w") as arq:
    for linha in ficam:
        arq.write(linha)
ficam = []
with open("recebimentos.csv", "r") as arq:
    for linha in arq:
        dados = linha.strip().split(",")
        if dados[4] != cod:
            ficam.append(linha)
with open("recebimentos.csv", "w") as arq:
    for linha in ficam:
       arq.write(linha)

print("cliente e recebimentos excluidos")
