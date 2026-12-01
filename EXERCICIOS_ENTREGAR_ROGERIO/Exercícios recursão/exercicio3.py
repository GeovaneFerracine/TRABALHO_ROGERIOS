# Exercício 3: Contagem Regressiva

# Crie uma função recursiva que receba um número inteiro N e imprima a contagem regressiva de N até 1.

def regresso(inteiro):
    if inteiro <= 1:
        return
    print(inteiro)
    regresso(inteiro- 1)


testando = regresso(3)
print(testando)



