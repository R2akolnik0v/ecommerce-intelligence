
import pandas as pd


def analisar_vendas(df: pd.DataFrame) -> dict:
    """Gera indicadores gerais de vendas."""

    faturamento_total = df["Revenue"].sum()

    quantidade_vendida = df["Quantity"].sum()

    total_pedidos = df["InvoiceNo"].nunique()

    ticket_medio = faturamento_total / total_pedidos

    faturamento_por_pais = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    produtos_mais_vendidos = (
        df.groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    return {
        "faturamento_total": faturamento_total,
        "quantidade_vendida": quantidade_vendida,
        "total_pedidos": total_pedidos,
        "ticket_medio": ticket_medio,
        "faturamento_por_pais": faturamento_por_pais,
        "produtos_mais_vendidos": produtos_mais_vendidos,
    }
