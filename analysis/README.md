# Reproduce the TMP36 analysis

From the repository root on macOS or Linux, run these commands with Python 3.10 or later.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install pandas 'Pillow>=10.1'
.venv/bin/python analysis/temperature.py
```

The [script](temperature.py) reads the [11 simulated readings](../data/temperature-test.csv) and checks the displayed voltage and temperature against the Arduino conversion. It regenerates three PNG charts and a CSV in [results](../results/). Running it again replaces those four generated files.

See the [measurement notes](../docs/temperature-analysis.md) for the interpretation and limits of the test.
