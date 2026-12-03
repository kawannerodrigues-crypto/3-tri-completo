import pandas as pd

# 1. Criar os dois DataFrames a partir dos dicionários de dados
GermanCars = pd.DataFrame({
    'Company': ['Ford', 'Mercedes', 'BMW', 'Audi'],
    'Price': [23845, 135925, 171995, 71400]
})

JapaneseCars = pd.DataFrame({
    'Company': ['Toyota', 'Honda', 'Nissan', 'Mitsubishi'],
    'Price': [29910, 17995, 35000, 15000]
})

# 2. Concatenar os dois DataFrames num único
df_concatenado = pd.concat([GermanCars, JapaneseCars], keys=["Alemanha", "Japão"])

print("=== 11. DataFrames Concatenados ===")
print(df_concatenado)