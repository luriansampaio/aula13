import pandas as pd

# observação: pip install openpyxl


df = pd.read_excel('./Aula02/vendas_eletronicos.xlsx')
print(df.head(10))

print('Maior Valor')
print(df['Faturamento Total (R$)'].max()) # maior valor

print('Menor Valor')
print(df['Faturamento Total (R$)'].min()) # menor valor

print('Valor total')
print(df['Faturamento Total (R$)'].sum()) # totaliza a série

print('Média de valores')
print(df['Faturamento Total (R$)'].mean()) # média dos valores


#Filtrando os valores acima da média
media = df['Faturamento Total (R$)'].mean()
print(df[df['Faturamento Total (R$)'] > media])







