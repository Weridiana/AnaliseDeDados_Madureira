import sqlite3, pandas as pd, numpy as np
import matplotlib.pyplot as plt

# 1. Leia a tabela pedidos de vendas_online.db com pd.read_sql_query.
conexao = sqlite3.connect('vendas_online.db')
df_pedidos = pd.read_sql_query('SELECT * FROM pedidos', conexao)

# 2. Converta a coluna valor_total para um array NumPy (.to_numpy()).
valor_total_array = df_pedidos['valor_total'].to_numpy()
print(type(valor_total_array), '-> Total:', len(valor_total_array))

# 3. Calcule a Média, a Mediana e a Distância (%) e veja o diagnóstico.
media   = np.mean(valor_total_array)
mediana = np.median(valor_total_array)
distancia = (media - mediana) / mediana
print(f'Média:     R$ {media:.2f}')
print(f'Mediana:   R$ {mediana:.2f}')
print(f'Distância: {distancia * 100:.2f}%')

if abs(distancia) <= 0.10:    # Até 10%​
    print('A média é confiável!')
elif abs(distancia) < 0.25:   # Entre 10% e 25%​
    print('Influência moderada de valores extremos.')
else:                         # 25% ou mais​
    print('Média NÃO confiável! Use a mediana como referência.')

# 4. Gere o Histograma com plt.hist(...) e observe: a média dos pedidos é confiável?
plt.hist(valor_total_array, bins=20, color='#008080', edgecolor='white')

plt.title('Distribuição dos Preços dos Produtos')
plt.xlabel('Preço (R$)')
plt.ylabel('Quantidade de Produtos')
plt.show()