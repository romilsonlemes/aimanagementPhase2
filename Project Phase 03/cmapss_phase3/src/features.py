"""Feature construction. Only current and past cycles are used (no future information)."""
import numpy as np
import pandas as pd


def make_features(df, sensors, settings, window=5, use_window=True):
    """Current-cycle values plus rolling mean/std of the last `window` cycles."""
    out = df[["unit", "cycle"]].copy()
    cols = list(sensors) + list(settings)
    for c in cols:
        out[c] = df[c].to_numpy()
    if use_window:
        g = df.groupby("unit")
        for c in sensors:
            out[f"{c}_mean{window}"] = g[c].transform(lambda s: s.rolling(window, min_periods=1).mean())
            out[f"{c}_std{window}"] = g[c].transform(lambda s: s.rolling(window, min_periods=1).std()).fillna(0.0)
    return out


def feature_columns(feat_df):
    return [c for c in feat_df.columns if c not in ("unit", "cycle")]
