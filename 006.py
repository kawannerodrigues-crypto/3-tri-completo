import pandas as pd

# Carregar o ficheiro CSV
df = pd.read_csv('Automobile_data.csv')

# 8. Agrupar por empresa e encontrar o preço mais alto de cada uma
car_manufacturers = df.groupby('company')
preco_maximo_por_empresa = car_manufacturers['price'].max()

print("=== 8. Preço Mais Alto por Empresa ===")
print(preco_maximo_por_empresa)