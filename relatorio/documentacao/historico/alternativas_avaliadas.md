# Alternativas avaliadas

Revisão de 28/11/2026, após a avaliação original de 2025. Mantêm-se as questões de investigação, as três especificações de painel obrigatórias, a amostra do trio de base e a escolha original do SARIMA. As experiências adicionais são sensibilidades; não constituem uma nova seleção com base no teste de 2025.

| Alternativa | Decisão e fundamento |
|---|---|
| FE com temperatura corrente e anterior em simultâneo | Implementada. A mudança de sinal nas duas regressões separadas justifica distinguir as associações condicionais no mesmo modelo. São seis termos, relativos às quatro covariáveis (duas temperaturas, défice e agricultura), incluindo as duas interações. O modelo principal continua com quatro termos. O IC da soma usa a covariância conjunta. |
| Inferência Driscoll–Kraay | Aplicada também à regressão conjunta, com larguras de 12 e 24 meses. O agrupamento por país não acomoda toda a dependência transversal. |
| Média histórica por mês | Implementada como referência adicional. A mesma divisão temporal e as dez origens de validação permitem avaliar quanto o SARIMA ganha face a um calendário fixo. |
| ARCH-LM | Implementado nos resíduos do treino do SARIMA, com 12 atrasos. Testa dependência dos quadrados, enquanto o teste H compara a dispersão entre primeiro e último terço da amostra. |
| GARCH | O ARCH-LM não fornece evidência de dependência dos quadrados. Variações da dispersão entre anos podem refletir mudanças de regime. Acrescentar GARCH sem diagnóstico que o sustente complicaria a previsão. |
| SARIMAX com clima | Uma previsão em dezembro para os doze meses seguintes precisaria de trajetórias das covariáveis disponíveis nessa data. Utilizar clima observado em 2025 introduziria informação futura; a base histórica não contém versões em tempo real. Fica como extensão condicionada à disponibilidade de indicadores e previsões climáticas. |
| Mais ARIMA/SARIMA, Phillips–Perron, HEGY/OCSB e Shapiro–Wilk | Os candidatos existentes, testes de hipóteses complementares e diagnósticos ACF/PACF respondem ao enunciado. A diferenciação sazonal é uma escolha apoiada pela representação do ciclo, diagnóstico e validação; não foi demonstrada por um teste formal de raiz sazonal. Não acrescentámos testes redundantes nem escolhemos modelos pelo valor-p. |
| Regressão robusta, quantílica, primeiras diferenças ou tendências não lineares | A resposta já é uma diferença logarítmica; o modelo principal estima associações médias. A análise de sensibilidade com limites nacionais dos quantis, tendências lineares e exclusão de um país de cada vez examina influência e tendência sem trocar o alvo de estimação. |

## Resultados a integrar na narrativa

- Painel: no modelo conjunto, a temperatura corrente tem coeficiente −0,064 e a anterior +0,122, ao peso agrícola médio. A soma é +0,058, com IC agrupado [−0,033; 0,148] e IC Driscoll–Kraay de 12 meses [−0,065; 0,180]. A associação desfasada é positiva, mas a evidência de uma associação acumulada positiva continua insuficiente.
- Níger: o RMSE da média por mês é 2,104 na validação de 2015–2024 e 3,765 no teste de 2025. O M1 reduz estes erros em 3,2% e 3,6%. Conhecer o calendário explica boa parte da vantagem do SARIMA em validação; os dois métodos sazonais falham em antecipar a descida dos preços em 2025.
- O ARCH-LM com 12 atrasos dá p=0,982. Não rejeitamos ausência de efeitos ARCH. O Jarque–Bera e a cobertura de 7/12 continuam a justificar cautela nos intervalos de previsão.

Os resultados completos estão nos notebooks 04 e 06, em `14_desfasamentos_conjuntos.csv`, `11_arch_lm.csv` e nas tabelas de avaliação de previsão já existentes.
