# Exercício 4: Algoritmo de Euclides (MDC)

# Implemente de forma recursiva o algoritmo de Euclides para calcular o Maior Divisor Comum (MDC) entre dois números inteiros positivos 'a' e 'b'.



def maior_comum(a, b):
    if b == 0:                           
     return a
    return maior_comum(b, a % b)

teste = maior_comum(1,3)
print(teste)