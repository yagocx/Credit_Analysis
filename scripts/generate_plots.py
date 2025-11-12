import pandas as pd
import matplotlib.pyplot as plt

# Leitura do arquivo CSV
df = pd.read_csv("credito8.csv")

# Exibe as 5 primeiras linhas
print(df.head())

# Mostra o equilíbrio de gênero entre os clientes
df['sexo'].value_counts().plot(kind='bar', color=['skyblue', 'lightcoral'])
plt.title('Distribuição de Clientes por Sexo')
plt.xlabel('Sexo')
plt.ylabel('Quantidade de Clientes')
plt.show()

# Mostra como o limite varia entre tipos de cartão (blue, silver, gold)
df.groupby('tipo_cartao')['limite_credito'].mean().sort_values().plot(kind='bar', color='gold')
plt.title('Média do Limite de Crédito por Tipo de Cartão')
plt.xlabel('Tipo de Cartão')
plt.ylabel('Limite Médio')
plt.show()

# Analisa se clientes com salários maiores gastam mais
df.groupby('salario_anual')['valor_transacoes_12m'].mean().sort_values().plot(kind='bar', color='seagreen')
plt.title('Valor Médio de Transações por Faixa Salarial')
plt.xlabel('Faixa Salarial')
plt.ylabel('Média de Valor Transacionado (12m)')
plt.show()

# Mostra se há correlação entre limite e gastos
plt.scatter(df['limite_credito'], df['valor_transacoes_12m'], color='purple')
plt.title('Limite de Crédito x Valor de Transações (12m)')
plt.xlabel('Limite de Crédito')
plt.ylabel('Valor de Transações (12m)')
plt.show()

# Analisa o comportamento de consumo conforme o nível de escolaridade
df.groupby('escolaridade')['qtd_transacoes_12m'].mean().sort_values().plot(kind='barh', color='teal')
plt.title('Média de Transações (12m) por Escolaridade')
plt.xlabel('Quantidade Média de Transações')
plt.ylabel('Escolaridade')
plt.show()

# Mostra a faixa etária mais comum
plt.hist(df['idade'], bins=8, color='orchid', edgecolor='black')
plt.title('Distribuição Etária dos Clientes')
plt.xlabel('Idade')
plt.ylabel('Frequência')
plt.show()
