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
