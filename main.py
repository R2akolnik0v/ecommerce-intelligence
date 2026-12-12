from src.src.database import salvar_no_banco
from src.src.extract import carregar_dados
from src.src.clean import limpar_dados
from pathlib import Path
from src.src.analyze_orders import analisar_vendas
from pathlib import Path
from src.src.database import consultar_banco, consultar_top_paises, consultar_top_produtos
from src.src.analyze_orders import analisar_vendas
from src.src.clean import limpar_dados
from src.src.extract import carregar_dados

# Extrair dados originais
df = carregar_dados()

# Limpar dados
df_limpo = limpar_dados(df)

# Mostrar resultados
print("\n--- RESULTADO DA LIMPEZA ---")
print(f"Registros originais: {len(df)}")
print(f"Registros após limpeza: {len(df_limpo)}")
print(f"Registros removidos: {len(df) - len(df_limpo)}")

print("\nPrévia dos dados limpos:")
print(df_limpo.head())

# Salvar dados tratados
PASTA_PROCESSADOS = Path(__file__).resolve().parent / "processed"
PASTA_PROCESSADOS.mkdir(parents=True, exist_ok=True)

ARQUIVO_SAIDA = PASTA_PROCESSADOS / "online_retail_clean.csv"

df_limpo.to_csv(ARQUIVO_SAIDA, index=False, encoding="utf-8-sig")

print(f"\nDados limpos salvos em: {ARQUIVO_SAIDA}")

# Analisar dados de vendas
resultados = analisar_vendas(df_limpo)

print("\n========== ANÁLISE DE VENDAS ==========")

print(f"Faturamento total: £{resultados['faturamento_total']:,.2f}")

print(f"Quantidade vendida: {resultados['quantidade_vendida']:,}")

print(f"Total de pedidos: {resultados['total_pedidos']:,}")

print(f"Ticket médio: £{resultados['ticket_medio']:,.2f}")

print("\n10 países com maior faturamento:")
print(resultados["faturamento_por_pais"])

print("\n10 produtos mais vendidos:")
print(resultados["produtos_mais_vendidos"])

# Salvar dados no banco SQLite
salvar_no_banco(df_limpo)

from src.src.database import (
    consultar_banco,
    consultar_top_paises,
    consultar_top_produtos,
    consultar_resumo_comercial
)

consultar_banco()
consultar_top_paises()
consultar_top_produtos()
consultar_resumo_comercial()