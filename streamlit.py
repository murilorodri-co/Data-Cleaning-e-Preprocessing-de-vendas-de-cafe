import streamlit as st
import pandas as pd
import time

st.set_page_config(
    page_title="Projeto limpeza de dados",
    page_icon="☕"
)

st.title("💬 Projeto de Limpeza de Dados - Dataset vendas loja de café")

dataset_path = "dirty_cafe_sales.csv"
if "df" not in st.session_state:
    df = pd.read_csv(dataset_path)
    st.session_state.df = df.copy()
    st.session_state.df_original = df.copy()
else:
    df = st.session_state.df

st.write("### Dataset original")
st.dataframe(st.session_state.df_original.head(6))

steps = [
    "Padronizar colunas de texto",
    "Converter 'Transaction Date'",
    "Converter colunas numéricas",
    "Preencher valores ausentes",
    "Remover duplicatas",
    "Remover linhas com 'Error' ou 'Nan'",
    "Substituir 'unknown' por 'Desconhecido'"
]

for i, step in enumerate(steps):
    key = f"step_{i+1}_done"
    if key not in st.session_state:
        st.session_state[key] = False

for i, step in enumerate(steps):
    key = f"step_{i+1}_done"
    enabled = i == 0 or st.session_state[f"step_{i}_done"]
    button_label = f"{i+1}️⃣ {step} ✅" if st.session_state[key] else f"{i+1}️⃣ {step}"

    with st.container():
        if enabled:
            if st.button(button_label, key=f"btn_{i+1}"):
                with st.spinner(f"Executando etapa {i+1}..."):
                    time.sleep(0.8)

                    if i == 0:
                        text_cols = ['Transaction ID', 'Item', 'Quantity', 'Price Per Unit', 
                                    'Total Spent', 'Payment Method', 'Location', 'Transaction Date']
                        df_before = df[text_cols].copy()
                        for col_name in text_cols:
                            df[col_name] = df[col_name].astype(str).str.strip().str.title()
                        st.session_state.alterados_total = (df[text_cols] != df_before).sum().sum()
                        st.write(f"Valores alterados nas colunas de texto: {st.session_state.alterados_total}")
                        st.dataframe(df[text_cols].head(6))
                    elif i == 1:
                        df['Transaction Date'] = pd.to_datetime(df['Transaction Date'], errors='coerce')
                        st.write("Coluna 'Transaction Date' convertida!")
                        st.dataframe(df[['Transaction Date']].head(6))
                    elif i == 2:
                        num_cols = ['Quantity', 'Price Per Unit', 'Total Spent']
                        for col_name in num_cols:
                            df[col_name] = pd.to_numeric(df[col_name], errors='coerce')
                        st.write(f"Colunas numéricas convertidas: {num_cols}")
                        st.dataframe(df[num_cols].head(6))
                    elif i == 3:
                        st.session_state.valores_ausentes = df.isnull().sum().sum()
                        df = df.fillna("Não Informado")
                        st.write(f"Valores tratados (NaN preenchidos): {st.session_state.valores_ausentes}")
                        st.dataframe(df.head(6))
                    elif i == 4:
                        st.session_state.duplicatas = df.duplicated().sum()
                        df = df.drop_duplicates()
                        st.write(f"Duplicatas removidas: {st.session_state.duplicatas}")
                        st.dataframe(df.head(6))
                    elif i == 5:
                        linhas_antes = df.shape[0]
                        df = df[~df.astype(str).apply(lambda row: row.str.contains("Error|Nan", case=False)).any(axis=1)]
                        st.session_state.linhas_deletadas = linhas_antes - df.shape[0]
                        st.write(f"Valores excluídos (linhas com 'Error' ou 'Nan'): {st.session_state.linhas_deletadas}")
                        st.dataframe(df.head(6))
                    elif i == 6:
                        st.session_state.valores_unknown = df.applymap(lambda x: str(x).lower() == "unknown").sum().sum()
                        df = df.applymap(lambda x: "Desconhecido" if str(x).lower() == "unknown" else x)
                        st.write(f"Valores tratados ('unknown' substituídos): {st.session_state.valores_unknown}")
                        st.dataframe(df.head(6))

                    st.session_state.df = df
                    st.session_state[key] = True

progress = sum([st.session_state[f"step_{i+1}_done"] for i in range(len(steps))]) / len(steps)
st.progress(progress)

if all([st.session_state[f"step_{i+1}_done"] for i in range(len(steps))]):
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        "📥 Baixar dataset limpo",
        data=csv,
        file_name="dataset_limpo.csv",
        mime="text/csv"
    )
else:
    st.info("Complete todas as etapas acima para liberar o download do dataset limpo.")