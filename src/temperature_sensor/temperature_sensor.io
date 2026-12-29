/*
 * Project: Automatic Temperature-Controlled Fan System
 * Author: Vo Thanh Tung
 * Version: 0.1
 *
 * Description:
 * Reads analog signals from a TMP36 temperature sensor
 * and converts ADC readings into voltage and temperature.
 *
 * Hardware:
 * - Arduino Uno R3
 * - TMP36 Temperature Sensor
 *
 * Simulation Platform: Tinkercad Circuits
 */

// Temperature sensor input pin
const int tempPin = A0;

void setup()
{
    // Initialize serial communication
    Serial.begin(9600);
}

void loop()
{
    // Read raw 10-bit ADC value
    int sensorValue = analogRead(tempPin);

    // Convert ADC reading to voltage
    float voltage = sensorValue * (5.0 / 1024.0);

    // Convert voltage to temperature in Celsius
    float temperature = (voltage - 0.5) * 100.0;

    // Display measurement results
    Serial.print("ADC: ");
    Serial.print(sensorValue);

    Serial.print(" | Voltage: ");
    Serial.print(voltage, 3);

    Serial.print(" V | Temperature: ");
    Serial.print(temperature, 2);
    Serial.println(" C");

    // Sampling interval of approximately one second
    delay(1000);
}
