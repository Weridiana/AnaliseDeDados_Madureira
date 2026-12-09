import sqlite3, pandas as pd, numpy as np
import matplotlib.pyplot as plt

# 1. Conecta no banco que já criamos na Aula 07​
conexao = sqlite3.connect('vendas_online.db')
df_produtos = pd.read_sql_query('SELECT * FROM produtos', conexao)

# 2. Converte a coluna 'preco' (Series) para Array NumPy​
precos_array = df_produtos['preco'].to_numpy()
print(type(precos_array), '-> Total:', len(precos_array))

# Por que converter? O array NumPy é ultrarrápido para estatística e gráficos!

# Calculando a distância nos preços da loja
media   = np.mean(precos_array)
mediana = np.median(precos_array)
distancia = (media - mediana) / mediana
print(f'Média:     R$ {media:.2f}')
print(f'Mediana:   R$ {mediana:.2f}')
print(f'Distância: {distancia * 100:.2f}%')

# Resultado real na nossa loja (200 produtos):
# Média: R$ 342,85  |  Mediana: R$ 120,00  |  Distância: 185,71% !

# REGRA PRÁTICA PARA SABER SE A MÉDIA É CONFIÁVEL
# 4. Como Interpretar essa Distância?

if abs(distancia) <= 0.10:    # Até 10%​
    print('A média é confiável!')
elif abs(distancia) < 0.25:   # Entre 10% e 25%​
    print('Influência moderada de valores extremos.')
else:                         # 25% ou mais​
    print('Média NÃO confiável! Use a mediana como referência.')

# No nosso caso (185,71%): metade dos produtos custa até R$ 120,00, mas alguns itens caros (até R$ 4.500) puxaram a média para R$ 342,85!​
    

# plotagem gráfica do Histograma:
plt.hist(precos_array, bins=20, color='#008080', edgecolor='white')
# Teste mudar o valor de bins para 10 ou 30 para ver a diferença
plt.title('Distribuição dos Preços dos Produtos')
plt.xlabel('Preço (R$)')
plt.ylabel('Quantidade de Produtos')
plt.show()

# Dica: bins=20 divide os preços em 20 faixas. Teste mudar para 10 ou 30 e veja a diferença!​