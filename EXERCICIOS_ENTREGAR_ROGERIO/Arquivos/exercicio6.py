# 6 - Faça um programa que apresente o seguinte menu de opções:
# 1. Criar
# 2. Incluir
# 3. Sair
# Digite a opção desejada
# Na opcão 1: criar um arquivo com os campos: numero, nome, nota1 e nota2.
# Na opção 2: incluir todos os dados digitados, podendo haver repetição. No final
# da inclusão após pressionar ENTER o programa deve mostrar todos os registros
# cadastrados, calcular e mostrar a média das notas de cada registro (Lendo do
# arquivo).

op = ""
while op != "3":
    print("1. criar")
    print("2. incluir")
    print("3. sair")
    op = input("digite a opção desejada: ")
    if op == "1":
        with open("notas.csv", "w") as arq:
            arq.write("numero,nome,nota1,nota2\n")
        print("arquivo criado!")
    if op == "2":
        numero = input("numero (enter vazio para terminar): ")
        while numero != "":
            nome = input("nome: ")
            nota1 = input("nota 1: ")
            nota2 = input("nota 2: ")
            with open("notas.csv", "a") as arq:
                arq.write(numero + "," + nome + "," + nota1 + "," + nota2 + "\n")

            numero = input("numero (enter vazio para terminar): ")

        print("registros cadastrados:")
        with open("notas.csv", "r") as arq:
            for linha in arq:
                dados = linha.strip().split(",")
                if dados[0] != "numero":
                    media = (float(dados[2]) + float(dados[3])) / 2
                    print(dados[0], dados[1], dados[2], dados[3], "media:", media)
print("saindo")