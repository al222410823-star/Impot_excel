from sqlalchemy import create_engine
import pandas as pd

engine = create_engine(
    "postgresql+psycopg2://maricruz:12345678@localhost:5435/escuela"
)

df = pd.read_csv(
    "20260602-carreras.csv",
    encoding="utf-8-sig"
)

# eliminar columnas vacías
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

print(f"Registros encontrados: {len(df)}")

df.to_sql(
    "carreras",
    engine,
    if_exists="append",
    index=False
)

print("Importación completada")