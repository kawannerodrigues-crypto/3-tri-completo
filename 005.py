import pandas as pd

# Carregar o ficheiro CSV
df = pd.read_csv('Automobile_data.csv')

# 7. Contar o total de carros por empresa
total_carros_empresa = df['company'].value_counts()

print("=== 7. Total de Carros por Empresa ===")
print(total_carros_empresa)import pandas as pd

