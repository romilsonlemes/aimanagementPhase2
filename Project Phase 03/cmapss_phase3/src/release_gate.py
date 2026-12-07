"""Joint release gate: performance criteria AND policy checks must both pass."""
import json, sys
crit = json.load(open("acceptance_criteria.json"))
res = json.load(open("reports/results.json"))
policy = json.load(open("policy_checklist.json"))
sel = res["selected"]
checks = {
 "validation RMSE <= 50% of baseline": res["validation"][sel]["RMSE"] <= crit["max_rmse_ratio_vs_baseline"] * res["validation"]["Constant baseline|-"]["RMSE"],
 "test RMSE <= 50% of baseline": res["test"]["vs_official_RUL"]["RMSE"] <= crit["max_rmse_ratio_vs_baseline"] * res["test"]["constant_baseline_vs_official"]["RMSE"],
 "overestimation and per-engine analysis reported": policy["overestimation_reported"],
 "no engine shared between train and validation": policy["engine_separated_split_verified"],
 "disclaimer shown in output": policy["disclaimer_in_output"],
 "invalid-input tests passed": policy["input_tests_passed"],
 "release note written": policy["release_note_written"],
 "independent reviewer approved": policy["independent_reviewer_approved"],
}
for k, v in checks.items():
    print(("PASS  " if v else "FAIL  ") + k)
ok = all(checks.values())
print("RELEASE APPROVED" if ok else "RELEASE WITHHELD")
sys.exit(0 if ok else 1)
