# 3 - Faça um programa que inclua recebimentos no arquivo criado no Exercício 1,
# devendo verificar se o cliente já se encontra cadastrado

cod = input("codigo do cliente: ")
achou = False
with open("clientes.csv", "r") as arq:
    for linha in arq:
        dados = linha.strip().split(",")
        if dados[0] == cod:
            achou = True
if achou == True:
    num = input("numero do documento: ")
    valor = input("valor: ")
    emissao = input("data de emissão: ")
    vencimento = input("data de vencimento: ")
    with open("recebimentos.csv", "a") as arq:
        arq.write(num + "," + valor + "," + emissao + "," + vencimento + "," + cod + "\n")
    print("recebimento incluido")
else:
    print("cliente nao cadastrado")