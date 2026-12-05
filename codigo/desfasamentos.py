"""Sensibilidade com temperatura corrente e desfasada na mesma regressão."""

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy.stats import t
from statsmodels.stats.sandwich_covariance import cov_nw_groupsum
from threadpoolctl import threadpool_limits

from modelos_painel import TERMOS, Y, desenho, preparar


def executar(dados, pasta):
    dados, centro = preparar(dados)
    dados["calor_lag1"] = dados.groupby("pais_iso3").calor.shift(1)
    dados = dados.dropna(subset=["calor_lag1"]).reset_index(drop=True)
    dados["calor_lag1_agricultura"] = dados.calor_lag1 * dados.agricultura_c
    termos = TERMOS + ["calor_lag1", "calor_lag1_agricultura"]
    contrastes = {termo: [termo] for termo in termos}
    contrastes["soma_calor"] = ["calor", "calor_lag1"]
    contrastes["soma_interacao"] = [
        "calor_agricultura", "calor_lag1_agricultura"
    ]
    grupos = dados.pais_iso3.nunique()
    periodos = dados.data.nunique()
    assert len(dados) == grupos * periodos
    assert dados.groupby("pais_iso3").size().eq(periodos).all()
    with threadpool_limits(limits=1):
        x = desenho(
            dados, pais=True, data=True, sazonal=True, termos=termos
        )
        modelo = sm.OLS(dados[Y], x).fit()
        assert modelo.model.rank == x.shape[1]
        cluster = modelo.get_robustcov_results(
            cov_type="cluster", groups=dados.pais_iso3,
            use_correction=True, df_correction=True, use_t=True
        ).cov_params()
        tempo = pd.factorize(dados.data, sort=True)[0]
        covariancias = [("Cluster país", cluster, grupos - 1)]
        for largura in (12, 24):
            covariancias.append((
                f"Driscoll–Kraay ({largura})",
                cov_nw_groupsum(
                    modelo, largura, tempo, use_correction="hac"
                ),
                periodos - 1,
            ))

    linhas = []
    for metodo, cov, gl in covariancias:
        for nome, componentes in contrastes.items():
            l = pd.Series(0.0, index=x.columns)
            l.loc[componentes] = 1.0
            coeficiente = float(l @ modelo.params)
            ep = float(np.sqrt(l @ cov @ l))
            margem = t.ppf(0.975, gl) * ep
            linhas.append({
                "metodo": metodo, "termo": nome,
                "coeficiente": coeficiente, "ep": ep,
                "ic95_inf": coeficiente - margem,
                "ic95_sup": coeficiente + margem,
                "p_aproximado": 2 * t.sf(abs(coeficiente / ep), gl),
                "gl_referencia": gl, "n": len(dados),
                "grupos": grupos, "centro_agricultura": centro,
            })
    tabela = pd.DataFrame(linhas)
    assert np.isfinite(tabela[["coeficiente", "ep"]]).all().all()
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    tabela.to_csv(
        pasta / "14_desfasamentos_conjuntos.csv", index=False,
        encoding="utf-8-sig",
    )
    return tabela
