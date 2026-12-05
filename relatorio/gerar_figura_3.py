"""Reproduz a Figura 3 a partir das previsões arquivadas, sem reestimar modelos."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

PASTA = Path(__file__).resolve().parent
dados = pd.read_csv(
    PASTA.parent / "resultados/tabelas/06_sarima/08_previsoes_2025.csv",
    parse_dates=["data"],
)
assert len(dados) == 12 and dados["data"].dt.year.eq(2025).all()
plt.rcParams.update({"font.family": "serif", "font.size": 8})
fig, ax = plt.subplots(figsize=(3.25, 1.65))
x = range(12)
ip = ax.fill_between(x, dados["M1_ic95_inferior"], dados["M1_ic95_superior"],
                     color="#d6e0ef", label="IP 95%")
obs, = ax.plot(x, dados["observado"], color="#1a1a1a", marker="s",
               ms=2.2, lw=1.1, label="Observado")
m1, = ax.plot(x, dados["M1"], color="#294f87", marker="s",
              ms=2.2, lw=1.1, label="SARIMA M1")
m6, = ax.plot(x, dados["M6"], color="#8c4a17", ls="--",
              lw=1, label="ARIMA M6")
ax.axhline(0, color="0.42", lw=0.55, ls="--")
ax.set(xticks=range(0, 12, 2), xticklabels=["Jan", "Mar", "Mai", "Jul", "Set", "Nov"],
       yticks=[-8, -4, 0, 4, 8], ylim=(-8, 8), xlim=(0, 11),
       ylabel="Inflação (p. log.)", xlabel="2025")
ax.spines[["top", "right"]].set_visible(False)
ax.tick_params(length=2, pad=2, labelsize=7.5)
ax.grid(axis="y", alpha=0.25, linewidth=0.35)
fig.legend([obs, m1, m6, ip], [h.get_label() for h in [obs, m1, m6, ip]],
           ncol=4, loc="upper center", bbox_to_anchor=(0.5, 0.99),
           fontsize=7, frameon=False, handlelength=1.3, columnspacing=0.6)
fig.subplots_adjust(left=0.14, right=0.97, bottom=0.21, top=0.82)
fig.savefig(PASTA / "grafico_niger_2025.pdf")
plt.close(fig)
