import pandas as pd
import numpy as np

# Carregar o ficheiro CSV original
df = pd.read_csv('Automobile_data.csv')

# 4. Limpar o conjunto de dados
df_limpo = df.replace(['?', 'n.a', 'NaN', 'null'], np.nan).dropna()

# Atualizar/guardar o conjunto de dados limpo no ficheiro CSV
df_limpo.to_csv('Automobile_data.csv', index=False)

print("Conjunto de dados limpo e ficheiro CSV atualizado com sucesso!")