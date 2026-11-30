import pandas as pd

# DataFrames: Lendo Planilhas do Excel
df = pd.read_excel('base_invest.xlsx')  #Lê a planilha Excel da Pasta
print(df.head())                        #Exibe as 5 primeiras linhas

# Abrir abas de planilhas do excel diferentes
df_transacoes = pd.read_excel('base_invest.xlsx', sheet_name='Transacoes')
df_ativo = pd.read_excel('base_invest.xlsx', sheet_name='Ativo')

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

# 1. Calcular o valor total de cada transação (quantidade * preço):​
df_transacoes['valor_total'] = df_transacoes['quantidade'] * df_transacoes['preco']
# 2. Agrupar por 'id_ativo' e somar o 'valor_total':​
valor_por_ativo = df_transacoes.groupby('id_ativo')['valor_total'].sum()
# 3. Encontrar o 'id_ativo' com o maior valor total (.idxmax()):​
id_ativo_maior_valor = valor_por_ativo.idxmax()   # Resultado: id_ativo 2​
# 4. Filtrar df_ativo pelo id campeão e extrair o CNPJ com .iloc[0]:​
cnpj_maior_valor = df_ativo[df_ativo['id_ativo'] == id_ativo_maior_valor]['cnpj'].iloc[0]
print(f"O CNPJ para o ativo com o maior valor total é: {cnpj_maior_valor}")