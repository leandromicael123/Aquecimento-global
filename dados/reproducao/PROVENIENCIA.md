# Origem deste pacote

Recuperado de `Dataset_Aquecimento_Global_2000_2025 (2).zip`, disponível localmente nos Downloads, em 11 de novembro de 2026. SHA-256 do ZIP:

`4ae92bd6ab4c19a75d1d9bace5cd43b11f00a61cc7c1b4167a5ecdae08329159`

O `painel_indicadores.csv` no arquivo coincide byte a byte com o painel de `dados/originais/`. Foram copiados o código, as fontes e os CSV; o ficheiro Excel redundante foi omitido. O script original foi lido antes da execução e preservado. As condições e versões de cada fonte constam do manifesto original.

Na etapa 01 do [notebook](../../trabalho_ML.ipynb), executar a reconstrução e a comparação com os dados do projeto. A verificação confere os 51 hashes SHA-256, reconstrói os indicadores numa pasta temporária e compara as três tabelas com as entradas preservadas em dados/originais/. A reconstrução usa as fontes arquivadas.
