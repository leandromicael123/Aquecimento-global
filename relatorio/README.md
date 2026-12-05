# Relatório final

O ficheiro [Relatorio_Overleaf.tex](Relatorio_Overleaf.tex) corresponde à revisão com R² parcial, erros-padrão Driscoll–Kraay e contexto SIMA/PAM. A versão pública omite os números de estudante; a versão de submissão ao Moodle inclui a identificação completa.

## Compilação

A partir da raiz do repositório, com as dependências Python instaladas:

```powershell
python relatorio/gerar_figuras.py
cd relatorio
xelatex Relatorio_Overleaf.tex
xelatex Relatorio_Overleaf.tex
```

É necessário XeLaTeX e a fonte Liberation Serif. Os gráficos são gerados a partir dos CSV guardados no projeto, sem reestimar os modelos. O PDF público compilado ainda não está guardado neste ramo.

Para recalcular o R² parcial: `python scripts/r2_parcial.py` na raiz do projeto. Para a execução integral, seguir o [README principal](../README.md).
