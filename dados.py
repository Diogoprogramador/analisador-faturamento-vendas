import pandas as pd
from matplotlib import pyplot as plt

# 1. Carregar os dados
try:
    df = pd.read_csv('dados.csv', sep=';')
except FileNotFoundError:
    print("❌ Erro: O arquivo 'dados.csv' não foi encontrado na mesma pasta.")
    exit()

# Calcular o faturamento total geral para as porcentagens
faturamento_total = df['Total'].sum()

# ==========================================
# 2. PROCESSAMENTO: PRODUTOS
# ==========================================
df_produtos = df.groupby('Produto').agg({'Qtd': 'sum', 'Total': 'sum'}).reset_index()
df_produtos = df_produtos.sort_values(by='Total', ascending=False)
df_produtos['Porcentagem (%)'] = (df_produtos['Total'] / faturamento_total) * 100

# ==========================================
# 3. PROCESSAMENTO: CLIENTES (QUEM GEROU MAIS)
# ==========================================
df_clientes = df.groupby('Cliente').agg({'Qtd': 'sum', 'Total': 'sum'}).reset_index()
df_clientes = df_clientes.sort_values(by='Total', ascending=False)
df_clientes['Porcentagem (%)'] = (df_clientes['Total'] / faturamento_total) * 100

# ==========================================
# 4. EXIBIÇÃO DOS RESULTADOS NO TERMINAL
# ==========================================
print("==================================================")
print("          RANKING DE VENDAS POR PRODUTO           ")
print("==================================================")
print(df_produtos.to_string(index=False, formatters={'Porcentagem (%)': '{:.2f}%'.format, 'Total': 'R${:,.2f}'.format}))

print("\n==================================================")
print("          RANKING DE QUEM GEROU MAIS (CLIENTE)     ")
print("==================================================")
print(df_clientes.to_string(index=False, formatters={'Porcentagem (%)': '{:.2f}%'.format, 'Total': 'R${:,.2f}'.format}))

print(f"\n🏆 Campeão de Faturamento: {df_clientes.iloc[0]['Cliente']} (R$ {df_clientes.iloc[0]['Total']:.2f})")
print("==================================================")

# ==========================================
# 5. GERAR GRÁFICOS LADO A LADO
# ==========================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Gráfico 1: Produtos
barras1 = ax1.bar(df_produtos['Produto'], df_produtos['Total'], color='skyblue', edgecolor='black')
ax1.set_title('Faturamento por Produto', fontsize=12, fontweight='bold')
ax1.set_ylabel('Faturamento (R$)', fontsize=10)
ax1.grid(axis='y', linestyle='--', alpha=0.5)

for barra, pct in zip(barras1, df_produtos['Porcentagem (%)']):
    altura = barra.get_height()
    ax1.text(barra.get_x() + barra.get_width()/2.0, altura, f'{pct:.1f}%', ha='center', va='bottom', fontsize=9, fontweight='bold')

# Gráfico 2: Clientes
barras2 = ax2.bar(df_clientes['Cliente'], df_clientes['Total'], color='lightgreen', edgecolor='black')
ax2.set_title('Quem Gerou Mais Faturamento (Clientes)', fontsize=12, fontweight='bold')
ax2.set_ylabel('Faturamento (R$)', fontsize=10)
ax2.grid(axis='y', linestyle='--', alpha=0.5)

for barra, pct in zip(barras2, df_clientes['Porcentagem (%)']):
    altura = barra.get_height()
    ax2.text(barra.get_x() + barra.get_width()/2.0, altura, f'{pct:.1f}%', ha='center', va='bottom', fontsize=9, fontweight='bold')

# Ajustar o layout antes de salvar ou mostrar
plt.tight_layout()

# PRIMEIRO: Salva o arquivo em alta resolução (evita imagem em branco)
plt.savefig('dashboard_vendas.png', dpi=300, bbox_inches='tight')
print("\n📊 Gráfico exportado com sucesso como 'dashboard_vendas.png'!")

# SEGUNDO: Abre a janela na tela (opcional)
plt.show()

# TERCEIRO: Fecha para limpar a memória
plt.close()
