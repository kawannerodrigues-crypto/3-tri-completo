import pandas as pd

# Carregar o ficheiro CSV
df = pd.read_csv('Automobile_data.csv')

# 6. Filtrar e imprimir todos os detalhes dos carros da marca Toyota
carros_toyota = df[df['company'] == 'toyota']

print("=== 6. Detalhes dos Carros da Toyota ===")
print(carros_toyota)
