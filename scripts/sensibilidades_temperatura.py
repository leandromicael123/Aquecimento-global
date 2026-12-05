"""Sensibilidades da temperatura no FE de país, data e calendário nacional."""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.stats import t
from statsmodels.stats.sandwich_covariance import cov_nw_groupsum
from threadpoolctl import threadpool_limits

from modelos_painel import TERMOS, Y, desenho, preparar
from preparacao import ler_painel


def estimar(dados, nome, termos, contrastes):
    x = desenho(dados, pais=True, data=True, sazonal=True, termos=termos)
    ajuste = sm.OLS(dados[Y], x).fit()
    assert ajuste.model.rank == x.shape[1]
    grupos = dados.pais_iso3
    tempo = pd.factorize(dados.data, sort=True)[0]
    cov = ajuste.get_robustcov_results(
        cov_type="cluster", groups=grupos, use_correction=True
    ).cov_params()
    covs = [("cluster_pais", cov, grupos.nunique() - 1)]
    for largura in (12, 24):
        dk = cov_nw_groupsum(ajuste, largura, tempo, use_correction="hac")
        covs.append((f"DK{largura}", dk, dados.data.nunique() - 1))

    linhas = []
    for termo, pesos in contrastes.items():
        vetor = pd.Series(0.0, index=x.columns)
        for coluna, peso in pesos.items():
            vetor[coluna] = peso
        beta = float(vetor @ ajuste.params)
        for metodo, matriz, gl in covs:
            ep = np.sqrt(vetor @ matriz @ vetor)
            margem = t.ppf(0.975, gl) * ep
            linhas.append(dict(modelo=nome, termo=termo, metodo=metodo,
                               coeficiente=beta, ep=ep, inferior=beta-margem,
                               superior=beta+margem, p=2*t.sf(abs(beta/ep), gl),
                               gl=gl, n=len(dados)))
    return linhas


def executar(dados, pasta):
    d, centro = preparar(dados)
    d["quente"] = d.calor.clip(lower=0)
    d["frio"] = d.calor.clip(upper=0)
    for termo in ("quente", "frio"):
        d[termo + "_ag"] = d[termo] * d.agricultura_c
    temperaturas = ["calor"]
    interacoes = ["calor_agricultura"]
    for k in range(1, 4):
        nome = f"lag{k}"
        d[nome] = d.groupby("pais_iso3").calor.shift(k)
        d[nome + "_ag"] = d[nome] * d.agricultura_c
        temperaturas.append(nome)
        interacoes.append(nome + "_ag")
    comum = d.dropna(subset=temperaturas).copy()
    assert len(comum) == 4620 and comum.groupby("pais_iso3").size().eq(308).all()
    controlos = ["defice", "agricultura_c"]
    lados = ["quente", "frio", "quente_ag", "frio_ag"] + controlos
    distribuidos = temperaturas + interacoes + controlos
    contraste_lados = {v: {v: 1} for v in lados}
    contraste_lados["diferenca_declives"] = {"quente": 1, "frio": -1}
    contraste_lags = {v: {v: 1} for v in distribuidos}
    contraste_lags["soma_t_a_t3"] = dict.fromkeys(temperaturas, 1)
    contraste_base = {v: {v: 1} for v in TERMOS}
    with threadpool_limits(limits=1):
        linhas = estimar(d, "base", TERMOS, contraste_base)
        linhas += estimar(d, "calor_frio", lados, contraste_lados)
        linhas += estimar(comum, "base_amostra_lags", TERMOS, contraste_base)
        linhas += estimar(comum, "desfasamentos", distribuidos, contraste_lags)
    tabela = pd.DataFrame(linhas).assign(centro_agricultura=centro)
    assert np.isfinite(tabela.select_dtypes("number")).all().all()
    tabela.to_csv(Path(pasta) / "15_sensibilidades_temperatura.csv",
                  index=False, encoding="utf-8-sig")
    return tabela


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    executar(ler_painel(raiz / "dados/originais"),
             raiz / "resultados/tabelas/04_modelos")
