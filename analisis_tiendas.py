# -*- coding: utf-8 -*-
# =============================================================
# Análisis simple para 15 tiendas (boxplots sin color y más angostos)
# =============================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------------------------------------
# 1) Cargar datos
# -------------------------------------------------------------
df = pd.read_csv("escenario_tiendas_15.csv", encoding="utf-8-sig")

print("Forma (filas, columnas):", df.shape)
print("\nTipos de datos:\n", df.dtypes)
print("\nValores faltantes por columna:\n", df.isna().sum())

# -------------------------------------------------------------
# 2) Estadística descriptiva básica
# -------------------------------------------------------------
desc = df.select_dtypes("number").describe().round(2)
print("\nDescripción numérica:\n", desc.to_string(justify="center"))

# -------------------------------------------------------------
# 3) Mediana, media y moda para variables clave
# -------------------------------------------------------------
var1 = "Ventas_Mensuales"
var2 = "Precio_Promedio"

media_var1, media_var2 = df[var1].mean(), df[var2].mean()
mediana_var1, mediana_var2 = df[var1].median(), df[var2].median()
moda_var1 = df[var1].mode().iloc[0] if not df[var1].mode().empty else None
moda_var2 = df[var2].mode().iloc[0] if not df[var2].mode().empty else None

print("\n=== Indicadores de tendencia central ===")
print(f"{var1} -> media: {media_var1:.2f}, mediana: {mediana_var1:.2f}, moda: {moda_var1}")
print(f"{var2} -> media: {media_var2:.2f}, mediana: {mediana_var2:.2f}, moda: {moda_var2}")

# -------------------------------------------------------------
# 4) Gráficos simples (boxplots sin color y más angostos)
# -------------------------------------------------------------
plt.figure()
sns.boxplot(y=df[var1], width=0.3)
plt.title(f"Boxplot - {var1}")
plt.tight_layout()
plt.savefig("boxplot_ventas.png", dpi=150)
plt.close()

plt.figure()
sns.histplot(df[var1], bins=10, color="darkorange", edgecolor="black")
plt.title(f"Histograma - {var1}")
plt.xlabel("Valor")
plt.ylabel("Frecuencia")
plt.tight_layout()
plt.savefig("hist_ventas.png", dpi=150)
plt.close()

plt.figure()
sns.boxplot(y=df[var2], width=0.3)
plt.title(f"Boxplot - {var2}")
plt.tight_layout()
plt.savefig("boxplot_precio_promedio.png", dpi=150)
plt.close()

# -------------------------------------------------------------
# 5) Matriz de correlación y heatmap
# -------------------------------------------------------------
num = df.select_dtypes("number")
corr = num.corr(numeric_only=True).round(2)
print("\nMatriz de correlación:\n", corr.to_string(justify="center"))

plt.figure(figsize=(10, 8))
sns.heatmap(
    corr, annot=True, fmt=".2f", cmap="plasma", center=0,
    square=True, linewidths=.5, cbar_kws={"shrink": .8}
)
plt.title("Heatmap de correlaciones (variables numéricas)", fontsize=14, pad=15)
plt.tight_layout()
plt.savefig("heatmap_correlaciones.png", dpi=150)
plt.close()

# -------------------------------------------------------------
# 6) Correlaciones más fuertes con la variable objetivo
# -------------------------------------------------------------
if var1 in corr.columns:
    top_corr = corr[var1].dropna().abs().sort_values(ascending=False).head(6)
    print(f"\nCorrelaciones más fuertes (absolutas) con {var1}:\n",
          top_corr.to_frame().to_string(justify="center"))

print("\nListo.")
print("Imágenes guardadas:")
print(" - boxplot_ventas.png")
print(" - hist_ventas.png")
print(" - boxplot_precio_promedio.png")
print(" - heatmap_correlaciones.png")



