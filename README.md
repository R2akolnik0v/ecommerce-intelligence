# E-commerce Intelligence

Projeto de análise de dados desenvolvido em Python, com foco na transformação de dados brutos de e-commerce em informações estruturadas e indicadores de negócio.

O projeto explora desempenho de vendas, comportamento de clientes e operações de entrega por meio de processos de extração, limpeza, tratamento e análise de dados.

## Sobre o Projeto

O projeto utiliza duas bases de dados de comércio eletrônico:

- **Olist Brazilian E-Commerce Dataset:** utilizada para analisar pedidos, vendedores, produtos, pagamentos, avaliações de clientes e desempenho das entregas.
- **Online Retail Dataset:** utilizada para analisar transações comerciais, faturamento, produtos e países.

O objetivo é desenvolver um fluxo prático de análise de dados, desde a obtenção dos dados brutos até a geração de informações relevantes para o negócio.

## Tecnologias Utilizadas

- Python 3.10
- Pandas
- SQLite
- PyCharm
- Git e GitHub

## Estrutura do Projeto

```text
ecommerce-intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   └── src/
│       ├── analyze_orders.py
│       ├── clean.py
│       ├── database.py
│       └── extract.py
│
├── main.py
├── .gitignore
└── README.md
```

## Processamento e Análise

O projeto possui scripts voltados para:

- Inspeção e compreensão da estrutura dos conjuntos de dados.
- Extração e organização das informações.
- Limpeza e preparação dos dados para análise.
- Análise de pedidos e desempenho de vendas.
- Geração de indicadores e resultados analíticos.
- Preparação dos dados para armazenamento em banco de dados.

## Resultados — Online Retail

A análise da base Online Retail apresentou os seguintes indicadores:

| Indicador | Resultado |
|---|---:|
| Faturamento total | £10.642.110,80 |
| Quantidade total vendida | 5.572.420 |
| Total de pedidos | 19.960 |
| Ticket médio | £533,17 |
| Registros após limpeza | 524.878 |

Esses indicadores permitem compreender o desempenho comercial e servem como base para análises mais aprofundadas.

## Análise de Desempenho das Entregas

A base Olist também é utilizada para investigar o desempenho operacional das entregas, incluindo:

- Atrasos por categoria de produto.
- Evolução mensal dos atrasos.
- Desempenho de entrega por vendedor.
- Indicadores de desempenho operacional.

## Disponibilidade dos Dados

Os arquivos originais e os dados processados não são enviados ao repositório, evitando o armazenamento de arquivos muito grandes.

O arquivo `.gitignore` define quais arquivos e pastas locais devem ser excluídos do controle de versão.

## Objetivos do Projeto

Este projeto faz parte do meu portfólio de análise de dados e demonstra conhecimentos práticos em:

- Extração e manipulação de dados.
- Limpeza e preparação de dados.
- Análise exploratória de dados.
- Construção de indicadores de negócio.
- Desenvolvimento de fluxos de análise utilizando Python.

---

**Autor:** Alex Antonio de oliveira junior 

**Repositório:** [E-commerce Intelligence](https://github.com/R2akolnik0v/ecommerce-intelligence)