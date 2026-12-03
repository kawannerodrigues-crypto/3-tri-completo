import pandas as pd

# Carregar o ficheiro CSV
df = pd.read_csv('Automobile_data.csv')

# 10. Ordenar todos os carros pelo preço (do mais caro para o mais barato)
carros_ordenados = df.sort_values(by='price', ascending=False)

print("=== 10. Carros Ordenados por Preço ===")
print(carros_ordenados)