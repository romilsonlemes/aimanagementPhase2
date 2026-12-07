"""Data loading, validation and RUL target construction for NASA C-MAPSS FD001."""
import numpy as np
import pandas as pd

SETTINGS = ["setting_1", "setting_2", "setting_3"]
SENSORS = [f"s{i}" for i in range(1, 22)]
COLUMNS = ["unit", "cycle"] + SETTINGS + SENSORS
RUL_CAP = 125  # documented cap used to build training targets


def load_raw(path):
    df = pd.read_csv(path, sep=r"\s+", header=None, names=COLUMNS)
    return df


def validate(df):
    """Basic checks: schema, missing values, duplicates, cycle continuity."""
    report = {}
    report["rows"] = len(df)
    report["engines"] = int(df["unit"].nunique())
    report["missing_values"] = int(df.isna().sum().sum())
    report["duplicate_rows"] = int(df.duplicated().sum())
    gaps = 0
    for _, g in df.groupby("unit"):
        c = g["cycle"].to_numpy()
        if not (np.diff(c) == 1).all() or c[0] != 1:
            gaps += 1
    report["engines_with_cycle_gaps"] = gaps
    return report


def add_rul(df, cap=RUL_CAP):
    """RUL = last cycle of the engine - current cycle, capped (training only)."""
    last = df.groupby("unit")["cycle"].transform("max")
    df = df.copy()
    df["RUL_raw"] = last - df["cycle"]
    df["RUL"] = df["RUL_raw"].clip(upper=cap)
    return df


def constant_sensors(df, tol=1e-9):
    return [c for c in SENSORS if df[c].std() < tol]
