# =============================================================================
#  Análise Exploratória de Dados — E-commerce Brasileiro (2023–2024)
#  Autor: Luis Miguel C. Silva  |  LinkedIn: https://www.linkedin.com/in/dev-luis-miguel-xz
# =============================================================================
#  Bibliotecas utilizadas:
#    pandas  → manipulação de dados
#    numpy   → cálculos numéricos
#    matplotlib / seaborn → visualizações
# =============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mticker
import seaborn as sns
from datetime import datetime, timedelta
import warnings

warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
#  1. GERAÇÃO DE DADOS SINTÉTICOS
#     (padrões baseados em benchmarks de e-commerce brasileiro)
# ─────────────────────────────────────────────

np.random.seed(42)
N_PEDIDOS = 5_000
N_CLIENTES = 2_000

# Período de análise: jan/2023 – dez/2024
data_inicio = datetime(2023, 1, 1)
datas = [data_inicio + timedelta(days=int(d)) for d in np.random.randint(0, 730, N_PEDIDOS)]

# Categorias e pesos de frequência
CATEGORIAS = ["Eletrônicos", "Moda", "Casa & Jardim", "Esportes", "Beleza", "Livros", "Brinquedos"]
PESOS_CAT  = [0.20, 0.25, 0.15, 0.12, 0.13, 0.08, 0.07]

# Regiões e pesos populacionais aproximados
REGIOES      = ["Sudeste", "Sul", "Nordeste", "Centro-Oeste", "Norte"]
PESOS_REGIAO = [0.52, 0.18, 0.16, 0.08, 0.06]

# Ticket médio (média, desvio padrão) por categoria — R$
TICKET = {
    "Eletrônicos":  (450, 280),
    "Moda":         (120,  75),
    "Casa & Jardim":(200, 140),
    "Esportes":     (180, 110),
    "Beleza":       ( 95,  55),
    "Livros":       ( 45,  22),
    "Brinquedos":   (130,  85),
}

categorias = np.random.choice(CATEGORIAS, N_PEDIDOS, p=PESOS_CAT)
regioes    = np.random.choice(REGIOES,    N_PEDIDOS, p=PESOS_REGIAO)

valores = np.array([
    max(10.0, np.random.normal(*TICKET[cat]))
    for cat in categorias
]).round(2)

# Sazonalidade: novembro (Black Friday) e dezembro sobem ~40 %
meses = np.array([d.month for d in datas])
boost = np.where(np.isin(meses, [11, 12]), 1.40, 1.0)
valores = (valores * boost).round(2)

ids_cliente = np.random.choice(range(1, N_CLIENTES + 1), N_PEDIDOS)
avaliacoes  = np.random.choice([1, 2, 3, 4, 5], N_PEDIDOS, p=[0.05, 0.08, 0.15, 0.35, 0.37])
status      = np.random.choice(
    ["Entregue", "Cancelado", "Em trânsito"],
    N_PEDIDOS,
    p=[0.82, 0.10, 0.08],
)

df = (
    pd.DataFrame({
        "data_pedido": datas,
        "id_cliente":  ids_cliente,
        "categoria":   categorias,
        "regiao":      regioes,
        "valor":       valores,
        "avaliacao":   avaliacoes,
        "status":      status,
    })
    .sort_values("data_pedido")
    .reset_index(drop=True)
)

# Colunas auxiliares de tempo
df["mes_ano"]    = df["data_pedido"].dt.to_period("M")
df["mes"]        = df["data_pedido"].dt.month
df["ano"]        = df["data_pedido"].dt.year
df["trimestre"]  = df["data_pedido"].dt.quarter

print("=" * 55)
print("  ANÁLISE DE E-COMMERCE BRASILEIRO — 2023/2024")
print("=" * 55)
print(f"\n📦  Total de pedidos:   {len(df):,}")
print(f"👥  Clientes únicos:    {df['id_cliente'].nunique():,}")
print(f"💰  Receita total:      R$ {df[df.status == 'Entregue']['valor'].sum():,.2f}")
print(f"🛒  Ticket médio:       R$ {df[df.status == 'Entregue']['valor'].mean():.2f}")
print(f"⭐  Avaliação média:    {df['avaliacao'].mean():.2f} / 5.00")
print(f"❌  Taxa de cancelamento: {(df.status == 'Cancelado').mean():.1%}")

# ─────────────────────────────────────────────
#  2. ANÁLISE EXPLORATÓRIA
# ─────────────────────────────────────────────

df_ok = df[df["status"] == "Entregue"].copy()

# 2.1  Receita mensal
receita_mensal = (
    df_ok.groupby("mes_ano")["valor"]
    .sum()
    .reset_index()
    .rename(columns={"valor": "receita"})
)
receita_mensal["mes_ano_str"] = receita_mensal["mes_ano"].astype(str)

