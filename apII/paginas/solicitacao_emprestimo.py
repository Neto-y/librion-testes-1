import streamlit as st
import pandas as pd
from datetime import date
from dados_experimentais import obter_livros, criar_emprestimos, gerar_novo_emprestimo

st.set_page_config(
    page_title="Solicitação de Empréstimo",
    page_icon="📖",
    layout="wide"
)

# Inicialização do estado
if "livros" not in st.session_state:
    st.session_state["livros"] = obter_livros()

if "emprestimos" not in st.session_state:
    st.session_state["emprestimos"] = criar_emprestimos()

df_livros = st.session_state["livros"]
df_emprestimos = st.session_state["emprestimos"]

st.title("📖 Solicitação de Empréstimo de Livro")

with st.form("form_solicitacao", clear_on_submit=True):
    usuario = st.text_input("Seu nome")

    livro_id = st.selectbox(
        "Livro disponível",
        options=df_livros["id"],
        format_func=lambda x: f"{df_livros.loc[df_livros['id'] == x, 'titulo'].values[0]} "
                              f"({df_livros.loc[df_livros['id'] == x, 'autor'].values[0]})"
    )

    data_devolucao = st.date_input(
        "Data prevista para devolução",
        min_value=date.today()
    )

    solicitar = st.form_submit_button("Solicitar empréstimo")

    if solicitar:
        ja_emprestado = (
            (df_emprestimos["livro_id"] == livro_id)
            & (df_emprestimos["status"] == "Emprestado")
        ).any()

        if ja_emprestado:
            st.error("❌ Este livro já está emprestado.")
        else:
            livro = df_livros[df_livros["id"] == livro_id].iloc[0]
            novo = gerar_novo_emprestimo(df_emprestimos, livro, usuario, data_devolucao)

            st.session_state["emprestimos"] = pd.concat(
                [df_emprestimos, pd.DataFrame([novo])],
                ignore_index=True
            )

            st.success("📚 Empréstimo solicitado com sucesso!")
