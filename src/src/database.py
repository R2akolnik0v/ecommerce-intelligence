
import sqlite3
from pathlib import Path

import pandas as pd

# Localizar a raiz do projeto
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Caminho do banco de dados
DB_PATH = PROJECT_DIR / "processed" / "sales.db"


def salvar_no_banco(df: pd.DataFrame) -> None:
    """Salva os dados tratados em um banco SQLite."""

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conexao:
        df.to_sql("vendas", conexao, if_exists="replace", index=False)

    print(f"Dados salvos no banco: {DB_PATH}")

def consultar_banco():
    with sqlite3.connect(DB_PATH) as conexao:
        resultado = pd.read_sql_query(
            "SELECT COUNT(*) AS total_registros FROM vendas",
            conexao
        )
    print(resultado)


def consultar_top_paises():
    query = """
    SELECT
        Country,
        ROUND(SUM(Revenue), 2) AS faturamento
    FROM vendas
    GROUP BY Country
    ORDER BY faturamento DESC
    LIMIT 10;
    """

    with sqlite3.connect(DB_PATH) as conexao:
        resultado = pd.read_sql_query(query, conexao)

    print("\n--- TOP 10 PAÍSES POR FATURAMENTO (SQL) ---")
    print(resultado)

def consultar_top_produtos():
    query = """
    SELECT
        Description,
        SUM(Quantity) AS quantidade_vendida
    FROM vendas
    WHERE Description IS NOT NULL
    GROUP BY Description
    ORDER BY quantidade_vendida DESC
    LIMIT 10;
    """

    with sqlite3.connect(DB_PATH) as conexao:
        resultado = pd.read_sql_query(query, conexao)

    print("\n--- TOP 10 PRODUTOS MAIS VENDIDOS (SQL) ---")
    print(resultado)

def consultar_resumo_comercial():
    query_mensal = """
    SELECT
        strftime('%Y-%m', InvoiceDate) AS mes,
        ROUND(SUM(Revenue), 2) AS faturamento
    FROM vendas
    GROUP BY mes
    ORDER BY mes;
    """

    query_clientes = """
    SELECT
        CustomerID,
        ROUND(SUM(Revenue), 2) AS faturamento
    FROM vendas
    WHERE CustomerID IS NOT NULL
    GROUP BY CustomerID
    ORDER BY faturamento DESC
    LIMIT 10;
    """

    with sqlite3.connect(DB_PATH) as conexao:
        vendas_mensais = pd.read_sql_query(query_mensal, conexao)
        melhores_clientes = pd.read_sql_query(query_clientes, conexao)

    print("\n--- FATURAMENTO MENSAL (SQL) ---")
    print(vendas_mensais)

    print("\n--- TOP 10 CLIENTES (SQL) ---")
    print(melhores_clientes)