import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Painel Econômico — Brasil (BCB)", layout="wide")

@st.cache_data
def carregar_dados():
    df = pd.read_csv("data/processed/indicadores_economicos.csv")
    df["data"] = pd.to_datetime(df["data"])
    return df

df = carregar_dados()

st.title("Panorama Econômico do Brasil (Banco Central)")
st.markdown("Análise histórica da **Inflação (IPCA)**, **Taxa Selic** e **Dólar (PTAX)** a partir de dados públicos do BCB.")

# --- BARRA LATERAL (ELEMENTOS INTERATIVOS) ---
st.sidebar.header("Filtros Interativos")

# Interativo 1: Slider de Período
ano_min, ano_max = int(df["ano"].min()), int(df["ano"].max())
periodo = st.sidebar.slider(
    "Selecione o intervalo de anos:",
    min_value=ano_min,
    max_value=ano_max,
    value=(ano_min, ano_max)
)

# Interativo 2: Caixa de seleção de indicador para análise detalhada
opcoes_indicadores = {
    "IPCA Acumulado 12m (%)": "ipca_12m",
    "Taxa Selic Meta (% a.a.)": "selic_meta",
    "Dólar PTAX Médio (R$)": "dolar_ptax",
    "IPCA Mensal (%)": "ipca_mensal"
}
indicador_label = st.sidebar.selectbox(
    "Escolha o indicador para análise anual:",
    options=list(opcoes_indicadores.keys())
)
indicador_col = opcoes_indicadores[indicador_label]

# Aplica o filtro de período
df_filt = df[df["ano"].between(periodo[0], periodo[1])]

# --- KPIs (MÉTRICAS DE DESTAQUE) ---
ultimo = df_filt.iloc[-1]
col1, col2, col3 = st.columns(3)
col1.metric("Selic Meta (Último mês)", f"{ultimo['selic_meta']:.2f}% a.a.")
col2.metric("IPCA Acumulado 12m", f"{ultimo['ipca_12m']:.2f}%" if pd.notna(ultimo["ipca_12m"]) else "N/A")
col3.metric("Dólar PTAX Médio", f"R$ {ultimo['dolar_ptax']:.2f}")

st.divider()

# --- GRÁFICOS ---
g1, g2 = st.columns(2)

with g1:
    st.subheader("Selic Meta vs. Inflação Acumulada (12m)")
    st.caption("Compara como os juros básicos (Selic) se movimentam em relação à inflação.")
    fig_comp = px.line(
        df_filt.dropna(subset=["ipca_12m"]),
        x="data",
        y=["selic_meta", "ipca_12m"],
        labels={"value": "Taxa (%)", "data": "Data", "variable": "Indicador"}
    )
    st.plotly_chart(fig_comp, use_container_width=True)

with g2:
    st.subheader(f"Média Anual — {indicador_label}")
    st.caption("Agrupamento por ano para facilitar a comparação entre períodos.")
    df_anual = df_filt.groupby("ano", as_index=False)[indicador_col].mean().round(2)
    fig_bar = px.bar(
        df_anual,
        x="ano",
        y=indicador_col,
        text_auto=True,
        labels={"ano": "Ano", indicador_col: indicador_label}
    )
    st.plotly_chart(fig_bar, use_container_width=True)