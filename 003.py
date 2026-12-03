import pandas as pd

# Carregar o ficheiro CSV
df = pd.read_csv('Automobile_data.csv')

# 5. Encontrar a marca e o preço do carro mais caro
carro_mais_caro = df[['company', 'price']][df['price'] == df['price'].max()]

print("=== 5. Marca do Carro Mais Caro ===")
print(carro_mais_caro)
