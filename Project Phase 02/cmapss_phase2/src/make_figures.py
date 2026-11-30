import sys, json; sys.path.insert(0, "src")
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from data_utils import *

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.alpha": .25})
B, O, G, GR = "#2F6DB5", "#E08A1E", "#3C9A5F", "#8A8F98"
R = json.load(open("reports/results.json"))
tr = add_rul(load_raw("data/raw/train_FD001.txt"))
out = "reports/figures/"

# Fig 1: lifetimes + capped RUL
fig, ax = plt.subplots(1, 2, figsize=(9, 3.4))
life = tr.groupby("unit")["cycle"].max()
ax[0].hist(life, bins=20, color=B, edgecolor="white")
ax[0].set(xlabel="Engine life (cycles)", ylabel="Number of engines", title="Run-to-failure length, 100 training engines")
e = tr[tr.unit == 1]
ax[1].plot(e.cycle, e.RUL_raw, color=GR, label="Raw RUL"); ax[1].plot(e.cycle, e.RUL, color=O, lw=2, label="Capped RUL (125)")
ax[1].set(xlabel="Cycle", ylabel="RUL (cycles)", title="RUL target for engine 1"); ax[1].legend(frameon=False)
plt.tight_layout(); plt.savefig(out + "fig1_rul_target.png", dpi=200); plt.close()

# Fig 2: sensors vs RUL
fig, ax = plt.subplots(1, 3, figsize=(10, 3.2))
for a, s in zip(ax, ["s4", "s11", "s15"]):
    for u in [1, 20, 50, 80]:
        d = tr[tr.unit == u]; a.plot(d.cycle.max() - d.cycle, d[s], lw=1, alpha=.8)
    a.invert_xaxis(); a.set(xlabel="Cycles before failure", title=f"Sensor {s[1:]}")
plt.tight_layout(); plt.savefig(out + "fig2_sensor_trends.png", dpi=200); plt.close()

# Fig 3: model comparison validation vs test
names = ["Constant", "Ridge\ncurrent", "Ridge\nrolling", "RF\ncurrent", "RF\nrolling"]
keys = ["Constant baseline|-", "Ridge|current", "Ridge|rolling", "RandomForest|current", "RandomForest|rolling"]
v_rmse = [R["validation"][k]["RMSE"] for k in keys]
t_rmse = [R["test"]["constant_baseline_vs_official"]["RMSE"]] + [R["test_all_candidates"][k]["RMSE"] for k in keys[1:]]
x = np.arange(5); w = .38
fig, ax = plt.subplots(figsize=(8, 3.6))
b1 = ax.bar(x - w/2, v_rmse, w, color=B, label="Validation (20 held-out engines)")
b2 = ax.bar(x + w/2, t_rmse, w, color=O, label="Official test (100 engines)")
for b in list(b1) + list(b2): ax.text(b.get_x() + b.get_width()/2, b.get_height() + .6, f"{b.get_height():.1f}", ha="center", fontsize=8)
ax.set_xticks(x); ax.set_xticklabels(names); ax.set_ylabel("RMSE (cycles)"); ax.legend(frameon=False)
ax.set_title("RMSE by model and feature set"); plt.tight_layout(); plt.savefig(out + "fig3_model_comparison.png", dpi=200); plt.close()

# Fig 4: test predicted vs true, and error histogram
t = np.load("reports/test_pred.npy"); y, p = t[:, 1], t[:, 2]; err = p - y
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
ax[0].scatter(y, p, s=18, color=B, alpha=.8); ax[0].plot([0, 150], [0, 150], color=GR, ls="--")
ax[0].set(xlabel="Official RUL (cycles)", ylabel="Predicted RUL (cycles)", title="Test set: predicted vs official RUL")
ax[1].hist(err, bins=np.arange(-60, 65, 5), color=O, edgecolor="white"); ax[1].axvline(0, color=GR, ls="--"); ax[1].yaxis.get_major_locator().set_params(integer=True)
ax[1].set(xlabel="Signed error = predicted - official (cycles)", ylabel="Engines", title="Error distribution (right side = overestimated)")
plt.tight_layout(); plt.savefig(out + "fig4_test_errors.png", dpi=200); plt.close()

# Fig 5: per-engine error, sorted
idx = np.argsort(err); fig, ax = plt.subplots(figsize=(9, 3.3))
ax.bar(range(100), err[idx], color=[O if v > 0 else B for v in err[idx]], width=.9)
ax.axhline(0, color="k", lw=.6); ax.set(xlabel="Test engines sorted by error", ylabel="Signed error (cycles)", title="Per-engine error on the official test set")
ax.set_xticks([])
plt.tight_layout(); plt.savefig(out + "fig5_per_engine_error.png", dpi=200); plt.close()

