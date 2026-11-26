import sys; sys.path.insert(0, "src")
import numpy as np, pandas as pd, joblib
from data_utils import load_raw
import predict

art = joblib.load("models/rul_model_v0.1.0.joblib")
train = load_raw("data/raw/train_FD001.txt"); predict.build_ranges(train)
test = load_raw("data/raw/test_FD001.txt")
good = test[test.unit == 1]

def test_valid_input_is_scored():
    assert predict.score_engine(good, art)["status"] == "SCORED"

def test_missing_column_rejected():
    assert predict.score_engine(good.drop(columns=["s7"]), art)["status"] == "REJECTED"

def test_missing_value_rejected():
    bad = good.copy(); bad.loc[bad.index[3], "s7"] = np.nan
    assert predict.score_engine(bad, art)["status"] == "REJECTED"

def test_short_history_rejected():
    assert predict.score_engine(good.head(10), art)["status"] == "REJECTED"

def test_out_of_range_rejected():
    bad = good.copy(); bad["s7"] = bad["s7"] * 10
    assert predict.score_engine(bad, art)["status"] == "REJECTED"

def test_output_has_review_fields():
    r = predict.score_engine(good, art)
    assert r["review_status"] == "PENDING_HUMAN_REVIEW" and "review" in r["notice"]
    assert r["estimated_RUL_cycles"] >= 0

def test_no_engine_leakage():
    from sklearn.model_selection import GroupShuffleSplit
    a, b = next(GroupShuffleSplit(1, test_size=0.2, random_state=42).split(train, groups=train.unit))
    assert set(train.iloc[a].unit).isdisjoint(set(train.iloc[b].unit))
