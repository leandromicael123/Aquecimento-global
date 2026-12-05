"""R² parcial dos regressores após retirar os efeitos fixos."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def calcular(painel):
    p = painel.copy()
    assert not p.duplicated(["pais_iso3", "data"]).any()
    assert len(p) == 4665
    assert p.groupby("data").size().eq(15).all()
    assert p.groupby("pais_iso3").size().eq(311).all()
    p["y"] = p["inflacao_alimentar_log_pct"]
    p["T"] = p["anomalia_temperatura_c"]
    p["D"] = p["defice_hidrico_3m_z"]
    p["A"] = (
        p["peso_agricola_pct_ano_anterior"]
        - p["peso_agricola_pct_ano_anterior"].mean()
    )
    p["TA"] = p["T"] * p["A"]
    cols = ["y", "T", "D", "A", "TA"]
    z = p[cols]
    pais = p.groupby("pais_iso3")[cols].transform("mean")
    data = p.groupby("data")[cols].transform("mean")
    pais_mes = p.groupby(["pais_iso3", "mes"])[cols].transform("mean")
    mes = p.groupby("mes")[cols].transform("mean")
    # Projeções dos efeitos fixos num painel equilibrado.
    modelos = {
        "FE país": z - pais,
        "FE + Data": z - pais - data + z.mean(),
        "FE + Data + Saz.": z - pais_mes - data + mes,
    }
    sst = ((p.y - p.y.mean()) ** 2).sum()
    resultados = []
    for nome, a in modelos.items():
        y = a.y.to_numpy()
        x = a[cols[1:]].to_numpy()
        beta = np.linalg.lstsq(x, y, rcond=None)[0]
        rss = np.sum((y - x @ beta) ** 2)
        rss_fe = np.sum(y ** 2)
        resultados.append((nome, 1 - rss / sst, 1 - rss_fe / sst,
                           1 - rss / rss_fe))
    return pd.DataFrame(
        resultados, columns=["modelo", "r2_total", "r2_so_FE", "r2_parcial"]
    )


if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("painel", type=Path, nargs="?",
                        default=raiz / "dados/processados/painel_longo.csv")
    args = parser.parse_args()
    tabela = calcular(pd.read_csv(args.painel))
    destino = raiz / "resultados/tabelas/04_modelos/16_r2_parcial.csv"
    destino.parent.mkdir(parents=True, exist_ok=True)
    tabela.to_csv(destino, index=False)
    print(tabela.to_string(index=False))
