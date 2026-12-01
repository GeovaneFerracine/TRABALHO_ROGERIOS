# 2 - Dada a lista estática de salários `salarios = [2500.0, 3200.0, 1800.0, 4500.0,
# 2100.0]`: 
# (a) Atualize o salário no índice 2 para 2300.0;

# (b) Peça ao usuário um valor de
# salário para buscar e verificar se existe na lista usando o operador `in`; 

# (c) Se existir, remova-o usando `.remove()`;

# (d) Extraia e remova o último elemento da lista utilizando
# `.pop()` e exiba o elemento removido.


salarios = [2500.0, 3200.0, 1800.0, 4500.0, 2100.0]
salarios[2] = 2300
print(salarios)

buscar_salario = float(input("Digite um valor para buscar: "))
if buscar_salario in salarios:
    salarios.remove(buscar_salario)
    print("O valor existe e foi removido!")
else:
    print("O valor nao existe na lista.")
ultimo_item = salarios.pop()

print(salarios)
print("Ultimo item da lista que foi pego e removido: ", ultimo_item)


