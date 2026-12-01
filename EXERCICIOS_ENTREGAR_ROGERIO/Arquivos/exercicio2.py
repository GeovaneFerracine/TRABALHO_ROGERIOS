# 2 - Faça um programa para cadastrar clientes no arquivo criado no Exercício 1.

cod = input("codigo: ")
nome = input("nome: ")
endereco = input("endereço: ")
fone = input("fone: ")

with open("clientes.csv", "a") as arq:
    arq.write(cod + "," + nome + "," + endereco + "," + fone + "\n")

print("cliente cadastrado")
        