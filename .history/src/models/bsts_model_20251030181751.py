import pandas as pd
import numpy as np
from statsmodels.tsa.statespace.structural import UnobservedComponents

def fit_bsts(df: pd.DataFrame, target_col: str, regressors=None):
    regressors = regressors or []
    endog = df[target_col].dropna()
    exog = df[regressors].loc[endog.index] if regressors else None
    # clean exogenous regressors: replace infs and fill missing values with column medians
    if exog is not None:
        exog = exog.replace([np.inf, -np.inf], np.nan)
        exog = exog.fillna(exog.median())
    mod = UnobservedComponents(endog, level="local level", seasonal=7, exog=exog)
    res = mod.fit(disp=False)
    return res

def forecast_bsts(res, steps: int, exog_future: pd.DataFrame=None):
    fc = res.get_forecast(steps=steps, exog=exog_future)
    mean = fc.predicted_mean
    conf = fc.conf_int()
    return pd.DataFrame({"mean": mean, "lower": conf.iloc[:,0], "upper": conf.iloc[:,1]})