# 2.2  Receita e ticket por categoria
cat_stats = (
    df_ok.groupby("categoria")["valor"]
    .agg(receita="sum", ticket_medio="mean", pedidos="count")
    .sort_values("receita", ascending=False)
    .reset_index()
)

# 2.3  Distribuição regional de pedidos
regional = (
    df_ok.groupby("regiao")
    .agg(pedidos=("valor","count"), receita=("valor","sum"))
    .reset_index()
    .sort_values("receita", ascending=False)
)

# 2.4  Avaliações (somente pedidos entregues)
aval_counts = df_ok["avaliacao"].value_counts().sort_index()

# 2.5  Clientes com maior LTV (lifetime value)
ltv = (
    df_ok.groupby("id_cliente")["valor"]
    .sum()
    .reset_index()
    .rename(columns={"valor": "ltv"})
    .sort_values("ltv", ascending=False)
    .head(10)
)
ltv["id_cliente"] = "Cliente #" + ltv["id_cliente"].astype(str)

# 2.6  Sazonalidade por trimestre
trim_stats = (
    df_ok.groupby(["ano", "trimestre"])["valor"]
    .sum()
    .reset_index()
)
trim_stats["label"] = trim_stats["ano"].astype(str) + " T" + trim_stats["trimestre"].astype(str)

# ─────────────────────────────────────────────
#  3. DASHBOARD DE VISUALIZAÇÕES
# ─────────────────────────────────────────────

PALETTE = {
    "primario":    "#2563EB",
    "secundario":  "#10B981",
    "destaque":    "#F59E0B",
    "cancelado":   "#EF4444",
    "neutro":      "#94A3B8",
    "fundo":       "#F8FAFC",
    "texto":       "#1E293B",
    "texto_muted": "#64748B",
}

CORES_CAT = ["#2563EB","#10B981","#F59E0B","#8B5CF6","#EC4899","#14B8A6","#F97316"]

plt.rcParams.update({
    "font.family":     "DejaVu Sans",
    "font.size":       10,
    "axes.titlesize":  12,
    "axes.titleweight":"bold",
    "axes.titlecolor": PALETTE["texto"],
    "axes.labelcolor": PALETTE["texto_muted"],
    "axes.spines.top":    False,
    "axes.spines.right":  False,
    "axes.spines.left":   True,
    "axes.spines.bottom": True,
    "axes.grid":          True,
    "grid.color":         "#E2E8F0",
    "grid.linewidth":     0.6,
    "xtick.color":        PALETTE["texto_muted"],
    "ytick.color":        PALETTE["texto_muted"],
    "figure.facecolor":   "white",
    "axes.facecolor":     PALETTE["fundo"],
})

fig = plt.figure(figsize=(18, 13), facecolor="white")

# Título geral
fig.text(
    0.5, 0.97,
    "Análise de E-commerce Brasileiro  ·  2023–2024",
    ha="center", va="top",
    fontsize=18, fontweight="bold", color=PALETTE["texto"],
)
fig.text(
    0.5, 0.945,
    f"5.000 pedidos  ·  2.000 clientes  ·  Receita total: R$ {df_ok['valor'].sum():,.0f}  ·  Ticket médio: R$ {df_ok['valor'].mean():.2f}",
    ha="center", va="top",
    fontsize=10, color=PALETTE["texto_muted"],
)

gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.35,
                       top=0.91, bottom=0.07, left=0.07, right=0.97)

# ── Gráfico 1: Receita Mensal ─────────────────────────────────────────────────
ax1 = fig.add_subplot(gs[0, :2])
x_vals = range(len(receita_mensal))
ax1.fill_between(x_vals, receita_mensal["receita"], alpha=0.15, color=PALETTE["primario"])
ax1.plot(x_vals, receita_mensal["receita"], color=PALETTE["primario"], linewidth=2.5, marker="o", markersize=5)

# Destaques de novembro e dezembro (Black Friday)
for i, row in receita_mensal.iterrows():
    if row["mes_ano_str"] in ["2023-11", "2023-12", "2024-11", "2024-12"]:
        ax1.axvspan(i - 0.4, i + 0.4, color=PALETTE["destaque"], alpha=0.12, zorder=0)

ax1.set_title("Receita Mensal — com destaque para sazonalidade (nov/dez)")
ax1.set_ylabel("Receita (R$)")
ax1.set_xticks(x_vals)
ax1.set_xticklabels(receita_mensal["mes_ano_str"], rotation=45, ha="right", fontsize=8)
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R$ {x/1000:.0f}k"))
ax1.annotate("🛒 Black Friday", xy=(10, receita_mensal.iloc[10]["receita"]),
             xytext=(8.5, receita_mensal.iloc[10]["receita"] * 1.08),
             arrowprops=dict(arrowstyle="->", color=PALETTE["destaque"]),
             fontsize=8, color=PALETTE["destaque"])

