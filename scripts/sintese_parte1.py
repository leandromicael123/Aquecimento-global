"""Gera a síntese da Parte 1 a partir das tabelas executadas."""

import hashlib
import json
from pathlib import Path

import pandas as pd


def numero(x, casas=3):
    if x is None or pd.isna(x):
        return "não disponível"
    return f"{x:.{casas}f}".replace(".", ",")


def estimativa(linha):
    return (
        f"{numero(linha.coeficiente)} [{numero(linha.ic95_inf)};"
        f" {numero(linha.ic95_sup)}]"
    )


def tabela_modelos(coefs, modelos):
    nomes = {
        "calor": "Anomalia térmica",
        "defice": "Défice hídrico",
        "agricultura_c": "Peso agrícola centrado",
        "calor_agricultura": "Anomalia × peso agrícola",
    }
    por_termo = coefs.set_index(["modelo", "termo"])
    por_modelo = coefs.drop_duplicates("modelo").set_index("modelo")
    cabecalhos = {
        "FE pais": "FE país",
        "FE pais e data": "FE país e data",
        "FE pais data sazonal": "FE país, data e sazonalidade",
    }
    linhas = [["Termo", *(cabecalhos.get(m, m) for m in modelos)]]
    linhas.append(["---"] * len(linhas[0]))
    for termo, nome in nomes.items():
        valores = [estimativa(por_termo.loc[(m, termo)]) for m in modelos]
        linhas.append([nome, *valores])
    for coluna, nome, casas in [
        ("n", "Observações", 0),
        ("r2", "R² do modelo", 4),
    ]:
        valores = [numero(por_modelo.loc[m, coluna], casas) for m in modelos]
        linhas.append([nome, *valores])
    return "\n".join("| " + " | ".join(linha) + " |" for linha in linhas)


