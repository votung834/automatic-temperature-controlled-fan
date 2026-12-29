# Automatic Temperature-Controlled Fan System

**V0.1 · Temperature sensing in Tinkercad**  
Arduino Uno R3 · TMP36 · Arduino C++ · Python

When should a cooling fan switch on? At a simulated target of 25 °C, the Arduino reported **24.71 °C**. A controller that waits for a reading of 25 °C would leave the fan off. This first prototype tests the measurement that will drive that decision.

[Technical report](docs/technical-report.md) · [Arduino sketch](src/temperature_sensor/temperature_sensor.ino) · [Simulation data](data/temperature-test.csv) · [Python analysis](analysis/temperature.py)

## Circuit and signal path

![Arduino Uno and TMP36 breadboard wiring](src/temperature_sensor/images/temperature-sensor-circuit.png)

With the flat face of the TMP36 toward you and the pins pointing down, connect the left pin to 5 V, the centre pin to A0 and the right pin to GND. The sketch reads A0 approximately once a second. It converts the 10-bit ADC count to voltage and then to degrees Celsius.

## Simulation results

Across 11 nominal targets from 0 to 50 °C, the mean absolute difference was **0.147 °C** and the root mean square difference was **0.169 °C**. The largest difference was **0.29 °C** at 25 °C.

![Absolute differences at 11 nominal temperature targets](results/absolute-error.png)

The slider labels were not independently confirmed at every point, especially near 0 °C. These figures describe the simulation only. [Read the test limitations](docs/temperature-analysis.md) or [inspect the per-target calculations](results/temperature-errors.csv).

## Reproduce the test

1. Recreate the circuit in Tinkercad Circuits using the wiring above.
2. Paste the [Arduino sketch](src/temperature_sensor/temperature_sensor.ino) into the text editor. Start the simulation and open Serial Monitor at 9600 baud.
3. Select the TMP36. Set each target in 5 °C increments from 0 to 50 °C. Record the visible slider label and a stable output line together. [Example output](src/temperature_sensor/images/temperature-sensor-output.png)
4. Follow the [Python instructions](analysis/README.md) to regenerate the [three charts](results/) and error table from the original CSV.

## Next prototype

V0.2 will test a DC motor driver with simple on/off commands. Later tests will cover PWM speed control and different switch-on and switch-off thresholds. The current prototype has no motor, and cooling performance and power consumption remain unmeasured.
