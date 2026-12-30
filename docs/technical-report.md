**V1.0 · Final simulation evaluation** — [Run the analysis](../analysis/evaluate.py) · [PWM controller](../src/fan_pwm/fan_pwm.ino) · [Motor readings](../data/pwm-motor.csv) · [Automatic control log](../data/pwm-temperature.csv)

Section 9 evaluates the control logic and explains what remains untested. The final evaluation uses the V0.5 firmware unchanged.

See section 8 for variable speed control with hysteresis.

Sections 1–6 document the original V0.1 sensor prototype and its development plan. Section 7 reports the subsequent tests.

# Automatic Temperature-Controlled Fan System

## Technical Report

**Author:** Vo Thanh Tung  
**Development stage:** V0.1 – Temperature Measurement  
**Simulation platform:** Tinkercad Circuits  
**Programming language:** C++ (Arduino)

---

## 1. Introduction

Conventional electric fans often operate at a fixed speed
regardless of changes in ambient temperature. This may
result in unnecessary energy consumption when cooling
demand is low.

This project explores the design and simulation of an
automatic temperature-controlled fan system using an
Arduino Uno and a TMP36 temperature sensor.

The proposed system aims to adjust motor speed according
to ambient temperature through Pulse Width Modulation
(PWM).

## 2. Design Objectives

- Measure ambient temperature using an analog sensor.
- Convert analog voltage signals into digital values.
- Develop an automatic motor speed control algorithm.
- Investigate measurement errors and system behaviour.
- Evaluate the system through simulation.

## 3. System Architecture

The proposed system consists of three main stages:

1. Input: Temperature measurement using a TMP36 sensor.
2. Processing: Signal conversion and decision-making
   using an Arduino Uno.
3. Output: Motor speed regulation through a PWM-controlled
   driver circuit.

The current version focuses on the input and signal
processing stages.

## 4. Temperature Measurement

### 4.1 Components

| Component | Quantity | Function |
|---|---:|---|
| Arduino Uno R3 | 1 | Signal processing |
| TMP36 | 1 | Temperature sensing |
| Small Breadboard | 1 | Circuit prototyping |
| Jumper Wires | 5 | Electrical connections |

### 4.2 Circuit Connections

| TMP36 Pin | Arduino Pin |
|---|---|
| Supply Voltage | 5V |
| Output Voltage | A0 |
| Ground | GND |

A common ground was established between the Arduino
and the temperature sensor to provide a shared voltage
reference.
### Circuit Implementation

![TMP36 Circuit Design](../src/temperature_sensor/images/temperature-sensor-circuit.png)

*Figure 1. Arduino Uno R3 and TMP36 temperature sensor
circuit implemented in Tinkercad Circuits.*

### 4.3 Sensor Operating Principle

The TMP36 produces an analog output voltage that varies
linearly with temperature.

The sensor has an output voltage of 500 mV at 0°C
and a sensitivity of 10 mV/°C.

The relationship between temperature and output
voltage is expressed as:

$$
V_{out} = 0.5 + 0.01T
$$

Therefore, temperature can be calculated as:

$$
T = (V_{out} - 0.5) \times 100
$$

### 4.4 Analog-to-Digital Conversion

The Arduino Uno uses a 10-bit Analog-to-Digital
Converter (ADC), providing 1024 discrete levels.

With a nominal reference voltage of 5 V, the ADC
voltage resolution is:

$$
Resolution = \frac{5}{1024}
$$

$$
Resolution \approx 4.88 \text{ mV}
$$

The estimated input voltage is calculated using:

$$
V_{out} = ADC \times \frac{5}{1024}
$$

The corresponding temperature resolution is
approximately 0.488°C per ADC count.

## 5. Preliminary Simulation Results

### 5.1 Initial Test

The TMP36 sensor was set to 25°C in Tinkercad.

| Parameter | Value |
|---|---:|
| Reference temperature | 25°C |
| Theoretical output voltage | 0.750 V |
| Observed ADC reading | 153 |
| Calculated output voltage | 0.747 V |
| Calculated temperature | 24.71°C |
| Absolute error | 0.29°C |

![Simulation Output](../src/temperature_sensor/images/temperature-sensor-output.png)

*Figure 2. Simulation output showing ADC readings,
calculated voltage and measured temperature at a
reference temperature of 25°C.*
### 5.2 Results across 11 temperature targets

I compared one displayed reading per nominal target from 0 to 50 °C in 5 °C steps. The [Python script](../analysis/temperature.py) verified that all 11 ADC counts produced the recorded voltages and temperatures within display rounding. The code calculated temperature from the full voltage before rounding it for display.

| Metric | Result |
|---|---:|
| Mean absolute error | 0.147 °C |
| Root mean square error | 0.169 °C |
| Mean signed error (reading minus target) | −0.071 °C |
| Largest absolute error | 0.29 °C at 25 °C |

![Temperature readings and targets](../results/temperature.png)

*Figure 3. The readings track the target line closely over the tested range.*

![ADC response and fitted line](../results/adc.png)

