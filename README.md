# 🚗 Painel de Sinistros

Dashboard que transforma o histórico de sinistros em indicadores para a gestão da carteira.

👉 **[Abrir a demonstração](https://paulohbraga90.github.io/painel-de-sinistros/)**

> 🧪 **Todos os dados são fictícios:** 5.000 sinistros, veículos, placas, oficinas e nomes gerados para demonstração.

## 🎯 Que problema resolve

Responde perguntas como: quanto da mensalidade vira sinistro pago? Onde e quando os sinistros acontecem? Quais oficinas concentram custo?

## ✨ O que tem no painel

| Aba | Conteúdo |
|---|---|
| 🧭 Visão geral | Sinistralidade e indicadores principais |
| 📈 Evolução | Como os números mudam mês a mês |
| 🗺️ Geografia | Distribuição por estado |
| ⚙️ Operação | Prazos e desempenho |
| 🛡️ Sinistralidade | Mensalidade de equilíbrio, com valores ajustáveis |
| 📋 Tabelas | Dados detalhados |

Há filtros por período, tipo de sinistro, status, estado, plano, marca e oficina.

## 🚀 Como gerar de novo

Só é necessário se você mudar os dados. Requer Python com `pandas` e `openpyxl`.

```
python build_data.py
python assemble.py
```

## 📁 Arquivos

| Arquivo | Para quê |
|---|---|
| `index.html` | O painel pronto |
| `template.html` | Tela e gráficos, sem os dados |
| `build_data.py` | Lê `dados/` e gera `data.json` |
| `assemble.py` | Junta `template.html` e `data.json` |
| `dados/` | Base fictícia |

## 🛠️ Tecnologias

HTML, CSS e JavaScript sem bibliotecas externas (as fontes vêm do Google Fonts) e Python para preparar os dados.
