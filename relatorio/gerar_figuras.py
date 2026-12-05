"""Gera as três figuras vetoriais do relatório a partir dos CSV do projeto."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parent
RAIZ = OUT.parent
Y = "inflacao_alimentar_log_pct"
painel = pd.read_csv(
    RAIZ / "dados/processados/painel_longo.csv", parse_dates=["data"]
)
paises = {
    "NER": "Níger", "NGA": "Nigéria", "BRA": "Brasil",
    "PRT": "Portugal", "JPN": "Japão",
}
annual = painel.groupby(["pais_iso3", "ano"])[Y].mean().unstack(0)
series = painel.loc[painel.pais_iso3.eq("NER")].set_index("data")[Y].sort_index()
assert len(series) == 311
assert series.index.equals(pd.date_range("2000-02-01", "2025-12-01", freq="MS"))
previsoes = pd.read_csv(
    RAIZ / "resultados/tabelas/06_sarima/08_previsoes_2025.csv",
    parse_dates=["data"],
).sort_values("data")
obs = previsoes["observado"].to_numpy()
pred = previsoes["M1"].to_numpy()
lo = previsoes["M1_ic95_inferior"].to_numpy()
hi = previsoes["M1_ic95_superior"].to_numpy()
assert len(obs) == 12
assert abs(np.sqrt(np.mean((obs - pred) ** 2)) - 3.632) < 0.0005
assert sum((obs >= lo) & (obs <= hi)) == 7

plt.rcParams.update({
    "font.family": "Liberation Serif", "mathtext.fontset": "stix",
    "font.size": 9, "axes.labelsize": 9, "axes.spines.top": False,
    "axes.spines.right": False, "axes.linewidth": .65,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
    "pdf.fonttype": 42, "axes.axisbelow": True,
    "xtick.direction": "out", "ytick.direction": "out",
})
W = 3.25

fig, ax = plt.subplots(figsize=(W, 1.58))
styles = [("#202020", "-"), ("#365b7d", "-"), ("#8e5c34", "--"),
          ("#437363", "-."), ("#76648b", ":")]
for (code, nome), (cor, ls) in zip(paises.items(), styles):
    ax.plot(annual.index, annual[code], label=nome, color=cor, ls=ls, lw=.9)
ax.axhline(0, color="#777777", lw=.55, ls="--", zorder=0)
ax.set_ylabel("Inflação média (p. log.)")
ax.set_xlim(2000, 2025)
ax.set_xticks([2000, 2005, 2010, 2015, 2020, 2025])
ax.set_ylim(-1.6, 3.0)
ax.legend(ncol=3, loc="lower center", bbox_to_anchor=(.5, 1.005),
          frameon=False, handlelength=1.5, columnspacing=.8, fontsize=7.6)
ax.grid(axis="y", alpha=.16)
fig.subplots_adjust(left=.17, right=.94, top=.75, bottom=.18)
fig.savefig(OUT / "figura_trajetorias.pdf")
plt.close(fig)

fig, ax = plt.subplots(figsize=(W, 1.43))
ax.plot(series.index[:299], series.iloc[:299], color="#424242", lw=.6)
ax.axvspan(pd.Timestamp("2025-01-01"), pd.Timestamp("2025-12-31"),
           color="#d9e3ed", alpha=.8, lw=0)
ax.plot(series.index[298:], series.iloc[298:], color="#365b7d", lw=.85)
ax.axvline(pd.Timestamp("2025-01-01"), color="#444444", ls="--", lw=.75)
ax.axhline(0, color="#777777", lw=.55, ls="--", zorder=0)
ax.text(pd.Timestamp("2024-12-01"), 10.4, "Teste", ha="right", va="top",
        fontsize=8)
ax.set_ylabel("Inflação (p. log.)")
ax.set_ylim(-9, 12)
ax.set_xlim(pd.Timestamp("2000-01-01"), pd.Timestamp("2025-12-31"))
ax.xaxis.set_major_locator(mdates.YearLocator(5))
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
ax.grid(axis="y", alpha=.16)
fig.subplots_adjust(left=.17, right=.95, top=.96, bottom=.20)
fig.savefig(OUT / "figura_niger_serie.pdf")
plt.close(fig)

fig, ax = plt.subplots(figsize=(W, 1.65))
x = np.arange(12)
ax.fill_between(x, lo, hi, color="#d2deea", alpha=.9, label="IP 95%")
ax.axhline(0, color="#5a5a5a", ls="--", lw=.65)
ax.plot(x, obs, color="#222222", lw=1, marker="o", ms=2, label="Observado")
ax.plot(x, pred, color="#365b7d", lw=1, marker="o", ms=1.8, label="SARIMA M1")
ax.set_ylabel("Inflação (p. log.)")
ax.set_xlabel("2025", labelpad=1)
ax.set_xticks(x[::2], ["Jan", "Mar", "Mai", "Jul", "Set", "Nov"])
ax.set_xlim(-.15, 11.15)
ax.set_ylim(-8.2, 8.2)
ax.set_yticks([-8, -4, 0, 4, 8])
ax.grid(axis="y", alpha=.16)
handles, labels = ax.get_legend_handles_labels()
ax.legend([handles[1], handles[2], handles[0]],
          [labels[1], labels[2], labels[0]], frameon=False, ncol=3,
          loc="lower center", bbox_to_anchor=(.5, 1.005),
          handlelength=1.3, columnspacing=.65, fontsize=7.7)
fig.subplots_adjust(left=.17, right=.98, top=.82, bottom=.26)
fig.savefig(OUT / "grafico_niger_2025.pdf")
plt.close(fig)
