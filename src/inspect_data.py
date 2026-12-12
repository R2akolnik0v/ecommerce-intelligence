
from pathlib import Path

import pandas as pd


DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def inspect_dataset(file_path):
    print("\n" + "=" * 70)
    print(f"ARQUIVO: {file_path.name}")
    print("=" * 70)

    df = pd.read_csv(file_path)

    print(f"Quantidade de linhas: {len(df)}")
    print(f"Quantidade de colunas: {len(df.columns)}")

    print("\nCOLUNAS:")
    print(df.columns.tolist())

    print("\nTIPOS DE DADOS:")
    print(df.dtypes)

    print("\nVALORES AUSENTES:")
    print(df.isnull().sum())

    print(f"\nLINHAS DUPLICADAS: {df.duplicated().sum()}")

    print("\nPRIMEIRAS 3 LINHAS:")
    print(df.head(3).to_string(index=False))


def main():
    csv_files = sorted(DATA_DIR.glob("*.csv"))

    if not csv_files:
        print("Nenhum arquivo CSV encontrado.")
        return

    print(f"Total de arquivos encontrados: {len(csv_files)}")

    for file_path in csv_files:
        try:
            inspect_dataset(file_path)
        except Exception as error:
            print(f"Erro ao analisar {file_path.name}: {error}")



if __name__ == "__main__":
    main()
