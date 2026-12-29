# TMP36 simulation results

The Arduino sketch converts one ADC count to about 0.488 °C. These plots compare the displayed temperature with 11 nominal slider targets. The [test notes](../docs/temperature-analysis.md) explain the uncertainty near 0 °C.

[Source data](../data/temperature-test.csv) · [Errors by target](temperature-errors.csv) · [Python analysis](../analysis/temperature.py)

## Temperature readings

![Target and reported temperature](temperature.png)

## ADC response

![ADC counts and fitted line](adc.png)

## Absolute error

![Absolute difference by target](absolute-error.png)
