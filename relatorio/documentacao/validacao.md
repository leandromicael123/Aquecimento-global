# Validação e reprodução

| Verificação | Localização |
|---|---|
| Integridade das 51 fontes e reconstrução offline | Etapa 01, com fontes de dados/reproducao/ |
| Chave país–mês, duplicados, omissos, grelha temporal, variáveis anuais e junções | etapa 01; testes |
| Amostras comuns, posto da matriz e Hausman | etapa 04 |
| Equivalência FWL, inferência Driscoll–Kraay e exclusão de países | etapa 04 |
| R² parcial e EP Driscoll–Kraay do FE principal | etapa 04; `16_r2_parcial.csv` |
| Desfasamentos dentro de cada país e assimetria | Etapa 04 |
| Validação temporal, métricas e resíduos | Etapas 05 e 06 |
| Execução integral | Notebook e registo em resultados/verificacao_execucao.json |

O registo em `resultados/verificacao_execucao.json` identifica o notebook executado, as versões das bibliotecas e o hash do notebook.

A [auditoria original](historico/auditoria_codigo.md) conserva os 16 pontos de verificação, os resultados, as fontes técnicas e as limitações. Os testes automatizados verificam casos concretos; não substituem a avaliação dos pressupostos estatísticos.
