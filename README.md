# Clima e inflação alimentar

Trabalho de grupo de Modelos Longitudinais, Licenciatura em Ciência de Dados, ISCTE, 2026/2027.

## Objetivo

Analisar a relação entre clima e inflação alimentar num painel mensal de 15 países (fevereiro de 2000 a dezembro de 2025) e avaliar a previsão da inflação alimentar no Níger em 2025.

## Grupo

Leandro Bernardo, Tiago Oeber da Fonseca, Paula Relvas, Pedro Gonçalves e Inês Alves Poeira.

## Dados

4 665 observações país–mês. A inflação alimentar provém da FAOSTAT, as variáveis económicas do WDI e os indicadores climáticos do CRU-CY. As fontes, o dicionário e os dados de entrada estão em [dados/originais](dados/originais/) e [dados/reproducao](dados/reproducao/). O painel processado está em [dados/processados](dados/processados/).

## Estrutura

| Pasta ou ficheiro | Conteúdo |
|---|---|
| [trabalho_ML.ipynb](trabalho_ML.ipynb) | Análise completa. As etapas 01 a 03 preparam e exploram os dados, a 04 estima os modelos de painel e as etapas 05 e 06 identificam e estimam o SARIMA. |
| [dados/](dados/) | Dados de entrada, painel preparado, amostras e fontes para reprodução. |
| [codigo/](codigo/) | Funções chamadas pelo notebook, testes e comandos de reprodução. |
| [resultados/](resultados/) | Tabelas, figuras e registo de execução. |
| [relatorio/](relatorio/) | Relatório LaTeX, sínteses das duas partes e documentação metodológica. |

## Execução

Python 3.12. Na raiz do projeto, em PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe codigo\verificar_reproducao.py
.\.venv\Scripts\python.exe codigo\reexecutar.py
.\.venv\Scripts\python.exe -m unittest discover -s codigo -v
```

Em Linux/macOS, substituir o caminho do interpretador por `.venv/bin/python`. Para executar no Jupyter, abrir `trabalho_ML.ipynb` na raiz e correr todas as células. O registo em `resultados/verificacao_execucao.json` identifica a versão executada.

O [relatório final em LaTeX](relatorio/Relatorio_Overleaf.tex) está em `relatorio/`, com [instruções de compilação](relatorio/README.md) e geração de figuras a partir dos CSV. A versão pública omite os números de estudante; o PDF de submissão foi preparado separadamente. As versões anteriores estão em [relatorio/historico](relatorio/historico/).
