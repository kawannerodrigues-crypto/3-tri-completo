import pandas as pd

# Carregar o ficheiro CSV
df = pd.read_csv('Automobile_data.csv')

# 9. Agrupar por fabricante e calcular a quilometragem média
fabricantes = df.groupby('company')
quilometragem_media = fabricantes['average-mileage'].mean()
print("=== 9. Quilometragem Média por Fabricante ===")
print(quilometragem_media)