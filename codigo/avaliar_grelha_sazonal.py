"""Compara SARIMA por validação temporal, sem utilizar observações de 2025."""
import itertools
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.stats.diagnostic import acorr_ljungbox


def main():
    root = Path(__file__).resolve().parents[1]
    df = pd.read_csv(root / 'dados/processados/painel_longo.csv', parse_dates=['data'])
    series = df.loc[df.pais_iso3.eq('NER')].set_index('data')['inflacao_alimentar_log_pct'].asfreq('MS')
    series = series.loc[:'2024-12']
    rows = []
    for p, q, P, Q, D in itertools.product(range(2), range(2), range(2), range(2), range(2)):
        if p + q + P + Q > 2:
            continue
        errors, failures, annual = [], 0, []
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            for year in range(2014, 2024):
                train = series.loc[:f'{year}-12']
                actual = series.loc[f'{year+1}-01':f'{year+1}-12']
                try:
                    model = SARIMAX(train, order=(p, 0, q), seasonal_order=(P, D, Q, 12),
                                    trend='c' if D == 0 else 'n', simple_differencing=True,
                                    enforce_stationarity=True, enforce_invertibility=True)
                    fit = model.fit(disp=False, maxiter=150)
                    if not fit.mle_retvals.get('converged', False):
                        failures += 1
                        continue
                    pred = fit.get_forecast(12).predicted_mean
                    if D:
                        pred = np.asarray(pred) + np.asarray(train.iloc[-12:])
                    err = actual.to_numpy() - np.asarray(pred)
                    if not np.isfinite(err).all():
                        raise ValueError('Previsão não finita')
                    errors.extend(err)
                    annual.append(float(np.sqrt(np.mean(err**2))))
                except Exception:
                    failures += 1
            if failures == 0:
                try:
                    fit = SARIMAX(series, order=(p, 0, q), seasonal_order=(P, D, Q, 12),
                                  trend='c' if D == 0 else 'n', simple_differencing=True,
                                  enforce_stationarity=True, enforce_invertibility=True).fit(disp=False, maxiter=150)
                    lb = acorr_ljungbox(fit.resid, lags=[24], model_df=p+q+P+Q, return_df=True).iloc[0]['lb_pvalue']
                    converged = bool(fit.mle_retvals.get('converged', False))
                except Exception:
                    lb, converged = np.nan, False
            else:
                lb, converged = np.nan, False
        rows.append(dict(p=p, q=q, ar_sazonal=P, diff_sazonal=D, ma_sazonal=Q, failures=failures, n=len(errors),
                         rmse=np.sqrt(np.mean(np.square(errors))) if errors else np.nan,
                         mae=np.mean(np.abs(errors)) if errors else np.nan,
                         rmse_janelas=';'.join(f'{v:.6f}' for v in annual),
                         ljung_box_24_p=lb, convergiu_treino=converged))
        print(rows[-1], flush=True)
    output = root / 'resultados/tabelas/06_sarima/12_grelha_sazonal_validacao.csv'
    pd.DataFrame(rows).sort_values(['failures', 'rmse']).to_csv(output, index=False)
    print(f'Guardado: {output}', flush=True)


if __name__ == '__main__':
    main()
