# 2 - Um serviço de streaming tem seu catálogo representado por uma lista de tuplas
# (titulo_filme, ano_lancamento, genero, avaliacao_usuarios). - feito
# 
# Você também receberá como parâmetro um genero_alvo (string) e uma nota_corte (float). - feito 

# Você deve extrair dados com base em múltiplos parâmetros de entrada e encontrar o
# "menor valor" (mais antigo) dentro de um subconjunto específico.

# Retorno Exigido: Uma lista apenas com os títulos dos filmes que batem com o gênero
# alvo e possuem nota igual ou superior ao corte, e uma tupla com o (titulo_filme,
# ano_lancamento) do filme mais antigo dessa lista filtrada.

# Na Main: Construa uma lista estática com pelo menos 4 filmes misturando gêneros e
# notas.
# 
#  Defina variáveis para o seu gênero alvo e sua nota de corte. Invoque a função e
# imprima a lista final de filmes aprovados, seguida de uma mensagem informando qual é
# o filme mais antigo dentre os que foram filtrados.

catalogo = [
        ("Matrix", 1999, "Ficção", 4.8),
        ("Blade Runner", 1982, "Ficção", 4.5),
        ("O Poderoso Chefão", 1972, "Drama", 4.9),
        ("Interestelar", 2014, "Ficção", 4.7),
        ("Ficção Barata", 1995, "Ficção", 2.9),
        ("Titanic", 1997, "Romance", 4.2),
    ]

genero_alvo = "Ficção"
nota_corte = 4.6

def filtrar_filmes(catalogo, genero_alvo, nota_corte):
    menor_lancamento = 300000
    aprovados = [ ]
    for titulo_filme, ano_lancamento, genero, nota in catalogo:
        if genero == genero_alvo and nota >= nota_corte:
            print(titulo_filme, ano_lancamento, genero, nota)
            aprovados.append(titulo_filme)   
            if ano_lancamento  < menor_lancamento:
              menor_lancamento = ano_lancamento
              titulo_menor = titulo_filme
    print("O filme maius antigo eh", menor_lancamento, titulo_menor)
    print("Lista dos filmes aprovados:", aprovados)

filtrar_filmes(catalogo, genero_alvo, nota_corte)