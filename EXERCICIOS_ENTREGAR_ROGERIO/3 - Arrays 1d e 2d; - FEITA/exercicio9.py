# 9 - Desenvolva um programa completo em Python nativo para controle de estoque de
# uma empresa.
# 
# Utilize duas listas paralelas: `produtos` (strings) e `quantidades`
# (inteiros). 
# 
# Implemente um menu interativo dentro de um laço `while` com as

# opções: 1. Cadastrar Produto; 
#2. Listar Estoque; 
# 3. Atualizar Quantidade; 
# 4. Excluir Produto;
# 5. Sair.
# 
# Garantir a integridade dos índices sincronizados entre as duas listas.



produtos = []
quantidades = []

while True:
    print("1. Cadastrar Produto")
    print("2. Listar Estoque")
    print("3. Atualizar Quantidade")
    print("4. Excluir Produto")
    print("5. Sair")
    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        produto = str(input("digite o nome do produto: "))
        produtos.append(produto)
        quantidade = int(input("digite a quantidade desse produto "))
        quantidades.append(quantidade)
    elif opcao == 2:
        print(produtos)
        print(quantidades)
    elif opcao == 3:
        produto_procurando = str(input("digite o produto que deseja atualizar a quantidade: "))
        qtde_nova = int(input("digite a quantidade do produto que deseja atuailizar: "))
        if produto_procurando in produtos:
         for i in range(len(produtos)):
            if produtos[i] == produto_procurando:
             quantidades[i] = qtde_nova
        else:
                print("produto nao cadastrado no sismtea!")
                
    elif opcao == 4:
        produto_excluir = str(input("digite o produto que quer exlcuir "))
        if produto_excluir in produtos:
             for i in range(len(produtos)):
              if produtos[i] == produto_excluir:
               produtos.pop(i)
               quantidades.pop(i)
               break
    elif opcao == 5:
        break
    else:
        print("Opção inválida!")