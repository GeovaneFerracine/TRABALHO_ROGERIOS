# 9- Escala Crítica de Plantão Médico: Um hospital fornece uma lista onde cada elemento
# é uma sub-lista com os dias do mês em que um médico específico pode trabalhar.

#  O diretor quer saber qual é o dia do mês que tem a menor cobertura de profissionais.

# Retorno exigido: O dia (número) com a menor quantidade de médicos
# disponíveis 
# 
# 
# 
# 
#Uma lista com os índices (IDs) dos médicos que farão plantão
# nesse dia crítico.
dias_unicos = []  
indice = []  
medicos_por_dia = []  # medico 1 ,   2,     medico 3,  medico 4
lista_dias_medicos = [[4, 10, 20], [30, 2, 5], [9, 8, 2]]
contagens = []
lista_de_medicos = []
for medico in lista_dias_medicos:
    for dia in medico:
        if dia not in dias_unicos:
            dias_unicos.append(dia)

for dia_atual in dias_unicos:
    indice = []                 

    for indice_medico, medico in enumerate(lista_dias_medicos):
        for dia in medico:
            if dia == dia_atual:
                indice.append(indice_medico)
    print("dia", dia_atual, "trabalham os medicos:", indice)   
    contagens.append(len(indice))
    lista_de_medicos.append(indice)

menor_cobertura = min(contagens)
posicao = contagens.index(menor_cobertura)
 
print("O dia critico eh:", dias_unicos[posicao])
print("Os medicos que irao trabalhar nesse dia sao:", lista_de_medicos[posicao])