*Figure 4. The fitted slope of 2.045 counts per °C is close to the nominal 2.048 counts per °C.*

![Absolute error by target](../results/absolute-error.png)

*Figure 5. The largest differences occurred at 25 °C and 45 °C.*

### 5.3 What happens at the fan threshold?

At the 25 °C target, ADC 153 yielded 24.71 °C. A fan programmed to turn on at a reading of 25 °C would stay off. The next count, 154, corresponds to 25.20 °C. This makes the two adjacent counts useful test cases for the controller.

[Source data](../data/temperature-test.csv) · [Per-target errors](../results/temperature-errors.csv) · [Methods and sensitivity check](temperature-analysis.md)

## 6. Limitations and future work

The reference values are intended slider settings. The final slider labels were not independently confirmed for every observation, particularly near 0 °C. Omitting that point changes MAE to 0.142 °C. The simulation cannot separate slider placement from ADC quantisation or establish physical sensor accuracy.

The next prototype will test motor switching, followed by PWM speed control and hysteresis. Actual cooling and energy consumption remain untested.


## 7. Motor switching and temperature control (V0.2–V0.4)

The 30/26 °C controller changed the motor command twice during a seven-step Tinkercad test. The single threshold and the 30/28 °C controller each changed it four times. The difference came from the return to 27.15 °C between peaks.

[Arduino sketch](../src/fan_control/fan_control.ino) · [21 selected serial samples](../data/fan-switching.csv)

### 7.1 Motor driver test (V0.2)

The TMP36 still feeds A0. Arduino D9 drives the base of an NPN transistor through 330 Ω. The emitter shares ground with the Arduino and the external 5 V supply. The collector connects to motor negative. Motor positive connects to the external positive rail. A flyback diode spans the motor with its cathode on the positive rail. The two positive supplies remain separate.

In mode 0, D9 started HIGH and changed at 5, 10 and 15 seconds. The simulated motor supply displayed 79.6 mA while on and 0.00 A while off. The motor reached 0 rpm while off. A separate mode 1 observation showed 9,954 rpm while on. These are simulator readings for the motor branch.

### 7.2 Reproduce the comparison (V0.3–V0.4)

1. Set `mode` to 1 for a single threshold. D9 is HIGH at or above 30 °C and LOW below it.
2. For each hysteresis run, set `mode` to 2 and set `offC` to 28.0, then 26.0 in a separate run. The fan starts off, turns on at or above 30 °C and turns off at or below the lower threshold. It retains its previous state between thresholds.
3. Start each run below the lower threshold. Adjust the TMP36 slider to match the ADC sequence below. Read Serial Monitor at 9600 baud. Sampling occurs every 500 ms.
4. Record the first sample at each step. Count changes between adjacent D9 values within each run, excluding startup.

| Step | ADC | Reading (°C) | Single 30 | 30/28 | 30/26 |
|---:|---:|---:|---:|---:|---:|
| 1 | 151 | 23.73 | 0 | 0 | 0 |
| 2 | 158 | 27.15 | 0 | 0 | 0 |
| 3 | 164 | 30.08 | 1 | 1 | 1 |
| 4 | 158 | 27.15 | 0 | 0 | 1 |
| 5 | 164 | 30.08 | 1 | 1 | 1 |
| 6 | 158 | 27.15 | 0 | 0 | 1 |
| 7 | 151 | 23.73 | 0 | 0 | 0 |
| **Changes** | | | **4** | **4** | **2** |

In the CSV, ms counts milliseconds from each simulation start. V and C come from the ADC reading. D9 records the software command (1 for HIGH, 0 for LOW). In mode 1 the two threshold columns both show 30 to denote zero band width. The sketch uses only the upper threshold in that mode.

### 7.3 Why the wider band helped

At steps 2 and 4 the sensor reported the same temperature. The 30/26 °C controller stayed off at step 2 because it had started cold. At step 4 it stayed on because it had crossed 30 °C. The 28 °C lower threshold switched it off at that point, so the narrower band offered no improvement on this trace.

The wider band reduced command changes by 50% in this sequence and kept the motor powered longer between peaks. The slider was moved manually and dwell times differed. This test does not establish a switching rate, spontaneous sensor noise, energy savings or cooling performance. The next test will vary PWM duty cycle and record motor speed and supply current.


## 8. Variable speed control (V0.5)

### 8.1 How PWM changed the motor response

| D9 command | Nominal duty | Speed (rpm) | Current (mA) | Input (mW) |
|---:|---:|---:|---:|---:|
| 0 | 0.00% | 0 | 0.0 | 0.0 |
| 64 | 25.10% | 2,606 | 20.3 | 101.5 |
| 128 | 50.20% | 4,884 | 39.6 | 198.0 |
| 191 | 74.90% | 7,267 | 59.1 | 295.5 |
| 255 | 100.00% | 9,954 | 79.6 | 398.0 |

The DC motor started from rest at 64, the lowest nonzero command tested. At 128 the simulator displayed 49.1% of full speed and the supply delivered approximately 49.7% of the full-speed input power. Both speed and current increased at every step.

