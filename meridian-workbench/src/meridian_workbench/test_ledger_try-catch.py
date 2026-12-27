from pathlib import Path
from meridian_workbench.loaders import load_cases

PROJECT_ROOT = Path(__file__).resolve().parents[2]
rows, ledger = load_cases(PROJECT_ROOT / "fixtures" / "cases_failures.csv")
print('input rows:', ledger.input_rows)
print('accepted:', ledger.accepted)
print('quarantined:', len(ledger.rejected))
for r in ledger.rejected:
    print(r.row_number, r.category, r.reason)