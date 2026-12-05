# Validação e reprodução

| Verificação | Localização |
|---|---|
| Integridade das 51 fontes e reconstrução offline | `codigo/verificar_reproducao.py`, `dados/reproducao/` |
| Chave país–mês, duplicados, omissos, grelha temporal, variáveis anuais e junções | etapa 01; `codigo/preparacao.py`; testes |
| Amostras comuns, posto da matriz e Hausman | `codigo/modelos_painel.py`; etapa 04 |
| Equivalência FWL, inferência Driscoll–Kraay e exclusão de países | `codigo/auditoria.py`; etapa 04 |
| R² parcial e EP Driscoll–Kraay do FE principal | `codigo/r2_parcial.py`; etapa 04; `16_r2_parcial.csv` |
| Desfasamentos dentro de cada país e assimetria | `codigo/desfasamentos.py`, `codigo/sensibilidades_temperatura.py` |
| Validação temporal, métricas e resíduos | Etapas 05 e 06 |
| Execução integral e registo de falhas | `codigo/reexecutar.py`, `resultados/verificacao_execucao.json` |

O registo em `resultados/verificacao_execucao.json` identifica o notebook executado, as versões das bibliotecas e os hashes do código.

A [auditoria original](historico/auditoria_codigo.md) conserva os 16 pontos de verificação, os resultados, as fontes técnicas e as limitações. Os testes automatizados verificam casos concretos; não substituem a avaliação dos pressupostos estatísticos.