Use the V0.2 wiring in section 7.1 and the [PWM sketch](../src/fan_pwm/fan_pwm.ino). Set `sweep = true` and start a new simulation. The sketch repeats five 15-second steps. Read rpm from the motor and current from the external 5.00 V supply. The [motor CSV](../data/pwm-motor.csv) includes the simulator clock for each observation. The first four readings came from the sweep. The code panel obscured the motor at full duty, so the 255 reading came from the automatic run at 40.82 °C. The clock resets between runs.

Nominal duty (%) = 100 × command / 255. Estimated branch input (mW) = 5.00 V × displayed supply current (mA). These are individual display readings. They exclude the Arduino supply and do not measure shaft power, airflow or energy saved over time.

### 8.2 Temperature response and hysteresis

Set `sweep = false` and open Serial Monitor at 9600 baud. Move the TMP36 slider from below 26 °C through 30 °C to above 40 °C, then back down. Compare ms, ADC, temperature and PWM with the [13 selected samples](../data/pwm-temperature.csv). The slider briefly passed 37.89 °C during adjustment at 30,511 ms. The log retains that sample.

The fan starts off. A reading of at least 30 °C enables it. While enabled the command rises linearly from 64 at 30 °C to 255 at 40 °C, rounded to the nearest integer and limited to that range. At or below 26 °C the output returns to zero. The 40 °C endpoint is a design choice. The test does not establish a minimum reliable startup duty for physical hardware.

| Time (ms) | Temperature (°C) | PWM | Observation |
|---:|---:|---:|---|
| 12,849 | 27.15 | 0 | Below the turn-on threshold |
| 13,604 | 30.08 | 65 | Fan enabled |
| 15,118 | 35.94 | 177 | Partial speed command |
| 16,632 | 40.82 | 255 | Upper limit |
| 30,763 | 27.15 | 64 | Still enabled after cooling |
| 31,519 | 23.73 | 0 | Fan disabled |
| 32,276 | 27.15 | 0 | Still off after reheating |

At 27.15 °C the same ADC count of 158 produced different commands depending on the previous state. This confirms that the controller retained hysteresis after adding PWM. The test used manual temperature inputs in Tinkercad. It did not model how the motor changes ambient temperature.


## 9. Final evaluation (V1.0)

### 9.1 Which controller should the simulation use?

The final design keeps the 30/26 °C hysteresis band and adds temperature-dependent PWM. The most informative reading was 27.15 °C. It fell below the 28 °C turn-off threshold between peaks, so a 2 °C band made exactly as many changes as the single threshold. The 4 °C band kept the motor running across the dip and avoided one stop and one restart.

![Three controllers produce four, four and two D9 changes on seven common steps](../results/switching.svg)

The wider band reduced transitions from four to two on this sequence. It also kept the motor powered longer. The manual slider movements had different dwell times, so these counts cannot establish an energy saving or a switching frequency. The 4 °C band is a tested choice for this input, not an optimum for all environments.

### 9.2 Did speed control preserve the switching behaviour?

A Python replay of the selected ADC samples reproduced all 13 recorded PWM commands. At ADC 158 (27.15 °C), the output was 0 while warming, 64 while cooling from above 30 °C, and 0 after passing the lower threshold and warming again. This verifies state retention for the recorded sequence. The replay uses the same control rule as the sketch and cannot detect every modelling error.

![Simulated motor speed and estimated external supply input at five commands](../results/pwm-response.svg)

At command 128, speed was 49.1% of the full-duty reading and motor branch input was 49.7% of the full-duty estimate. With one observation per command and no airflow measurement, these data support a speed comparison only. Testing cooling efficiency would require a defined thermal load, matched temperature profiles and energy measurements over time.

### 9.3 What happens at the ADC boundaries?

One count spans 0.48828125 °C under the assumed 5 V reference. The controller uses the unrounded temperature. The following are calculated cases from the Python model, separate from the Tinkercad observations.

| Prior state | ADC pair | Calculated °C | PWM commands | Interpretation |
|---|---|---|---|---|
| On | 155 / 156 | 25.68 / 26.17 | 0 / 64 | Turn off or stay at minimum |
| Off | 163 / 164 | 29.59 / 30.08 | 0 / 65 | Stay off or start |
| On | 184 / 185 | 39.84 / 40.33 | 252 / 255 | Approach or reach full duty |

The first count above the start threshold produces 65 because the ramp begins at 30 °C and ADC 164 is slightly above it. The minimum command of 64 still applies during cooldown inside the band.

### 9.4 Reproduce the evaluation

From the repository root, run `python3 analysis/evaluate.py` with Python 3.8 or newer. The [script](../analysis/evaluate.py) uses the standard library. It reads the four CSV files in [data](../data/), checks 11 sensor readings, 21 switching samples, five motor observations and 13 automatic commands, then tests six calculated boundary cases. It regenerates both SVG figures in [results](../results/).

The sensor data give a mean absolute difference of 0.147 °C and a root mean square difference of 0.169 °C against nominal slider targets. These values describe simulation agreement. Physical sensor accuracy, startup under mechanical load and cooling performance remain open questions.
