import csv, pandas as pd, numpy as np, matplotlib.pyplot as plt

# Se usarmos pd.read_csv() direto, o Pandas dá erro na linha 7 (6 colunas em vez de 5)!
# df=pd.read_csv('treinamento_alunos.csv')
# print(df.head(10))

linhas = []

with open('treinamento_alunos.csv', 'r', encoding='latin-1') as f:
    for partes in csv.reader(f):
        if len(partes) == 6:    #Corrige Lucas Ferrão ('850', '00')
            partes = partes[:3] + [f'{partes[3]}.{partes[4]}'] + [partes[5]]
        linhas.append(partes)

df = pd.DataFrame(linhas[1:],columns=linhas[0])
# Resultado: todas as 7 linhas carregadas e aspas já removidas automaticamente!
# print(df.head(10))

#  Nomes de colunas curtos e sem acento
df.columns = ['id', 'nome', 'data_nasc', 'mensalidade', 'curso']
  
# Remove espaços com o método (strip) e corrige escapes '\xcr\xa3' -> 'ã'
def corrigir_texto(texto):
    texto=str(texto).strip()
    if '\\x' in texto:
        texto=texto.encode('latin-1').decode('unicode_escape')
        texto=texto.encode('latin-1').decode('utf-8')
    return texto

df['nome'] = df['nome'].apply(corrigir_texto)
df['curso']=df['curso'].apply(corrigir_texto)

# Início do tratamento de valores
def limpar_valor(valor):
    texto = str(valor).replace('R$', '').strip()
    if ',' in texto:
        texto=texto.replace('.','').replace(',','.')
    return texto

# errors='coerce' transforma qualquer texto inválido em NaN
df['mensalidade'] = pd.to_numeric(
    df['mensalidade'].apply(limpar_valor), errors='coerce'
)
df['id'] = pd.to_numeric(df['id'], errors='coerce')

# print(df.head())

# Padronizando Datas e Tratando Nulos (NaN/NaT)
# format = 'mixed' lê tanto '15/05/2000' quanto '2001-10-25'

df['data_nasc'] = pd.to_datetime(df['data_nasc'], dayfirst=True, format='mixed', errors='coerce')
print('Datas inválidas/vazias:', df['data_nasc'].isna().sum()) 

# Mantém a linha e sinaliza a data no formato brasileiro
df['data_fmt'] = df['data_nasc'].dt.strftime('%d/%m/%Y')
df['data_fmt'] = df['data_fmt'].fillna('DATA INVÁLIDA')

# Média, mediana e distância
media_antes = np.mean(df['mensalidade'])
mediana_antes = np.median(df['mensalidade'])
distancia_antes = (media_antes - mediana_antes)/mediana_antes

print(f'ANTES -> Média: R$ {media_antes:,.2f} | Mediana: R$ {mediana_antes:,.2f}')
print(f'Distancia: {distancia_antes * 100:.2f}%') 

df = df.drop_duplicates(
    subset=['nome','data_nasc','mensalidade','curso'])
df_limpo = df[df['mensalidade']<5000].copy()

media_dps = np.mean(df_limpo['mensalidade'])
mediana_dps = np.median(df_limpo['mensalidade'])
distancia_dps = (media_dps - mediana_dps)/mediana_dps

print(f'DEPOIS -> Média: R$ {media_dps:,.2f} | Mediana: R$ {mediana_dps:,.2f}')
print(f'Distancia: {distancia_dps * 100:.2f}%') 

