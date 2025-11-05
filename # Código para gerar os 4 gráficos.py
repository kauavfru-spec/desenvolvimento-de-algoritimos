# Código para gerar os 4 gráficos
import matplotlib.pyplot as plt
import numpy as np

# 1. Tendência de Estoque Diário (linha)
dias = [1, 2, 3, 4, 5, 6, 7]
estoque = [100, 95, 110, 105, 120, 115, 130]

# 2. Comparação de Produtos (barras)
produtos = ['Teclado', 'Mouse', 'Monitor', 'Webcam']
quantidades = [50, 75, 30, 60]

# 3. Proporção de Categorias (pizza)
categorias = ['Eletrônicos', 'Vestuário', 'Alimentos']
valores = [15000, 8000, 5000]

# 4. Preço vs. Quantidade (dispersão)
precos = [50, 120, 300, 80, 20]
estoque_items = [80, 25, 10, 70, 150]

fig, axes = plt.subplots(2, 2, figsize=(12, 10))
plt.tight_layout(pad=4.0)

# Linha
ax = axes[0, 0]
ax.plot(dias, estoque, marker='o', linestyle='-', color='tab:blue')
ax.set_title('Tendência de Estoque Diário')
ax.set_xlabel('Dia')
ax.set_ylabel('Quantidade em Estoque')
ax.grid(alpha=0.3)

# Barras
ax = axes[0, 1]
bars = ax.bar(produtos, quantidades, color='tab:green')
ax.set_title('Comparação de Produtos (Quantidade em Estoque)')
ax.set_ylabel('Quantidade')
ax.bar_label(bars, padding=3)

# Pizza
ax = axes[1, 0]
explode = [0.05 if v == max(valores) else 0 for v in valores]
ax.pie(valores, labels=categorias, autopct='%1.1f%%', startangle=90, explode=explode, shadow=True)
ax.set_title('Proporção do Valor Total de Estoque por Categoria')
ax.axis('equal')  # mantém o círculo

# Dispersão
ax = axes[1, 1]
ax.scatter(precos, estoque_items, color='tab:orange', s=60)
ax.set_title('Preço vs. Quantidade em Estoque')
ax.set_xlabel('Preço unitário')
ax.set_ylabel('Quantidade em Estoque')
for x, y in zip(precos, estoque_items):
    ax.annotate(f'({x},{y})', (x, y), textcoords="offset points", xytext=(5,5), fontsize=8)
# linha de tendência simples
m, b = np.polyfit(precos, estoque_items, 1)
x_line = np.linspace(min(precos), max(precos), 100)
ax.plot(x_line, m*x_line + b, color='gray', linestyle='--', linewidth=1)

plt.show()