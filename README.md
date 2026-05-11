# 📊 Análise de E-commerce Brasileiro — 2023/2024

Projeto de **Análise Exploratória de Dados (EDA)** simulando o comportamento de vendas de um e-commerce brasileiro ao longo de dois anos.

---

## 🎯 Objetivo

Extrair insights de negócio a partir de dados de pedidos — identificando padrões de sazonalidade, categorias mais lucrativas, perfil regional dos clientes e indicadores de satisfação.

---

## 📁 Estrutura do Projeto

```
analise-de-ecommerce
│
├── analise_ecommerce.py       # Script principal de análise
├── dashboard_ecommerce.png    # Dashboard gerado automaticamente
├── requirements.txt           # Dependências Python
└── README.md                  # Este arquivo
```

---

## 🛠️ Tecnologias

| Biblioteca   | Uso                            |
|--------------|--------------------------------|
| `pandas`     | Manipulação e agregação de dados |
| `numpy`      | Geração de dados e cálculos    |
| `matplotlib` | Criação do dashboard           |
| `seaborn`    | Configuração de estilos        |

---

## 🚀 Como Executar

```bash
# 1. Clone o repositório
git clone https://github.com/luismiguelti/analise-ecommerce-brasil.git
cd analise-de-ecommerce

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Execute a análise
python analise_ecommerce.py
```

---

## 📊 O que é Analisado

- **Receita mensal** com destaque para sazonalidade (Black Friday / Natal)
- **Receita por categoria** de produto
- **Distribuição regional** dos pedidos
- **Distribuição de avaliações** dos clientes
- **Top 10 clientes** por Lifetime Value (LTV)
- **KPIs gerais**: ticket médio, taxa de cancelamento, satisfação

---

## 💡 Principais Insights

1. **Sazonalidade clara**: novembro e dezembro apresentam receita ~40% acima da média mensal
2. **Moda lidera em volume**, mas **Eletrônicos** geram maior receita total
3. **Sudeste concentra 52% dos pedidos**, reflexo da distribuição demográfica
4. **72% das avaliações são 4★ ou 5★**, indicando boa satisfação geral
5. **Taxa de cancelamento de ~10%** está dentro do benchmark de mercado

---

## 📌 Contexto

Os dados são **sintéticos**, gerados programaticamente com padrões baseados em benchmarks do e-commerce brasileiro. O objetivo é demonstrar a aplicação de técnicas de EDA em um cenário de negócio real.

---

## 👤 Autor

**Luis Miguel**
[LinkedIn](https://www.linkedin.com/in/dev-luis-miguel-xz/l) · [GitHub](https://github.com/luismiguelti)

---

*Projeto desenvolvido para portfólio. Fique à vontade para usar, adaptar e melhorar!*
