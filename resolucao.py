import pandas as pd

# DataFrames: Lendo Planilhas do Excel
df = pd.read_excel('base_invest.xlsx')  #Lê a planilha Excel da Pasta

if __name__ == "__main__":
    print(df.head())                        #Exibe as 5 primeiras linhas

# Abrir abas de planilhas do excel diferentes
df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')
df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

if __name__ == "__main__":
    print(df_transacoes.head())
    print(df_ativo.head())

# Perguntas da análise:
# Quais são às máximas e mínimas de operação de compra e venda das transações?
# Qual CNPJ tem o tipo de maior valor?
# Qual o valor total de transações de cada participante?

df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')
df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

# 1. Filtrar o DataFrame pela coluna 'operacao':​
df_compra = df_transacoes[df_transacoes['operacao'] == 'compra']
df_venda = df_transacoes[df_transacoes['operacao'] == 'venda']

# 2. Encontrar o preço máximo e mínimo em cada operação:​
max_compra_preco = df_compra['preco'].max()     # 51.5081​
min_compra_preco = df_compra['preco'].min()     # 9.8076​
max_venda_preco  = df_venda['preco'].max()      # 51.0083​
min_venda_preco  = df_venda['preco'].min()      # 9.3868​

if __name__ == "__main__":
    print("\nResposta da Pergunta 2 - Preços máximos e mínimos de cada operação:")
    print(f"O preço máximo de compra é: {max_compra_preco:,.2f}.")
    print(f"O preço mínimo de compra é: {min_compra_preco:,.2f}.")
    print(f"O preço máximo de venda é: {max_venda_preco:,.2f}.")
    print(f"O preço mínimo de venda é: {min_venda_preco:,.2f}.")

# 3. Pergunta 2: Total por Ativo
# 1. Calcular o valor total de cada transação (quantidade * preço):​
df_transacoes['valor_total'] = df_transacoes['quantidade'] * df_transacoes['preco']

# 2. Agrupar por 'id_ativo' e somar o 'valor_total' utilizando o (.groupby()):​
valor_por_ativo = df_transacoes.groupby('id_ativo')['valor_total'].sum()

# 3. Encontrar o 'id_ativo' com o maior valor total (.idxmax()):​
id_ativo_maior_valor = valor_por_ativo.idxmax()   # Resultado: id_ativo 2

if __name__ == "__main__":
    print ("\nResposta da primeira parte da pergunta 2:")
    print (f"\t{id_ativo_maior_valor}")

# 3.2 Pergunta 2 (agora buscando pelo CNPJ)
# Filtrar df_ativo pelo id campeão e extrair o CNPJ com .iloc[0]:​
cnpj_maior_valor = df_ativo[df_ativo['id_ativo'] == id_ativo_maior_valor]['cnpj'].iloc[0]

if __name__ == "__main__":
    print(f"\nO CNPJ para o ativo com o maior valor total é: \n\t{cnpj_maior_valor}")

# Use .groupby() em 'id_participante' e depois .sum() na coluna 'valor_total':
valor_por_participante = df_transacoes.groupby('id_participante')['valor_total'].sum()
if __name__ == "__main__":
    print("\nResposta do valor por participante:")
    print(valor_por_participante)

if __name__ == "__main__":
    # Exibindo de forma organizada
    print("\n=== RELATÓRIO DE PARTICIPANTES ===")
    for participante, valor in valor_por_participante.items():
        print(f"Participante {participante}: R$ {valor:,.2f}")
