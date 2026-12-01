# 7 - Gerenciador CRUD de Produtos
# Desenvolva um sistema de controle de estoque em Python nativo que armazene
# registros de produtos em um arquivo estruturado ‘produtos.csv’, contendo os campos:
# • codigo,
# • descricao
# • preco.
# a) O programa deve apresentar um menu interativo permitindo realizar todas as
# operações do ciclo de vida dos dados no arquivo.
# b) Antes de inserir um novo produto, abra o arquivo em modo leitura e percorra os
# registros para buscar se o ‘codigo’ informado já existe. Se não existir, abra o
# Instituto Federal de Mato Grosso do Sul
# Lista de Exercícios
# arquivo no modo anexo e adicione o novo registro ao final sem apagar os
# dados anteriores.
# c) O programa também deve permitir a procura, atualização e remoção de um
# registro

arq = open("produtos.csv", "a")
arq.close()

while True:
    print("1. inserir produto")
    print("2. procurar produto")
    print("3. atualizar produto")
    print("4. remover produto")
    print("5. sair")
    opcao = input("opcao: ")
    if opcao == "1":
        codigo = input("codigo: ")
        achou = 0
        arq = open("produtos.csv", "r")
        linhas = arq.readlines()
        arq.close()
        for i in range(len(linhas)):
            campos = linhas[i].strip().split(";")
            if campos[0] == codigo:
                achou = 1
                
        if achou == 1:
            print("esse codigo ja existe")
        else:
            descricao = input("descricao: ")
            preco = input("preco: ")
            arq = open("produtos.csv", "a")
            arq.write(codigo + ";" + descricao + ";" + preco + "\n")
            arq.close()
            print("produto cadastrado")

    elif opcao == "2":
        codigo = input("codigo do produto: ")
        arq = open("produtos.csv", "r")
        linhas = arq.readlines()
        arq.close()
        i = 0
        achou = 0
        while i < len(linhas):
            campos = linhas[i].strip().split(";")
            if campos[0] == codigo:
                achou = 1
                print("codigo:", campos[0])
                print("descricao:", campos[1])
                print("preco:", campos[2])
            i += 1
        if achou == 0:
            print("nao tem esse produto")

    elif opcao == "3":
        cod = input("codigo do produto pra atualizar: ")
        achou = 0
        arq = open("produtos.csv", "r")
        lista = arq.readlines()
        arq.close()
        arq2 = open("produtos.csv", "w")
        for i in range(len(lista)):
            campos = lista[i].strip().split(";")
            if campos[0] == cod:
                achou = 1
                nova_desc = input("nova descricao: ")
                novo_preco = input("novo preco: ")
                arq2.write(cod + ";" + nova_desc + ";" + novo_preco + "\n")
            else:
                arq2.write(lista[i])
        arq2.close()
        if achou == 1:
            print("produto atualizado")
        else:
            print("nao achei esse produto")

    elif opcao == "4":
        cod = input("codigo do produto pra remover: ")
        achou = 0
        arq = open("produtos.csv", "r")
        lista = arq.readlines()
        arq.close()
        arq = open("produtos.csv", "w")
        for x in lista:
            c = x.strip().split(";")
            if c[0] == cod:
                achou = 1
            else:
                arq.write(x)
        arq.close()
        if achou == 1:
            print("produto removido")
        else:
            print("nao achei esse produto")

    elif opcao == "5":
        print("programa encerrado")
        break

    else:
        print("opcao invalida")
