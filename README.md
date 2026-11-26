# Panorama Econômico do Brasil (2000–2026)

Dashboard interativo desenvolvido em Python para análise exploratória dos principais indicadores macroeconômicos do Brasil — **Inflação (IPCA)**, **Taxa Selic** e **Dólar (PTAX)** — utilizando dados públicos oficiais do Banco Central do Brasil.

## 1. Tema e Justificativa
O tema de **Economia e Finanças** foi escolhido por impactar diretamente o cotidiano, o poder de compra e o planejamento financeiro da população brasileira. Compreender como a taxa básica de juros (Selic), a inflação (IPCA) e a taxa de câmbio (Dólar) se comportam ao longo das últimas décadas permite informar o público geral e apoiar análises sobre ciclos econômicos, crises e políticas monetárias.

## 2. Fonte de Dados (API)
Os dados são coletados diretamente da **API Pública do Sistema Gerenciador de Séries Temporais (SGS) do Banco Central do Brasil (BCB)**:
- **Documentação/Base:** `https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados`
- **Período analisado:** Janeiro de 2000 a Novembro de 2026.

**Séries coletadas:**
- **IPCA (Código 433):** Variação mensal do Índice Nacional de Preços ao Consumidor Amplo (% a.m.).
- **Taxa Selic Meta (Código 432):** Taxa básica de juros definida pelo Copom (% a.a.).
- **Dólar PTAX Venda (Código 1):** Cotação oficial de venda do dólar comercial (R$).

**Processamento realizado:**
Os dados brutos (`.json`) são armazenados localmente em `data/raw/`. Em seguida, o script de processamento converte datas e valores numéricos, agrega as séries diárias (Selic e Dólar) para média mensal, realiza o cruzamento temporal dos três indicadores e calcula o **IPCA acumulado em 12 meses** (juros compostos), salvando a base tratada em `data/processed/indicadores_economicos.csv`.

## 3. Perguntas-Chave Respondidas pelo Dashboard
1. Como a Taxa Selic reagiu aos períodos de alta ou queda da inflação (IPCA acumulado em 12 meses) entre 2000 e 2026?
2. Quais anos apresentaram as maiores médias anuais de inflação, juros e cotação do dólar?
3. Como evoluíram os indicadores econômicos em recortes específicos de tempo escolhidos pelo usuário?

## 4. Estrutura do Projeto
```text
├── data/
│   ├── raw/                  # Dados brutos em JSON coletados da API do BCB
│   └── processed/            # Base tratada em CSV pronta para o dashboard
├── src/
│   ├── coleta.py             # Script de consumo da API do Banco Central
│   └── processamento.py      # Script de limpeza, agregação e cálculo do IPCA 12m
├── app.py                    # Aplicação do dashboard interativo (Streamlit + Plotly)
├── requirements.txt          # Dependências do projeto
└── README.md                 # Documentação do projeto