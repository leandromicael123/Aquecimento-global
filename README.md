# Clima e inflação alimentar

Trabalho de grupo de Modelos Longitudinais, Licenciatura em Ciência de Dados, ISCTE, 2026/2027.

## Objetivo

Analisar a relação entre clima e inflação alimentar num painel mensal de 15 países (fevereiro de 2000 a dezembro de 2025) e avaliar a previsão da inflação alimentar no Níger em 2025.

## Grupo

Leandro Bernardo, Tiago Oeber da Fonseca, Paula Relvas, Pedro Gonçalves e Inês Alves Poeira.

## Dados

4 665 observações país–mês. A inflação alimentar provém da FAOSTAT, as variáveis económicas do WDI e os indicadores climáticos do CRU-CY. As fontes, o dicionário e os dados de entrada estão em [dados/originais](dados/originais/) e [dados/reproducao](dados/reproducao/). O painel processado está em [dados/processados](dados/processados/).

## Análise

| Notebook | Conteúdo |
|---|---|
| [01](notebooks/01_preparacao_e_qualidade.ipynb) | Preparação, qualidade e estrutura do projeto |
| [02](notebooks/02_exploracao_visual.ipynb) | Estatísticas descritivas e trajetórias |
| [03](notebooks/03_diagnosticos_e_alteracoes.ipynb) | Sazonalidade, dependência temporal e extremos |
| [04](notebooks/04_modelos_painel.ipynb) | Pooled OLS, FE, RE, R² parcial e sensibilidades |
| [05](notebooks/05_sarima_diagnostico.ipynb) | Seleção do Níger e identificação SARIMA |
| [06](notebooks/06_sarima_estimacao_previsao.ipynb) | Estimação, validação, teste e contexto de 2025 |

O código auxiliar está em `scripts/`, os testes em `tests/` e os resultados em `resultados/tabelas/` e `resultados/graficos/`.

Sínteses: [Parte 1](relatorio/parte1.md) e [Parte 2](relatorio/parte2.md). Documentação: [decisões metodológicas](docs/decisoes_metodologicas.md), [cobertura do enunciado](docs/cobertura_enunciado.md), [validação](docs/validacao.md) e [utilização de IA](docs/uso_ia.md).

## Execução

Python 3.12. Na raiz do projeto, em PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts\verificar_reproducao.py
.\.venv\Scripts\python.exe scripts\reexecutar.py
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Em Linux/macOS, substituir o caminho do interpretador por `.venv/bin/python`. Os notebooks também podem ser abertos e executados individualmente pela ordem indicada. O registo de execução em `resultados/verificacao_execucao.json` identifica a versão dos notebooks e scripts efetivamente executados; deve ser atualizado após alterações.

O [relatório final em LaTeX](relatorio/Relatorio_Overleaf.tex) está em `relatorio/`, com [instruções de compilação](relatorio/README.md) e geração de figuras a partir dos CSV. A versão pública omite os números de estudante; o PDF de submissão foi preparado separadamente. As versões anteriores estão em [relatorio/historico](relatorio/historico/).