# Fig 6: workflow with governance gates
fig, ax = plt.subplots(figsize=(10, 4.4)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 4.4)
def box(x, y, w, h, t, c):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03,rounding_size=0.08", fc=c, ec="none"))
    ax.text(x + w/2, y + h/2, t, ha="center", va="center", fontsize=8.6, color="white", wrap=True)
steps = ["Raw FD001\n(read-only)", "Validate\n& clean", "Features\n(past only)", "Train on\ntrain engines", "Validate on\nheld-out engines", "Freeze &\ntest once"]
for i, s in enumerate(steps):
    box(.1 + i*1.65, 2.9, 1.4, .9, s, B)
    if i < 5: ax.annotate("", xy=(.1 + (i+1)*1.65, 3.35), xytext=(.1 + i*1.65 + 1.4, 3.35), arrowprops=dict(arrowstyle="->", color=GR))
gates = ["G1: data check\nno leakage", "G2: code review\n(pull request)", "G3: validation\nvs baseline", "G4: release gate\n+ independent review"]
gx = [1.2, 3.35, 6.1, 8.6]
for g, x in zip(gates, gx): box(x - .85, 1.45, 1.7, .9, g, G)
for x, ytop in zip(gx, [2.9, 2.9, 2.9, 2.9]): ax.annotate("", xy=(x, 2.35), xytext=(x, 2.9), arrowprops=dict(arrowstyle="-", color=GR, ls=":"))
box(.1, .2, 4.3, .85, "Versioned artefacts:\ncode, model v0.1.0, results, release notes", GR)
box(4.7, .2, 5.2, .85, "Human review record:\nstatus, reason, reviewer (no automatic action)", O)
ax.set_title("Phase 2 development flow with governance gates", fontsize=11)
plt.savefig(out + "fig6_workflow.png", dpi=200, bbox_inches="tight"); plt.close()
# Fig 7: confusion matrix for the RUL alert threshold
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

threshold = 30
actual = y <= threshold
predicted = p <= threshold
cm = confusion_matrix(actual, predicted, labels=[True, False])
tp, fn, fp, tn = cm.ravel()

fig, ax = plt.subplots(figsize=(9, 7))
ax.set_xlim(0, 2)
ax.set_ylim(0, 2)
ax.axis('off')
fig.suptitle(f'Confusion Matrix - RUL ≤ {threshold} cycles', fontsize=18, fontweight='bold', y=.97)
ax.set_title(f'{len(y)} test engines | Random Forest\n\nPredicted condition', fontsize=12, pad=35)
for x, label in [(0.5, 'Alert'), (1.5, 'No alert')]:
    ax.text(x, 2.03, label, ha='center', va='bottom', fontsize=12)
for row, label in [(1.5, 'Actual\nRUL ≤ 30'), (.5, 'Actual\nRUL > 30')]:
    ax.text(-.08, row, label, ha='right', va='center', fontsize=12)
for x, yy, count, label, color, bg in [
    (0, 1, tp, 'True Positive', '#159447', '#e2f2e7'),
    (1, 1, fn, 'False Negative', '#dc2626', '#fbe5e5'),
    (0, 0, fp, 'False Positive', '#d97706', '#faeddf'),
    (1, 0, tn, 'True Negative', '#159447', '#e2f2e7'),
]:
    ax.add_patch(FancyBboxPatch((x+.025, yy+.025), .95, .95,
        boxstyle='round,pad=0.005,rounding_size=0.045',
        facecolor=bg, edgecolor=color, linewidth=1.5))
    ax.text(x+.5, yy+.61, str(count), ha='center', va='center',
            fontsize=40, fontweight='bold', color=color)
    ax.text(x+.5, yy+.29, label, ha='center', va='center', fontsize=12)

scores = [accuracy_score(actual, predicted),
          precision_score(actual, predicted, zero_division=0),
          recall_score(actual, predicted, zero_division=0),
          f1_score(actual, predicted, zero_division=0)]
for x, label, score in zip([.18, .39, .60, .81],
        ['Accuracy', 'Precision', 'Recall', 'F1-score'], scores):
    fig.text(x, .12, label, ha='center', fontsize=11)
    fig.text(x, .075, f'{score:.1%}', ha='center', fontsize=16, fontweight='bold')
fig.subplots_adjust(left=.24, right=.96, top=.75, bottom=.20)
plt.savefig(out + 'fig7_confusion_matrix.png', dpi=300, bbox_inches='tight')
plt.close(fig)

print("ok")
