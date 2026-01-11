import pandas as pd
from datetime import date

def obter_livros():
    return pd.DataFrame([
        {"id": 1, "titulo": "1984", "autor": "George Orwell"},
        {"id": 2, "titulo": "Orgulho e Preconceito", "autor": "Jane Austen"},
        {"id": 3, "titulo": "O Hobbit", "autor": "J.R.R. Tolkien"},
        {"id": 4, "titulo": "O Grande Gatsby", "autor": "F. Scott Fitzgerald"},
    ])

def criar_emprestimos():
    return pd.DataFrame(columns=[
        "id",
        "livro_id",
        "titulo",
        "autor",
        "usuario",
        "data_emprestimo",
        "data_devolucao",
        "status",
    ])

def gerar_novo_emprestimo(df, livro, usuario, data_devolucao):
    novo_id = int(df["id"].max()) + 1 if not df.empty else 1

    return {
        "id": novo_id,
        "livro_id": livro["id"],
        "titulo": livro["titulo"],
        "autor": livro["autor"],
        "usuario": usuario,
        "data_emprestimo": date.today(),
        "data_devolucao": data_devolucao,
        "status": "Emprestado",
    }