def gerar(raiz):
    raiz = Path(raiz)
    pasta = raiz / "resultados/tabelas/04_modelos"
    esperado = (
        "46457440f885775573a0995f1629a0d1e402b4c9d47f41abd1936e122fea3486"
    )
    entrada = raiz / "dados/originais/painel_indicadores.csv"
    if hashlib.sha256(entrada.read_bytes()).hexdigest() != esperado:
        raise ValueError(
            "A entrada mudou: rever as interpretações manuais antes de gerar a"
            " síntese."
        )
    coeficientes = pd.read_csv(pasta / "01_coeficientes.csv")
    residuos = pd.read_csv(pasta / "03_resumo_residuos.csv").set_index(
        "modelo"
    )
    ljung_box = pd.read_csv(pasta / "02_residuos_por_pais.csv")
    lag = pd.read_csv(pasta / "04_sensibilidade_lag.csv")
    meta = json.loads(
        (pasta / "07_metadados.json").read_text(encoding="utf-8")
    )
    driscoll_kraay = pd.read_csv(pasta / "11_inferencia_dk.csv")
    influencia = pd.read_csv(pasta / "12_influencia_paises.csv")
    conjunto = pd.read_csv(pasta / "14_desfasamentos_conjuntos.csv")
    cluster = conjunto[conjunto.metodo == "Cluster país"].set_index("termo")
    dk12 = conjunto[conjunto.metodo == "Driscoll–Kraay (12)"].set_index("termo")
    principal = "FE pais data sazonal"
    efeitos = coeficientes[coeficientes.modelo == principal].set_index("termo")
    desfasado = lag[lag.modelo == "Lag 1 amostra lag"].set_index("termo")
    nlb12 = int((ljung_box[ljung_box.modelo == principal].p_lb12 < 0.05).sum())
    nlb24 = int((ljung_box[ljung_box.modelo == principal].p_lb24 < 0.05).sum())
    calor_dk = driscoll_kraay[
        (driscoll_kraay.modelo == "Contemporaneo")
        & (driscoll_kraay.termo == "calor")
        & (driscoll_kraay.largura == 12)
    ].iloc[0]
    calor_lag_dk = driscoll_kraay[
        (driscoll_kraay.modelo == "Lag 1")
        & (driscoll_kraay.termo == "calor")
        & (driscoll_kraay.largura == 12)
    ].iloc[0]
    calor_influencia = influencia[
        (influencia.modelo == "Contemporaneo") & (influencia.termo == "calor")
    ]
    hausman = meta["hausman"]
    if hausman["matriz_positiva"]:
        resultado_hausman = (
            "A matriz normalizada é definida positiva e o teste produz χ²(4)"
            f" = {numero(hausman['estatistica'])}, p ="
            f" {numero(hausman['p_valor'], 4)}. "
        )
        resultado_hausman += (
            "Sob as hipóteses clássicas, há evidência contra as restrições do"
            " RE de base."
            if hausman["p_valor"] < 0.05
            else (
                "O teste não rejeita as restrições do RE a 5%; isso não prova"
                " a sua validade."
            )
        )
    else:
        resultado_hausman = (
            "A matriz normalizada continua indefinida; não é reportada uma"
            " estatística clássica."
        )
    modelo_texto = (
        Path(__file__)
        .with_name("parte1.md.template")
        .read_text(encoding="utf-8")
    )
    texto = modelo_texto.format(
        calor_atual=estimativa(efeitos.loc["calor"]),
        calor_desfasado=estimativa(desfasado.loc["calor"]),
        centro_agricultura=numero(meta["centro_agricultura"], 3),
        theta_re=numero(meta["theta_re"]),
        variancia_re=numero(meta["variancias_re"]["Effects"]),
        modelos_base=tabela_modelos(coeficientes, ["Pooled", "FE pais", "RE"]),
        calor_pooled=estimativa(
            coeficientes[
                (coeficientes.modelo == "Pooled")
                & (coeficientes.termo == "calor")
            ].iloc[0]
        ),
        calor_fe=estimativa(
            coeficientes[
                (coeficientes.modelo == "FE pais")
                & (coeficientes.termo == "calor")
            ].iloc[0]
        ),
        modelos_calendario=tabela_modelos(
            coeficientes, ["FE pais e data", "FE pais data sazonal"]
        ),
        beta_calor=numero(efeitos.loc["calor", "coeficiente"]),
        beta_defice=numero(efeitos.loc["defice", "coeficiente"]),
        beta_agricultura=numero(efeitos.loc["agricultura_c", "coeficiente"]),
        beta_interacao=numero(
            efeitos.loc["calor_agricultura", "coeficiente"], 4
        ),
        resultado_hausman=resultado_hausman,
        mundlak_f=numero(meta["mundlak"]["estatistica_f"]),
        mundlak_p=numero(meta["mundlak"]["p_valor"], 4),
        dp_data_min=numero(residuos.loc["FE pais e data", "dp_min"]),
        dp_data_max=numero(residuos.loc["FE pais e data", "dp_max"]),
        dp_final_min=numero(residuos.loc[principal, "dp_min"]),
        dp_final_max=numero(residuos.loc[principal, "dp_max"]),
        razao_dp=numero(residuos.loc[principal, "razao_dp"], 2),
        nlb12=nlb12,
        nlb24=nlb24,
        correlacao_mediana=numero(
            residuos.loc[principal, "correlacao_mediana"]
        ),
        correlacao_abs_mediana=numero(
            residuos.loc[principal, "correlacao_abs_mediana"]
        ),
        dk_ep=numero(calor_dk.ep),
        dk_inferior=numero(calor_dk.ic95_inf),
        dk_superior=numero(calor_dk.ic95_sup),
        dk_p=numero(calor_dk.p_aproximado, 4),
        dk_lag_inferior=numero(calor_lag_dk.ic95_inf),
        dk_lag_superior=numero(calor_lag_dk.ic95_sup),
        dk_lag_p=numero(calor_lag_dk.p_aproximado, 4),
        influencia_min=numero(calor_influencia.coeficiente.min()),
        influencia_max=numero(calor_influencia.coeficiente.max()),
        interacao_desfasada=estimativa(desfasado.loc["calor_agricultura"]),
        conjunto_atual=estimativa(cluster.loc["calor"]),
        conjunto_lag=estimativa(cluster.loc["calor_lag1"]),
        conjunto_soma=estimativa(cluster.loc["soma_calor"]),
        conjunto_dk_soma=estimativa(dk12.loc["soma_calor"]),
        conjunto_dk_atual=estimativa(dk12.loc["calor"]),
        conjunto_dk_lag=estimativa(dk12.loc["calor_lag1"]),
    )
    destino = raiz / "relatorio"
    destino.mkdir(exist_ok=True)
    (destino / "parte1.md").write_text(texto, encoding="utf-8")
    return texto


if __name__ == "__main__":
    gerar(Path(__file__).resolve().parents[1])
