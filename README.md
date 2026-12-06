# Clima e inflação alimentar — entregável

Trabalho de grupo de Modelos Longitudinais, Licenciatura em Ciência de Dados, ISCTE, 2026/2027.

## Estrutura

- `relatório/relatório.pdf`: relatório final aprovado para entrega, com quatro páginas de conteúdo e uma de referências.
- `código/trabalho_ML.ipynb`: notebook da análise completa, com comentários nas células Python.
- `relatório/latex/`: fonte LaTeX do relatório e as três figuras necessárias à compilação.
- `resultados/trabalho_ML.html`: exportação do notebook com o código comentado.
- `código/manifesto_fontes.json`: proveniência, versões, ligações e hashes das fontes.
- `dados/fontes_originais/`: apenas os 51 ficheiros originais descarregados da FAOSTAT, CRU-CY e WDI. Não contém CSVs preparados pelo trabalho.
- `resultados/dados_reconstruidos/`: CSVs reconstruídos a partir das fontes, incluindo o painel e as séries mensais e anuais.
- `resultados/processados/` e `resultados/modelacao/`: painel preparado e amostras.
- `resultados/tabelas/` e `resultados/graficos/`: outputs das análises.
- `resultados/verificacao_fontes.json` e `resultados/verificacao_execucao.json`: registos de validação.

## Compilação do relatório

Na pasta `relatório/latex`, executar duas vezes `xelatex -interaction=nonstopmode -halt-on-error relatório.tex`. Requer XeLaTeX, a fonte Liberation Serif e os pacotes LaTeX indicados no preâmbulo.

## Reprodução

Na raiz do projeto, instalar Python 3.12 e executar:

```bash
python -m pip install -r código/requirements.txt
```

Abrir o notebook em Jupyter ou VS Code e executar todas as células por ordem, usando esse ambiente. Pode ser aberto a partir da raiz ou da pasta código. Os CSVs de resultados não são necessários à execução: os dados são reconstruídos antes de qualquer análise. Não é necessário aceder à Internet para recolher dados. Para comprovar a reprodução a partir do zero, mover temporariamente a pasta resultados para outro local e executar o notebook. O notebook recria os diretórios necessários e confere a integridade de cada fonte antes e depois da reconstrução. Não altera os ficheiros em dados/.

A validação do GitHub Actions recompila o LaTeX e confere o relatório publicado. Também executa o notebook sem resultados prévios, compara os CSVs reconstruídos e os principais resultados com os ficheiros de referência e verifica que as fontes continuam inalteradas. A validação publica o notebook executado, o HTML e os registos de execução após os testes de reprodução. Os gráficos são gerados diretamente pelo código, apresentados como outputs PNG incorporados no notebook e exportados para HTML sem referências externas a ficheiros de imagem. O relatório PDF é o artefacto aprovado do commit 3853cbd01e0339d6f69c27b31880650d4364d415.

Fontes: FAOSTAT Consumer Price Indices; CRU-CY v4.10 (Harris et al., 2020, Scientific Data 7, 109, https://doi.org/10.1038/s41597-020-0453-3); World Development Indicators, Banco Mundial. Ver manifesto para URLs e versões.
