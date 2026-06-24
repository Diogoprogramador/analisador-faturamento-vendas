# 📊 Analisador de Faturamento de Vendas

Este é um script em Python desenvolvido para a análise rápida de dados de vendas. Ele processa um arquivo de dados no formato CSV para identificar o desempenho de vendas por produto e o faturamento gerado por cada cliente. 

O script exibe relatórios detalhados diretamente no terminal e exporta um gráfico comparativo em formato de imagem (`png`) de forma automatizada.

## 🚀 Funcionalidades

*   **Ranking de Produtos:** Ordena os produtos que mais geraram receita.
*   **Ranking de Clientes:** Identifica os clientes mais valiosos para o negócio.
*   **Cálculo de Share (%):** Mostra o impacto percentual de cada item/cliente no faturamento total geral.
*   **Exportação de Gráficos:** Gera e salva automaticamente um gráfico de barras lado a lado em alta resolução (`dashboard_vendas.png`), sem o risco de gerar imagens em branco.

## 📋 Pré-requisitos e Instalação

Antes de executar o script, certifique-se de ter o Python instalado em sua máquina. Você pode instalar as dependências necessárias rodando o comando abaixo no terminal:

```bash
pip install pandas matplotlib
```

## 🗃️ Estrutura do Arquivo de Entrada (`dados.csv`)

O script espera um arquivo chamado `dados.csv` exatamente na raiz do projeto. O arquivo deve utilizar **ponto e vírgula (`;`)** como separador e conter as seguintes colunas obrigatórias:

```csv
Produto;Cliente;Qtd;Total
Produto A;Cliente X;10;1500.00
Produto B;Cliente Y;5;750.50
Produto A;Cliente Y;2;300.00
```

## 🛠️ Como Executar

1. Certifique-se de que o arquivo `dados.csv` está na mesma pasta do script.
2. Execute o script Python pelo terminal:

```bash
python analise_vendas.py
```

## 📊 Outputs Gerados

1.  **Terminal:** Exibição de tabelas formatadas com os rankings e o anúncio do cliente campeão de faturamento.
2.  **Imagem (`dashboard_vendas.png`):** Um arquivo de imagem contendo dois gráficos de barras que ilustram visualmente a distribuição do faturamento com rótulos percentuais em cada barra.

## ✒️ Autor

*   **Diogo do Nascimento** - *Desenvolvedor do Projeto* 
