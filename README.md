# Industrial predictive maintenance

How early can vibration readings warn us that a bearing is approaching failure?
This project starts with recording quality checks. Planned work includes degradation
detection, remaining useful life estimation and inspection prioritization.

## Run locally

From the repository root in VS Code, use PowerShell with Python 3.11 or 3.12.
Select the new .venv interpreter in VS Code.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\ruff.exe check .
.\.venv\Scripts\ruff.exe format --check .
```

## Check a recording

Download the [XJTU-SY bearing dataset](https://biaowang.tech/xjtu-sy-bearing-datasets/)
and extract under the ignored directory `data/raw/`. Use the path to one extracted
CSV in place of the example below.

```powershell
.\.venv\Scripts\python.exe -m pdm.validate "data/raw/Bearing1_1/1.csv"
```

Each minute, the test rig captures 1.28 seconds at 25.6 kHz. The validator expects
horizontal then vertical column headers and 32,768 finite numeric pairs. Tests use
generated fixtures. Validation against the original recordings is pending.

## Evaluation plan

The 15 bearings span three accelerated laboratory conditions. Hold out whole
bearings before fitting transforms. Compare warning lead time and false alarms
against a simple vibration RMS threshold. Report results by bearing and condition.
Field performance and maintenance savings remain unverified.

## Attribution

Wang, Lei, Li and Li (2020). A Hybrid Prognostics Approach for Estimating
Remaining Useful Life of Rolling Element Bearings. IEEE Transactions on
Reliability, 69(1), 401–412. The MIT license covers project code. Obtain
the measurements separately from the authors.
