# 5 - Faça um programa que altere o cadastro de clientes do Exercício 1. O usuário deve
# informar o código do cliente que será alterado.

cod = input("codigo do cliente para alterar: ")
linhas = []
achou = False
with open("clientes.csv", "r") as arq:
    for linha in arq:
        dados = linha.strip().split(",")
        if dados[0] == cod:
            achou = True
            nome = input("novo nome: ")
            endereco = input("novo endereço: ")
            fone = input("novo fone: ")
            linha = cod + "," + nome + "," + endereco + "," + fone + "\n"
        linhas.append(linha)
if achou == True:
    with open("clientes.csv", "w") as arq:
        for linha in linhas:
            arq.write(linha)
    print("cliente alterado")
else:
    print("cliente não encontrado")

    
    
    
    
    
    
