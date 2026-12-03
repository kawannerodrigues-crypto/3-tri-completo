import pandas as pd

# 1. Carregar a planilha CSV descarregada do Classroom
df = pd.read_csv('Automobile_data.csv')

# 3. Mostrar os 5 primeiros registos da planilha
primeiros_5 = df.head(5)

print("=== 5 Primeiros Registos da Planilha ===")
print(primeiros_5)