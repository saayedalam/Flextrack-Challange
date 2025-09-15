import numpy as np
from sklearn.model_selection import TimeSeriesSplit
import pandas as pd

def make_site_timeseries_folds(df: pd.DataFrame, n_splits: int = 3):
    """
    Create time-aware, site-aware CV folds.

    Each site is split independently using TimeSeriesSplit,
    then site-level splits are combined into global folds.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe sorted by ['Site', 'Timestamp_Local'].
    n_splits : int, default=3
        Number of folds.

    Returns
    -------
    folds : list of tuple
        List of (train_idx, val_idx) index arrays.
    """
    folds_per_site = {}
    for site, dsite in df.groupby("Site", sort=False):
        idx = dsite.index.to_numpy()
        tscv = TimeSeriesSplit(n_splits=n_splits)
        site_folds = [(idx[tr_rel], idx[va_rel]) for tr_rel, va_rel in tscv.split(idx)]
        folds_per_site[site] = site_folds

    folds = []
    for k in range(n_splits):
        tr_parts, va_parts = [], []
        for site in folds_per_site:
            tr_idx, va_idx = folds_per_site[site][k]
            tr_parts.append(tr_idx)
            va_parts.append(va_idx)
        folds.append((np.concatenate(tr_parts), np.concatenate(va_parts)))

    return folds