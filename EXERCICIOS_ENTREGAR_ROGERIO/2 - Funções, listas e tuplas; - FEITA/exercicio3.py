# 3 - O sistema do caixa gera um recibo na forma de uma lista de tuplas (codigo_produto,
# quantidade, preco_unitario).

# Você deve multiplicar valores internos da tupla para criar dados novos (valor total do
# item), acumular um montante geral e guardar o registro do maior valor calculado.

# Retorno Exigido: O valor total da compra e uma tupla (codigo_produto,
# valor_total_do_item) representando exclusivamente o item que teve o maior custo
# absoluto na nota fiscal.

# Na Main: Monte uma lista de tuplas representando o "carrinho" de um cliente com 3 ou
# mais itens diferentes. Execute a função recebendo os retornos e imprima no terminal o
# valor total da nota fiscal (formatado com R$ e duas casas decimais) e os detalhes do
# produto que saiu mais caro na conta final.


lista = [(1, 5, 7.50), (2, 2, 1.50),( 3, 12, 4.00) ]

def teste(lista):
    maior_valor = 0
    codigo_maior = 0
    lista_nova = []
    valor_total_item = 0 
    lista_maior = []
    for codigo, qtde_item, valor in lista:
         if valor > maior_valor:
              maior_valor = valor
              codigo_maior = codigo
              lista_maior.append(codigo_maior)
              lista_maior.append(maior_valor)
    valor_total_item = qtde_item * valor
    lista_nova.append(valor_total_item)
    
    print("O valor total da nota fiscal eh:", sum(lista_nova),"R$")
    print("Os detalhes do produto que saiu mais caro:", lista_maior)
teste(lista)