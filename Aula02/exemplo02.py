import pandas as pd

data = {
    'Nome': ['Maria', 'João', 'Isabela'],
    'Idade': [20,42,39],
    'Gênero': ['F', 'M', 'F'],
    'Altura': [1.65, 1.74, 1.8]
}



print(data)

df = pd.DataFrame(data)
print(df)

print(df)

print('\nVariável quantitativa contínua')
print(df['Nome'])

print('\nVariável qualitativa nominal')
print(df['Altura'])

print('\nVariável quantitativa discreta')
print(df['Idade'])

print('\nVariável qualitativa nominal ')
print(df['Gênero'])