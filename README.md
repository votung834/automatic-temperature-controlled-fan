# Automatic Temperature-Controlled Fan System

**V1.0 · Final evaluation in Tinkercad**

At 27.15 °C, should the fan run? In the final controller it stays off while warming up and runs at PWM 64 while cooling down after crossing 30 °C. The controller remembers whether the fan was already running.

On the same seven temperature steps, a single 30 °C threshold and a 30/28 °C band both produced four on/off transitions. Each dip to 27.15 °C crossed the 28 °C cutoff. Lowering the cutoff to 26 °C avoided one stop and restart, **reducing transitions from four to two**. The fan stayed powered longer. This test does not establish energy savings.

![Fan state for three controllers over seven simulated temperature steps](results/switching.svg)

[Technical report](docs/technical-report.md) · [Motor speed and input power](results/pwm-response.svg) · [Evaluation script](analysis/evaluate.py)

Run `python3 analysis/evaluate.py` from the repository root with Python 3.8+ to check the recorded data and regenerate both charts. The script uses only the standard library.

## V0.5 · Variable speed firmware

Arduino Uno R3 · TMP36 · NPN motor driver · Arduino C++ · Python

The Arduino turns the simulated fan on at 30 °C, increases the PWM command up to full duty at 40 °C and turns it off at 26 °C. Keeping separate on and off thresholds prevents repeated switching when the reading dips just below 30 °C.

[Arduino sketch](src/fan_pwm/fan_pwm.ino) · [Technical report](docs/technical-report.md) · [Motor measurements](data/pwm-motor.csv) · [Temperature and PWM log](data/pwm-temperature.csv)

## Motor response at 5 V

| D9 command | Nominal duty | Speed (rpm) | Current (mA) | Input (mW) |
|---:|---:|---:|---:|---:|
| 0 | 0.00% | 0 | 0.0 | 0.0 |
| 64 | 25.10% | 2,606 | 20.3 | 101.5 |
| 128 | 50.20% | 4,884 | 39.6 | 198.0 |
| 191 | 74.90% | 7,267 | 59.1 | 295.5 |
| 255 | 100.00% | 9,954 | 79.6 | 398.0 |

At roughly half duty, the simulated motor reached 4,884 rpm and drew 39.6 mA from its external supply. The table estimates motor branch input power from voltage and displayed current. These observations do not establish cooling performance or energy savings.

## Run V0.5

1. Use the sensor wiring below and the motor driver connections in section 7.1 of the [technical report](docs/technical-report.md). Keep the positive supplies separate and connect their grounds.
2. Paste [fan_pwm.ino](src/fan_pwm/fan_pwm.ino) into Tinkercad. Start the simulation and open Serial Monitor at 9600 baud. The default setting is `sweep = false`.
3. Raise the TMP36 temperature above 40 °C, then lower it below 26 °C. At 27.15 °C the test produced PWM 0 before activation and 64 after cooling from above the start threshold.
4. To test fixed commands, stop the simulation, set `sweep = true` and restart. Each level lasts 15 seconds. Restore `sweep = false` for automatic operation.

## Earlier experiments

### V0.2–V0.4 · Motor switching and hysteresis

Should the fan run at 27.15 °C? In the V0.4 simulation it stayed off while the temperature rose from 23.73 °C. When the reading returned to 27.15 °C after reaching 30.08 °C, the fan stayed on. Between the two thresholds the controller keeps its previous output state.

[Technical report](docs/technical-report.md) · [Fan controller](src/fan_control/fan_control.ino) · [Switching data](data/fan-switching.csv)

### How often did the motor command change?

| Controller | Turn on | Turn off | D9 changes in seven steps |
|---|---:|---:|---:|
| V0.3 single threshold | ≥ 30 °C | < 30 °C | 4 |
| V0.4 narrow hysteresis | ≥ 30 °C | ≤ 28 °C | 4 |
| V0.4 wider hysteresis | ≥ 30 °C | ≤ 26 °C | **2** |

The test repeatedly moved between 27.15 °C and 30.08 °C. The narrower band still let the motor switch off between peaks. With a 26 °C lower threshold, the motor stayed on until the reading fell to 23.73 °C. This halved switching on this trace, with longer operation between peaks. Cooling performance and energy savings remain untested.

### Reproduce the V0.2–V0.4 switching tests

1. Build the sensor circuit below. Add the NPN transistor, 330 Ω base resistor, flyback diode, DC motor and separate 5 V supply as described in section 7.1 of the [report](docs/technical-report.md). Connect the grounds and keep the positive rails separate.
2. Paste the [fan sketch](src/fan_control/fan_control.ino) into Tinkercad. Use `mode = 0` for the V0.2 driver test. Check that D9 changes every five seconds. The simulated motor supply displayed 79.6 mA when on and 0.00 A when off.
3. Restart with `mode = 1` for the single threshold or `mode = 2` for hysteresis. The default is 30/26 °C. Set `offC` to 28.0 to repeat the narrower band test.
4. Open Serial Monitor at 9600 baud. Move the TMP36 slider through ADC counts 151 → 158 → 164 → 158 → 164 → 158 → 151. Wait for a sample at each step. Compare D9 with the [recorded commands](data/fan-switching.csv). The sketch samples every 500 ms.

## V0.1 · Temperature sensing

When should a cooling fan switch on? At a simulated target of 25 °C, the Arduino reported **24.71 °C**. A controller that waits for a reading of 25 °C would leave the fan off. This first prototype tests the measurement that will drive that decision.

[Technical report](docs/technical-report.md) · [Arduino sketch](src/temperature_sensor/temperature_sensor.ino) · [Simulation data](data/temperature-test.csv) · [Python analysis](analysis/temperature.py)

### Circuit and signal path

![Arduino Uno and TMP36 breadboard wiring](src/temperature_sensor/images/temperature-sensor-circuit.png)

With the flat face of the TMP36 toward you and the pins pointing down, connect the left pin to 5 V, the centre pin to A0 and the right pin to GND. The sketch reads A0 approximately once a second. It converts the 10-bit ADC count to voltage and then to degrees Celsius.

### Simulation results

Across 11 nominal targets from 0 to 50 °C, the mean absolute difference was **0.147 °C** and the root mean square difference was **0.169 °C**. The largest difference was **0.29 °C** at 25 °C.

![Absolute differences at 11 nominal temperature targets](results/absolute-error.png)

The slider labels were not independently confirmed at every point, especially near 0 °C. These figures describe the simulation only. [Read the test limitations](docs/temperature-analysis.md) or [inspect the per-target calculations](results/temperature-errors.csv).

### Reproduce the test

1. Recreate the circuit in Tinkercad Circuits using the wiring above.
2. Paste the [Arduino sketch](src/temperature_sensor/temperature_sensor.ino) into the text editor. Start the simulation and open Serial Monitor at 9600 baud.
3. Select the TMP36. Set each target in 5 °C increments from 0 to 50 °C. Record the visible slider label and a stable output line together. [Example output](src/temperature_sensor/images/temperature-sensor-output.png)
4. Follow the [Python instructions](analysis/README.md) to regenerate the [three charts](results/) and error table from the original CSV.
