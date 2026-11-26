"""Prototype use workflow: validate input history, apply the approved model, log for human review."""
import json, datetime as dt, sys
import joblib, numpy as np, pandas as pd
sys.path.insert(0, "src")
from data_utils import COLUMNS, SENSORS, SETTINGS
from features import make_features

MODEL_VERSION = "v0.1.0"
NOTICE = ("Advisory estimate from a model trained on simulated NASA C-MAPSS FD001 data. "
          "It is not a service interval and requires qualified human review.")
MIN_CYCLES = 30  # shortest test history in FD001 is 31 cycles
RANGES = {}      # filled from the training data when the model is built (see build_ranges)


def build_ranges(train_df, margin=0.25):
    for c in SENSORS + SETTINGS:
        lo, hi = train_df[c].min(), train_df[c].max()
        pad = (hi - lo) * margin
        RANGES[c] = (lo - pad, hi + pad)


def check_input(hist, sensors):
    """Return a list of problems; empty list means the history can be scored."""
    problems = []
    need = ["unit", "cycle"] + SETTINGS + sensors
    missing = [c for c in need if c not in hist.columns]
    if missing:
        return [f"missing columns: {missing}"]
    if hist[need].isna().any().any():
        problems.append("missing values")
    if len(hist) < MIN_CYCLES:
        problems.append(f"history too short ({len(hist)} < {MIN_CYCLES} cycles)")
    for c in sensors + SETTINGS:
        if c in RANGES and ((hist[c] < RANGES[c][0]) | (hist[c] > RANGES[c][1])).any():
            problems.append(f"{c} out of expected range")
    return problems


def score_engine(hist, artifact):
    problems = check_input(hist, artifact["sensors"])
    if problems:
        return {"status": "REJECTED", "reasons": problems, "model_version": MODEL_VERSION}
    f = make_features(hist, artifact["sensors"], artifact["settings"], use_window=artifact["use_window"])
    row = f.tail(1)[artifact["features"]]
    rul = float(np.clip(artifact["model"].predict(row)[0], 0, artifact["rul_cap"]))
    return {"status": "SCORED", "unit": int(hist["unit"].iloc[0]), "cycles_observed": int(len(hist)),
            "estimated_RUL_cycles": round(rul, 1), "model_version": MODEL_VERSION,
            "review_status": "PENDING_HUMAN_REVIEW", "notice": NOTICE,
            "timestamp": dt.datetime.now().isoformat(timespec="seconds")}


if __name__ == "__main__":
    from data_utils import load_raw
    art = joblib.load("models/rul_model_v0.1.0.joblib")
    train = load_raw("data/raw/train_FD001.txt"); build_ranges(train)
    test = load_raw("data/raw/test_FD001.txt")
    rows = [score_engine(g, art) for _, g in test.groupby("unit")]
    out = pd.DataFrame(rows)
    out.to_csv("reports/prototype_output.csv", index=False)
    print(out.head(8).to_string())
    print(out["status"].value_counts())
