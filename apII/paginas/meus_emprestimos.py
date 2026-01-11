import streamlit as st
from dados_experimentais import criar_emprestimos

st.set_page_config(
    page_title="Meus Empréstimos",
    page_icon="👤",
    layout="wide"
)

if "emprestimos" not in st.session_state:
    st.session_state["emprestimos"] = criar_emprestimos()

df_emprestimos = st.session_state["emprestimos"]

st.title("👤 Meus Empréstimos")

usuario = st.text_input("Informe seu nome")

df_usuario = df_emprestimos.copy()

if usuario:
    df_usuario = df_usuario[
        df_usuario["usuario"].str.contains(usuario, case=False, na=False)
    ]

if df_usuario.empty:
    st.info("Nenhum empréstimo encontrado.")
else:
    for _, row in df_usuario.iterrows():
        with st.container(border=True):
            st.markdown(f"**📘 {row['titulo']}** — *{row['autor']}*")
            st.write(f"📅 Empréstimo: {row['data_emprestimo']}")
            st.write(f"⏳ Devolução prevista: {row['data_devolucao']}")
            st.write(f"📌 Status: **{row['status']}**")

            if row["status"] == "Emprestado":
                if st.button(f"Devolver livro (ID {row['id']})"):
                    st.session_state["emprestimos"].loc[
                        st.session_state["emprestimos"]["id"] == row["id"],
                        "status"
                    ] = "Devolvido"
                    st.experimental_rerun()
