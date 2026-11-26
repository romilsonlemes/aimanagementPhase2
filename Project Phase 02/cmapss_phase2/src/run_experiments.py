"""Phase 2 experiments: engine-separated split, baseline, candidates, final test."""
import json, time, sys
import numpy as np, pandas as pd, joblib
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupKFold, GroupShuffleSplit
sys.path.insert(0, "src")
from data_utils import *
from features import make_features, feature_columns
from metrics import rul_metrics, nasa_score

SEED = 42
RAW = "data/raw/"
train = load_raw(RAW + "train_FD001.txt")
test = load_raw(RAW + "test_FD001.txt")
rul_test = pd.read_csv(RAW + "RUL_FD001.txt", header=None)[0].to_numpy()

res = {"seed": SEED, "rul_cap": RUL_CAP}
res["validation_train"] = validate(train)
res["validation_test"] = validate(test)
train = add_rul(train)
const = constant_sensors(train)
res["constant_sensors"] = const
res["rul_stats"] = {"engine_life_min": int(train.groupby("unit")["cycle"].max().min()),
                    "engine_life_max": int(train.groupby("unit")["cycle"].max().max()),
                    "engine_life_mean": float(train.groupby("unit")["cycle"].max().mean()),
                    "test_cycles_min": int(test.groupby("unit")["cycle"].max().min()),
                    "test_cycles_max": int(test.groupby("unit")["cycle"].max().max())}

# sensors with (near) zero variance or only a few distinct values are dropped; settings kept
few = [c for c in SENSORS if train[c].nunique() <= 5]
drop = sorted(set(const) | set(few), key=lambda s: int(s[1:]))
sensors = [s for s in SENSORS if s not in drop]
res["dropped_sensors"] = drop
res["kept_sensors"] = sensors

# engine-separated split (80/20 by engine)
gss = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=SEED)
tr_idx, va_idx = next(gss.split(train, groups=train["unit"]))
tr_units = set(train.iloc[tr_idx]["unit"]); va_units = set(train.iloc[va_idx]["unit"])
assert tr_units.isdisjoint(va_units)
res["split"] = {"train_engines": len(tr_units), "val_engines": len(va_units)}

def build(df, use_window):
    f = make_features(df, sensors, SETTINGS, use_window=use_window)
    return f, feature_columns(f)

models = {
    "Ridge": lambda: make_pipeline(StandardScaler(), Ridge(alpha=1.0, random_state=SEED)),
    "RandomForest": lambda: RandomForestRegressor(n_estimators=200, min_samples_leaf=5, max_features=0.5,
                                                  n_jobs=-1, random_state=SEED),
}

results = {}
fitted = {}
val_preds = {}
for fs_name, use_window in [("current", False), ("rolling", True)]:
    F, cols = build(train, use_window)
    Xtr, ytr = F.iloc[tr_idx][cols], train.iloc[tr_idx]["RUL"]
    Xva, yva = F.iloc[va_idx][cols], train.iloc[va_idx]["RUL"]
    if fs_name == "current":
        const_pred = np.full(len(yva), ytr.mean())
        results["Constant baseline|-"] = {**rul_metrics(yva, const_pred), "NASA_score": nasa_score(yva, const_pred)}
    for mname, mk in models.items():
        t0 = time.time()
        m = mk().fit(Xtr, ytr)
        fit_s = time.time() - t0
        p = np.clip(m.predict(Xva), 0, RUL_CAP)
        key = f"{mname}|{fs_name}"
        results[key] = {**rul_metrics(yva, p), "NASA_score": nasa_score(yva, p), "fit_seconds": fit_s}
        val_preds[key] = (yva.to_numpy(), p, train.iloc[va_idx]["unit"].to_numpy())

# grouped cross-validation (5 folds) for the same candidates, validation stage only
cv = {}
for fs_name, use_window in [("current", False), ("rolling", True)]:
    F, cols = build(train, use_window)
    for mname, mk in models.items():
        maes, rmses = [], []
        for a, b in GroupKFold(n_splits=5).split(F, groups=train["unit"]):
            m = mk().fit(F.iloc[a][cols], train.iloc[a]["RUL"])
            p = np.clip(m.predict(F.iloc[b][cols]), 0, RUL_CAP)
            r = rul_metrics(train.iloc[b]["RUL"], p)
            maes.append(r["MAE"]); rmses.append(r["RMSE"])
        cv[f"{mname}|{fs_name}"] = {"MAE_mean": float(np.mean(maes)), "MAE_std": float(np.std(maes)),
                                   "RMSE_mean": float(np.mean(rmses)), "RMSE_std": float(np.std(rmses))}
res["validation"] = results
res["cv"] = cv

# model selection on validation RMSE (candidates only), then freeze
best = min([k for k in results if not k.startswith("Constant")], key=lambda k: results[k]["RMSE"])
res["selected"] = best
mname, fs_name = best.split("|")
use_window = fs_name == "rolling"

# refit on all training engines, evaluate once on official test set (last observed cycle per engine)
F, cols = build(train, use_window)
final = models[mname]().fit(F[cols], train["RUL"])
Ft, _ = build(test, use_window)
last = Ft.groupby("unit").tail(1).sort_values("unit")
t0 = time.time()
pt = np.clip(final.predict(last[cols]), 0, RUL_CAP)
infer_ms = (time.time() - t0) * 1000 / len(last)
yt = rul_test
cap_t = np.minimum(yt, RUL_CAP)
res["test"] = {
    "model": best,
    "vs_official_RUL": {**rul_metrics(yt, pt), "NASA_score": nasa_score(yt, pt)},
    "vs_capped_RUL": rul_metrics(cap_t, pt),
    "constant_baseline_vs_official": rul_metrics(yt, np.full(len(yt), train["RUL"].mean())),
    "inference_ms_per_engine": infer_ms,
}
# other candidates on test, only for reporting (selection already frozen)
other = {}
for k in results:
    if k.startswith("Constant"): continue
    mn, fn = k.split("|"); uw = fn == "rolling"
    Fk, ck = build(train, uw); mk_ = models[mn]().fit(Fk[ck], train["RUL"])
    Ftk, _ = build(test, uw); lk = Ftk.groupby("unit").tail(1).sort_values("unit")
    pk = np.clip(mk_.predict(lk[ck]), 0, RUL_CAP)
    other[k] = rul_metrics(yt, pk)
res["test_all_candidates"] = other

# alert-style check: engines with true RUL <= 30 flagged when predicted <= 30
thr = 30
tp = int(((pt <= thr) & (yt <= thr)).sum()); fp = int(((pt <= thr) & (yt > thr)).sum())
fn_ = int(((pt > thr) & (yt <= thr)).sum()); tn = int(((pt > thr) & (yt > thr)).sum())
res["alert_threshold_30"] = {"TP": tp, "FP": fp, "FN": fn_, "TN": tn}

# save artifacts
joblib.dump({"model": final, "features": cols, "use_window": use_window, "sensors": sensors,
             "settings": SETTINGS, "rul_cap": RUL_CAP}, "models/rul_model_v0.1.0.joblib")
np.save("reports/test_pred.npy", np.c_[last["unit"].to_numpy(), yt, pt])
np.save("reports/val_pred_best.npy", np.c_[val_preds[best][2], val_preds[best][0], val_preds[best][1]])
for k, v in val_preds.items():
    np.save(f"reports/val_{k.replace('|','_')}.npy", np.c_[v[2], v[0], v[1]])
json.dump(res, open("reports/results.json", "w"), indent=2)
print(json.dumps(res, indent=1))
