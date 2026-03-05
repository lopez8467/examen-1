import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ===============================
# 1. Revisión inicial del dataset
# ===============================

# Cargar archivo
datos = pd.read_csv("living (6).csv", encoding="latin1")

print("Primeras filas del dataset:")
print(datos.head())

print("\nInformación del dataset:")
print(datos.info())

print("\nEstadísticas descriptivas:")
print(datos.describe())

# ===============================
# Limpieza de datos
# ===============================

datos2 = datos.copy()

# Convertir columnas numéricas
datos2["Cost of living, 2017"] = pd.to_numeric(datos2["Cost of living, 2017"], errors='coerce')
datos2["Global rank"] = pd.to_numeric(datos2["Global rank"], errors='coerce')

# ===============================
# RESPUESTAS
# ===============================

print("\n===== RESPUESTAS =====")

# Número de filas y columnas
print("Nro. de Filas:", datos2.shape[0])
print("Nro. de Columnas:", datos2.shape[1])

# Costo de vida promedio
promedio = datos2["Cost of living, 2017"].mean()
print("Costo de vida promedio:", round(promedio, 2))

# País con costo de vida más alto
max_pais = datos2.loc[datos2["Cost of living, 2017"].idxmax()]
print("País con costo de vida más alto:", max_pais["Countries"])

# País con costo de vida más bajo
min_pais = datos2.loc[datos2["Cost of living, 2017"].idxmin()]
print("País con costo de vida más bajo:", min_pais["Countries"])

# Costo de vida en Perú
peru = datos2[datos2["Countries"] == "Peru"]

if not peru.empty:
    print("Costo de Vida en Perú:", float(peru["Cost of living, 2017"].iloc[0]))
    print("Ranking de Perú:", int(peru["Global rank"].iloc[0]))
else:
    print("Perú no encontrado en el dataset")

# ===============================
# 2. VISUALIZACIONES
# ===============================

# Top 10 países con mayor costo de vida
top10_altos = datos2.sort_values(by="Cost of living, 2017", ascending=False).head(10)

plt.figure()
plt.barh(top10_altos["Countries"], top10_altos["Cost of living, 2017"])
plt.title("Top 10 países con mayor costo de vida")
plt.xlabel("Cost of living, 2017")
plt.gca().invert_yaxis()
plt.savefig("top10_alto.png")
print("Gráfico guardado como: top10_alto.png")

# Top 10 países con menor costo de vida
top10_bajos = datos2.sort_values(by="Cost of living, 2017", ascending=True).head(10)

plt.figure()
plt.barh(top10_bajos["Countries"], top10_bajos["Cost of living, 2017"])
plt.title("Top 10 países con menor costo de vida")
plt.xlabel("Cost of living, 2017")
plt.gca().invert_yaxis()
plt.savefig("top10_bajo.png")
print("Gráfico guardado como: top10_bajo.png")

# Países de América
america = datos2[datos2["Continent"] == "America"]

plt.figure()
plt.barh(america["Countries"], america["Cost of living, 2017"])
plt.title("Costo de Vida - Países de América")
plt.xlabel("Cost of living, 2017")
plt.savefig("america.png")
print("Gráfico guardado como: america.png")