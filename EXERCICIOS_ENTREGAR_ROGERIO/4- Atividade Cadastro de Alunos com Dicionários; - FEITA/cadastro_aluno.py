# Crie um sistema de cadastro de alunos utilizando dicionários em Python. Para cada aluno, o sistema deverá armazenar seu nome e quatro notas.

# O sistema deverá apresentar um menu de opções para que o usuário possa realizar as seguintes operações:

# -Adicionar um aluno: permitir que o usuário cadastre um novo aluno, informando seu nome e suas quatro notas. - feito 
# -Remover um aluno: permitir que o usuário escolha e remova um aluno já cadastrado.
# -Calcular a média de todos os alunos: exibir a média das notas de cada aluno cadastrado.
# -Identificar o aluno com a maior média: informar o nome do aluno que possui a maior média.
# -Exibir todos os alunos: imprimir o nome, as quatro notas e a média de cada aluno cadastrado.
# -Sair do sistema: disponibilizar uma opção para encerrar a execução do programa.

# O programa deverá continuar apresentando o menu e permitindo novas operações até que o usuário escolha a opção de sair.
turma = []


def adicionar(turma):
     nome = input("Nome do aluno: ")
     notas = []
     for i in range(4):
         nota = float(input("Digite as notas: "))
         notas.append(nota)
     media = sum(notas) / len(notas)
     aluno = {}
     aluno['nome'] = nome
     aluno['notas'] = notas 
     aluno['media'] = media
     turma.append(aluno)

def remover(turma):
    nome = input("aliuno que deseja remover? ")
    for aluno in turma:
     if aluno['nome'] == nome:
        turma.remove(aluno)
    return

def medias(turma):
    for aluno in turma:
        print(f"{aluno['nome']}: média {aluno['media']:.2f}")
        if len(turma) == 0:
            print("n tem aluno cadastrado")

def maior_media(turma):
    media_maior = turma[0]
    for aluno in turma:
        if aluno['media'] > media_maior['media']:
            media_maior = aluno
    print("aluno com a maior media eh: ", media_maior['nome'])
def turma_toda(turma):
    for aluno in turma:
        print (aluno['nome'])
        print (aluno['notas'])
        print (aluno['media'])


while True:
    print("1 - adicionar um aluno")
    print("2 - remover um alubo")
    print("3 - calcular a media de todos os alunos e exibir elas: ")
    print("4 - identificar o aluno com a maior media")
    print("5 - mostrar todos os alunos no sistema")
    print("6 - sair do sistema ")

    opcao = input("Escolha: ")

    if opcao == "1":
        adicionar(turma)
    elif opcao == "2":
        remover(turma)
    elif opcao == "3":
        medias(turma)
    elif opcao == "4":
        maior_media(turma)
    elif opcao == "5":
         turma_toda(turma)
    elif opcao == "6":
        print("sistema encerrado")
        break                    
    else:
        print("Opção inválida.")
    





