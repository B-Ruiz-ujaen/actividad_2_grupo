import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('journalist.csv')

# 2. Mostrar estructura
print("=== ESTRUCTURA INICIAL DEL DATASET ===")
print(f"Filas: {df.shape[0]}")
print(f"Columnas: {df.shape[1]}")

# 3. Crear y guardar la imagen grafico.png
df_year = df.groupby('year')['value'].sum().reset_index()
plt.figure(figsize=(9, 4.5))
plt.plot(df_year['year'], df_year['value'], marker='o', color='#1f77b4')
plt.title('Evolución Histórica de Viviendas Protegidas')
plt.xlabel('Año')
plt.ylabel('Total de Viviendas')
plt.grid(True)

plt.savefig('grafico.png')
print("¡Imagen grafico.png generada correctamente!")