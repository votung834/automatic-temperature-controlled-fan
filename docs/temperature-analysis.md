# TMP36 temperature measurement in Tinkercad

## Test method

The Arduino Uno sampled the TMP36 output on A0 approximately once per second. The test covered 11 nominal targets from 0 to 50 °C in 5 °C steps. The [source CSV](../data/temperature-test.csv) contains one representative Serial Monitor reading per target. The voltage and temperature both come from the same ADC count.

The sketch used a nominal 5 V reference and 1,024 ADC levels. It calculated voltage as ADC × 5 / 1,024 and temperature as (voltage − 0.5) × 100. All 11 rows matched the sketch within the precision of the displayed values. Using the full voltage before rounding matters. At ADC 153, the sketch converts 0.7470703125 V to 24.71 °C, while the monitor displays only 0.747 V.

## Results and discussion

![Serial readings against the ideal temperature line](../results/temperature.png)

*Figure 3. The markers overlap the ideal line at this scale. Figure 5 shows the differences.*

![Linear fit of ADC count against nominal temperature](../results/adc.png)

*Figure 4. The fitted response was 2.045 ADC counts per °C, close to the nominal 2.048 counts per °C calculated from 10 mV per °C and the ADC step size. The fit describes linearity across these targets. It cannot establish hardware accuracy.*

![Absolute differences at all eleven targets](../results/absolute-error.png)

*Figure 5. The largest absolute difference was 0.29 °C at the 25 °C target. The smallest was 0.04 °C at 35 °C.*

For each row, signed error equals the displayed temperature minus the nominal target. MAE averages the absolute errors. RMSE takes the square root of the mean squared errors. All targets have equal weight. See the [row-level calculations](../results/temperature-errors.csv).

| Targets | MAE (°C) | RMSE (°C) | Mean signed error (°C) |
|---|---:|---:|---:|
| 0–50 °C | 0.147 | 0.169 | −0.071 |
| 5–50 °C | 0.142 | 0.165 | −0.058 |

## Limitations

The target column records intended slider settings. The slider label initially showed −1 °C near zero. After adjustment the serial output was −0.20 °C, but the final slider label was not independently confirmed for every row. The second row of the summary tests sensitivity to omitting the nominal 0 °C point. A repeat test should capture each slider label alongside its serial output.

One ADC step represents approximately 0.488 °C. The observed differences can reflect both digitisation and slider placement. These data cannot isolate either effect or establish physical sensor accuracy, noise or repeatability.

## Implication for fan control

At the nominal 25 °C target, the sketch reported 24.71 °C. A controller comparing that reading with a 25 °C turn-on threshold would keep an initially idle fan off. Under the current conversion, ADC 154 is the first count that reaches the threshold (25.20 °C). Test counts 153 and 154 in both directions before selecting a hysteresis band.
