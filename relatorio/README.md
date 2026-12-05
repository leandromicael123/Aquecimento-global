# Relatório final

O [relatório em LaTeX](Relatorio_Overleaf.tex) utiliza as figuras em PDF desta pasta. A versão pública omite os números de estudante. A versão de submissão ao Moodle inclui a identificação completa.

As sínteses da [Parte 1](parte1.md) e da [Parte 2](parte2.md) descrevem os resultados. A análise e o cálculo do R² parcial estão no [notebook](../trabalho_ML.ipynb).

Para a entrega, colocar o ficheiro local `autores.tex` com o bloco de identificação completo na mesma pasta do `.tex`, e compilar duas vezes com XeLaTeX. O ficheiro é ignorado pelo Git, para não publicar números de estudante. Na sua ausência, é gerada a versão pública.

O registo de execução de 5/12/2026 confirma 84 células de código sem erros. A versão de `linearmodels` indicada nas dependências coincide com a utilizada nessa execução.

Para regenerar a Figura 3 a partir das previsões arquivadas, executar `python relatorio/gerar_figura_3.py` na raiz do repositório, após instalar as dependências. A figura compara o observado, M1 (IP 95%) e M6; não reestima modelos.
