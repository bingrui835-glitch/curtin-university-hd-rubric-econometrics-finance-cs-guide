import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import adfuller, kpss

def audit_stationarity(series: pd.Series, name: str = "Series") -> None:
    s = series.dropna()
    adf_stat, adf_p, *_ = adfuller(s, autolag="AIC")
    kpss_stat, kpss_p, *_ = kpss(s, regression="c", nlags="auto")
    print(f"[{name}] ADF stat={adf_stat:.4f} (p={adf_p:.4f}, H0=Unit Root) | KPSS stat={kpss_stat:.4f} (p={kpss_p:.4f}, H0=Stationary)")
