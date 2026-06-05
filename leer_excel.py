import pandas as pd

archivo = "20260602-carreras.csv"

df = pd.read_csv(archivo, encoding="utf-8-sig")

# eliminar columnas vacías
df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

print(df.columns.tolist())
print(df.head())