import pandas as pd

nombre_archivo = 'journalist.csv'

# 1. Cargar el dataset
df = pd.read_csv(nombre_archivo)

# 2. Tu aportación: Mostrar el número de filas, columnas y los nombres de las columnas
print("=== ESTRUCTURA INICIAL DEL DATASET ===")
print(f"Filas: {df.shape[0]}")
print(f"Columnas: {df.shape[1]}")
print("\nColumnas disponibles:")
print(df.columns.tolist())