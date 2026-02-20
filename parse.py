import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r'C:\Users\khaua\Desktop\excel\teste.csv')

# Estatísticas simples para cada coluna numérica
colunas_numericas = df.select_dtypes(include=['number']).columns
for col in colunas_numericas:
    print(f"\n{col}:")
    print(f"  Média:   {df[col].mean():.2f}")
    print(f"  Mediana: {df[col].median():.2f}")
    print(f"  Desvio padrão: {df[col].std():.2f}")

# Gráfico de dispersão: primeira coluna numérica vs segunda
# Se houver só uma coluna numérica, plota em relação ao índice
if len(colunas_numericas) >= 2:
    col1, col2 = colunas_numericas[0], colunas_numericas[1]
else:
    col1, col2 = colunas_numericas[0], 'indice'
    df = df.copy()
    df['indice'] = range(len(df))

plt.figure(figsize=(8, 6))
plt.scatter(df[col1], df[col2], alpha=0.7)
plt.xlabel(col1)
plt.ylabel(col2)
plt.title(f'Gráfico de dispersão: {col1} vs {col2}')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()  