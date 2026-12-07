import numpy as np


def rul_metrics(y_true, y_pred):
    """Signed error = prediction - reference (positive = RUL overestimated)."""
    e = np.asarray(y_pred) - np.asarray(y_true)
    over = e > 0
    return {
        "MAE": float(np.mean(np.abs(e))),
        "RMSE": float(np.sqrt(np.mean(e ** 2))),
        "mean_signed_error": float(np.mean(e)),
        "overestimation_rate_%": float(100 * over.mean()),
        "mean_overestimation": float(e[over].mean()) if over.any() else 0.0,
        "mean_underestimation": float(-e[~over].mean()) if (~over).any() else 0.0,
        "max_overestimation": float(e.max()),
    }


def nasa_score(y_true, y_pred):
    """Asymmetric score from the PHM08 challenge (late predictions penalised more)."""
    d = np.asarray(y_pred) - np.asarray(y_true)
    return float(np.sum(np.where(d < 0, np.exp(-d / 13) - 1, np.exp(d / 10) - 1)))