# ── Gráfico 2: Receita por Categoria ─────────────────────────────────────────
ax2 = fig.add_subplot(gs[0, 2])
bars = ax2.barh(
    cat_stats["categoria"],
    cat_stats["receita"],
    color=CORES_CAT,
    edgecolor="none",
    height=0.6,
)
ax2.set_title("Receita por Categoria")
ax2.set_xlabel("Receita (R$)")
ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R${x/1000:.0f}k"))
ax2.invert_yaxis()
for bar in bars:
    w = bar.get_width()
    ax2.text(w + 500, bar.get_y() + bar.get_height() / 2,
             f"R${w/1000:.0f}k", va="center", fontsize=8, color=PALETTE["texto_muted"])

# ── Gráfico 3: Distribuição Regional ─────────────────────────────────────────
ax3 = fig.add_subplot(gs[1, 0])
ax3.bar(regional["regiao"], regional["pedidos"],
        color=PALETTE["primario"], alpha=0.85, edgecolor="none", width=0.55)
ax3.set_title("Pedidos por Região")
ax3.set_ylabel("Nº de pedidos")
ax3.set_xlabel("")
for i, (_, row) in enumerate(regional.iterrows()):
    ax3.text(i, row["pedidos"] + 15, f"{row['pedidos']:,}",
             ha="center", fontsize=8, color=PALETTE["texto_muted"])

# ── Gráfico 4: Avaliações ─────────────────────────────────────────────────────
ax4 = fig.add_subplot(gs[1, 1])
estrelas = ["★" * i for i in aval_counts.index]
cores_aval = [PALETTE["cancelado"], "#FB923C", PALETTE["destaque"],
              PALETTE["secundario"], "#059669"]
ax4.bar(estrelas, aval_counts.values, color=cores_aval, edgecolor="none", width=0.55)
ax4.set_title(f"Distribuição de Avaliações  (média: {df_ok['avaliacao'].mean():.2f}★)")
ax4.set_ylabel("Quantidade")
for i, v in enumerate(aval_counts.values):
    pct = v / aval_counts.sum() * 100
    ax4.text(i, v + 10, f"{pct:.1f}%", ha="center", fontsize=8, color=PALETTE["texto_muted"])

# ── Gráfico 5: Top 10 Clientes por LTV ───────────────────────────────────────
ax5 = fig.add_subplot(gs[1, 2])
cores_ltv = [PALETTE["primario"] if i == 0 else PALETTE["neutro"] for i in range(len(ltv))]
ax5.barh(ltv["id_cliente"], ltv["ltv"], color=cores_ltv, edgecolor="none", height=0.6)
ax5.set_title("Top 10 Clientes — LTV (R$)")
ax5.set_xlabel("Lifetime Value (R$)")
ax5.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R${x/1000:.1f}k"))
ax5.invert_yaxis()
for bar in ax5.patches:
    w = bar.get_width()
    ax5.text(w + 50, bar.get_y() + bar.get_height() / 2,
             f"R${w:,.0f}", va="center", fontsize=7.5, color=PALETTE["texto_muted"])

# Rodapé
fig.text(0.5, 0.01,
         "Dados sintéticos gerados com numpy/pandas · Projeto de portfólio · github.com/[seu-usuario]",
         ha="center", fontsize=8, color=PALETTE["neutro"])

plt.savefig("/home/claude/ecommerce_brasil/dashboard_ecommerce.png",
            dpi=160, bbox_inches="tight", facecolor="white")
plt.close()
print("\n✅  Dashboard salvo em: dashboard_ecommerce.png")

# ─────────────────────────────────────────────
#  4. RESUMO DE INSIGHTS
# ─────────────────────────────────────────────

print("\n" + "─" * 55)
print("  INSIGHTS PRINCIPAIS")
print("─" * 55)

melhor_cat = cat_stats.iloc[0]
print(f"\n📊  Categoria mais lucrativa: {melhor_cat['categoria']}")
print(f"    Receita: R$ {melhor_cat['receita']:,.2f}  |  {melhor_cat['pedidos']} pedidos")

melhor_regiao = regional.iloc[0]
print(f"\n🗺️   Região com mais pedidos: {melhor_regiao['regiao']}")
print(f"    {melhor_regiao['pedidos']} pedidos  |  Receita: R$ {melhor_regiao['receita']:,.2f}")

mes_top = receita_mensal.loc[receita_mensal["receita"].idxmax()]
print(f"\n📅  Melhor mês: {mes_top['mes_ano_str']}")
print(f"    Receita: R$ {mes_top['receita']:,.2f}")

aval_pos = (df_ok["avaliacao"] >= 4).mean()
print(f"\n⭐  Satisfação: {aval_pos:.1%} das avaliações são 4★ ou 5★")

taxa_cancel = (df["status"] == "Cancelado").mean()
print(f"\n❌  Taxa de cancelamento: {taxa_cancel:.1%}")
print(f"    (benchmark de mercado: ~8–12 %)\n")

print("─" * 55)
print("  FIM DA ANÁLISE  ·  Bons estudos! 🚀")
print("─" * 55)
