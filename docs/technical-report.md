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
### 5.2 Preliminary Discussion

The initial ADC reading was consistent with the
expected sensor output at 25°C.

The difference between the reference temperature
and the calculated temperature is consistent with
the finite resolution of the ADC.

Further testing across a wider temperature range
is required to evaluate measurement performance.

## 6. Limitations and Future Work

The current implementation has been tested in a
simulation environment only.

Physical sensor tolerances, electrical noise,
motor behaviour and actual energy consumption
have not yet been experimentally evaluated.

Future development will focus on:

- Temperature measurement across multiple test points.
- DC motor driver circuit design.
- PWM-based motor speed control.
- Hysteresis implementation.
- System performance evaluation.
