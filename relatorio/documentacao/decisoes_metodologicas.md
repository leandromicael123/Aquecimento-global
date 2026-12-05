# Decisões metodológicas

| Decisão | Justificação |
|---|---|
| Resposta mensal: 100 × Δln(IPC alimentar) | Comparar variações de preços entre países e modelar a série do Níger na mesma unidade. |
| Agricultura do ano anterior, centrada; interação com temperatura | Avaliar se a associação térmica varia com a estrutura agrícola, respeitando a frequência anual da variável. O log PIB permanece na exploração. |
| Pooled OLS, FE país e RE com 4 665 observações e quatro regressores comuns | Comparar os pressupostos dos estimadores sem mudar a amostra. |
| FE país, data e país × mês | Controlar diferenças persistentes, choques comuns e calendários nacionais. |
| Hausman com variância comum; Mundlak complementar | Avaliar as restrições de RE, distinguindo a dificuldade numérica do Hausman da validade inferencial. |
| EP agrupados por país; Driscoll–Kraay a 12 e 24 meses | Avaliar sensibilidade à dependência temporal e transversal. A inferência com 15 países continua aproximada. |
| Tendências nacionais, limites 1%/99% e exclusão de um país de cada vez | Avaliar a estabilidade sem alterar a amostra principal. |
| Temperatura corrente e desfasada; interações até três meses; calor/frio | Analisar a sensibilidade ao momento da exposição e à linearidade. Os desfasamentos até três meses usam uma amostra comum de 4 620 observações; calor/frio refere-se à temperatura corrente. |
| Níger: maior amplitude sazonal no treino | Seleção baseada nas médias mensais de fevereiro de 2000 a dezembro de 2024, sem usar 2025. |
| SARIMA com d = 0, D = 1 e s = 12 | Identificação pela ACF/PACF e testes ADF/KPSS; seleção por diagnóstico, validação e parcimónia. |
| Validação com origens de dezembro de 2014 a 2023 | Reestimar com informação disponível em cada origem e prever os 12 meses seguintes. A escolha de país e ordens é comum às janelas. |
| Teste: janeiro a dezembro de 2025 | Avaliação do modelo escolhido com dados até 2024. |
| Média histórica por mês | Referência adicional introduzida após a avaliação original, sem alterar a escolha do SARIMA. |
| ARCH-LM sem GARCH | O teste a 12 atrasos (p = 0,982) não dá evidência de dependência ARCH. |
| Não incluir clima observado em 2025 no SARIMAX | As trajetórias futuras das covariáveis não estariam disponíveis à origem da previsão. |

As extensões complementares não constituem pré-registo nem uma nova seleção com base no teste de 2025. A documentação original das decisões e alternativas, com datas e circunstâncias, permanece em [histórico](historico/), incluindo [decisões da Parte 1](historico/decisoes_parte1.md) e [alternativas avaliadas](historico/alternativas_avaliadas.md).
