# 1 - Faça um programa para criar os arquivos a seguir:
# Clientes: Cod_Cli, Nome, Endereco, Fone
# Recebimentos: Num_doc, Valor_doc, Data_Emissao, Data_Vencimento, Cod_Cli.


with open("clientes.csv", "w") as arq:
    arq.write("Cod_Cli, Nome, Endereco, Fone\n")
    
with open("recebimentos.csv", "w") as arq:
    arq.write("Num_doc, Valor_doc, Data_Emissao, Data_Vencimento, Cod_Cli\n")
    
print("arquivos criados!")
