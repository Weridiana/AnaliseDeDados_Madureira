import sqlite3
import pandas as pd

# 1. Conecta (ou cria) o banco local vendas_online.db​
conexao = sqlite3.connect('vendas_online.db')

# 2. Lê os CSVs e salva como tabelas no SQLite​
pd.read_csv('vendas_clientes.csv').to_sql('clientes', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_pedidos.csv').to_sql('pedidos', conexao, if_exists='replace', index=False)
pd.read_csv('vendas_produtos.csv').to_sql('produtos', conexao, if_exists='replace', index=False)

print('Banco atualizado com clientes, pedidos e produtos!')

query = '''
SELECT c.nome, p.data_pedido, p.valor_total
FROM clientes c
JOIN pedidos p ON c.id_cliente = p.id_cliente
'''
df_resultado = pd.read_sql_query(query, conexao)
print("\nRelatório com BancoSQLite:")
print(df_resultado.head())
# Saída esperada: 0: Ana Silva | 2024-01-10 | 1250.00

# 3. Clientes vem do banco SQLite | Pedidos vem direto do CSV​
df_clientes = pd.read_sql_query('SELECT * FROM clientes', conexao)
df_pedidos  = pd.read_csv('vendas_pedidos.csv')

# 4. Unindo os dois DataFrames pela coluna em comum (id_cliente)​
df_unido = pd.merge(df_clientes, df_pedidos, on='id_cliente', how='inner')
print("\nRelatório com Merge:")
print(df_unido[['nome', 'data_pedido', 'valor_total']].head())

# Compare com o SQL:  on='id_cliente' é o ON  |  how='inner' é o JOIN!​

# DESCOBRINDO QUEM COMPROU QUAL PRODUTO​ - Bônus Leve: Juntando 3 Tabelas!​
# A tabela pedidos tem id_cliente E id_produto. Podemos ligar as 3 juntas!​

# Jeito mais curto
df_produtos = pd.read_csv('vendas_produtos.csv') # ou pd.read_sql_query('SELECT * FROM produtos', conexao)
# 2º merge: resultado anterior + produtos
df_unido = pd.merge(df_unido, df_produtos, on='id_produto', how='inner', suffixes=('_cliente', '_produto'))

print(df_unido[['nome_cliente', 'nome_produto', 'valor_total']].head())

# Jeito mais facil:
query_3_tabelas = '''
SELECT c.nome AS cliente, pr.nome AS produto, p.valor_total
FROM pedidos p
JOIN clientes c  ON p.id_cliente = c.id_cliente
JOIN produtos pr ON p.id_produto = pr.id_produto
LIMIT 5;
'''
# Resultado real: Ana Silva -> Smartphone Z (R$ 1.250) | Eva Souza -> Notebook Pro (R$ 4.500)​

df_3_tabelas = pd.read_sql_query(query_3_tabelas, conexao)
print("\nRelatório 3 Tabelas (SQLite):")
print(df_3_tabelas)

# Fazer erxercicios 7. Atividade Prática Guiada​

# Desafio 1 (Filtro + JOIN): Liste nome da cliente, data e valor dos pedidos acima de R$ 1.000, ordenando do maior para o menor.
# Dica: use WHERE p.valor_total > 1000 ORDER BY p.valor_total DESC

query_desafio_1 = '''
SELECT 
    c.nome AS cliente, 
    p.data_pedido, 
    p.valor_total
FROM pedidos p
JOIN clientes c ON p.id_cliente = c.id_cliente
WHERE p.valor_total > 1000
ORDER BY p.valor_total DESC;
'''

df_desafio_1 = pd.read_sql_query(query_desafio_1, conexao)
print("\n--- Desafio 1: Pedidos > R$ 1.000 ---")
print(df_desafio_1)

# Como funciona - Desafio 1
# • JOIN clientes c: Cruza os pedidos com os clientes para pegar o nome.
# • WHERE p.valor_total > 1000: Filtra os registros antes de exibir.
# • ORDER BY p.valor_total DESC: Ordena de forma decrescente (DESC = do maior para o menor).


# Desafio 2 (Ranking de Clientes): Descubra quanto cada cliente gastou no total (SUM) e mostre o Top 5.
# Dica: use GROUP BY c.nome  e  SUM(p.valor_total)

query_desafio_2 = '''
SELECT 
    c.nome AS cliente, 
    SUM(p.valor_total) AS total_gasto
FROM pedidos p
JOIN clientes c ON p.id_cliente = c.id_cliente
GROUP BY c.id_cliente, c.nome
ORDER BY total_gasto DESC
LIMIT 5;
'''

df_desafio_2 = pd.read_sql_query(query_desafio_2, conexao)
print("\n--- Desafio 2: Top 5 Clientes ---")
print(df_desafio_2)

# Como funciona - Desafio 2
# • SUM(p.valor_total): Soma todos os pedidos pertencentes ao mesmo grupo.
# • GROUP BY c.id_cliente, c.nome: Agrupa as linhas por cliente (incluir o id_cliente garante que duas "Anas Silvas" diferentes não sejam somadas juntas).
# • LIMIT 5: Corta o resultado para mostrar apenas os 5 primeiros do ranking.


# Desafio 3 (Bônus): Junte pedidos + produtos e veja qual categoria faturou mais!

query_desafio_3 = '''
SELECT 
    pr.categoria, 
    SUM(p.valor_total) AS faturamento_total
FROM pedidos p
JOIN produtos pr ON p.id_produto = pr.id_produto
GROUP BY pr.categoria
ORDER BY faturamento_total DESC;
'''

df_desafio_3 = pd.read_sql_query(query_desafio_3, conexao)
print("\n--- Desafio 3: Faturamento por Categoria ---")
print(df_desafio_3)

# Como funciona - Desafio 3
# • JOIN produtos pr: Liga a tabela de vendas (pedidos) ao catálogo (produtos) usando o id_produto.
# • GROUP BY pr.categoria: Reúne todos os produtos vendidos dentro da mesma categoria para somar o valor total de cada uma.
# • ORDER BY faturamento_total DESC: Coloca a categoria campeã de vendas no topo da tabela.

# Dica extra:
# Lembre-se de colocar o conexao.close() apenas depois de rodar esses três blocos de código, senão o Python avisará que o banco já está fechado!

conexao.close()  # Encerra a conexão com o banco de dados