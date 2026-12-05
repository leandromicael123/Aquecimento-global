# Validação e reprodução

| Verificação | Localização |
|---|---|
| Integridade das 51 fontes e reconstrução offline | `scripts/verificar_reproducao.py`, `dados/reproducao/` |
| Chave país–mês, duplicados, omissos, grelha temporal, variáveis anuais e junções | Notebook 01; `scripts/preparacao.py`; testes |
| Amostras comuns, posto da matriz e Hausman | `scripts/modelos_painel.py`; notebook 04 |
| Equivalência FWL, inferência Driscoll–Kraay e exclusão de países | `scripts/auditoria.py`; notebook 04 |
| R² parcial e EP Driscoll–Kraay do FE principal | `scripts/r2_parcial.py`; notebook 04; `16_r2_parcial.csv` |
| Desfasamentos dentro de cada país e assimetria | `scripts/desfasamentos.py`, `scripts/sensibilidades_temperatura.py` |
| Validação temporal, métricas e resíduos | Notebooks 05 e 06 |
| Execução integral e registo de falhas | `scripts/reexecutar.py`, `resultados/verificacao_execucao.json` |

O registo existente de execução integral é de 28/11/2026 e antecede as alterações posteriores do repositório. Para validar a versão corrente, executar os comandos do README e conferir os hashes atualizados. Os registos anteriores não são apresentados como uma execução desta revisão.

A [auditoria original](historico/auditoria_codigo.md) conserva os 16 pontos de verificação, os resultados, as fontes técnicas e as limitações. Os testes automatizados verificam casos concretos; não substituem a avaliação dos pressupostos estatísticos.
