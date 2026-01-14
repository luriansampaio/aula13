import pandas as pd 

df = pd.read_excel('./Aula02/vendas_roupas(1).xlsx')
print(df.head(10))

print(df['Faturamento Total (R$)'].sum())

print(df['Faturamento Total (R$)'].mean())

print(df['Faturamento Total (R$)'].max())

print(df['Faturamento Total (R$)'].min())


print(df[df['Satisfação'] < 'Baixo'])
