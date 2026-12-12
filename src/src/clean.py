
import pandas as pd


def limpar_dados(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpa os dados de vendas:
    - Remove linhas duplicadas.
    - Remove registros sem informações essenciais.
    - Remove quantidades e preços inválidos.
    - Calcula a receita de cada venda.
    """

    df = df.copy()

    # Remover linhas duplicadas
    df = df.drop_duplicates()

    # Remover registros sem informações essenciais
    df = df.dropna(
        subset=["InvoiceNo", "StockCode", "Quantity", "UnitPrice"]
    )

    # Garantir que quantidade e preço sejam numéricos
    df["Quantity"] = pd.to_numeric(
        df["Quantity"], errors="coerce"
    )

    df["UnitPrice"] = pd.to_numeric(
        df["UnitPrice"], errors="coerce"
    )

    # Remover valores inválidos
    df = df.dropna(subset=["Quantity", "UnitPrice"])

    # Manter apenas vendas positivas
    df = df[
        (df["Quantity"] > 0) &
        (df["UnitPrice"] > 0)
    ]

    # Calcular receita
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    return df
