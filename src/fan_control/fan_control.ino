// Automatic Temperature-Controlled Fan | Vo Thanh Tung
// 0 = driver test, 1 = single threshold, 2 = hysteresis
const int mode = 2;
const int tempPin = A0;
const int fanPin = 9;
const float onC = 30.0;
const float offC = 26.0;
bool fanOn = false;
unsigned long lastSample = 0;
bool first = true;

void setup() {
  pinMode(fanPin, OUTPUT);
  digitalWrite(fanPin, LOW);
  Serial.begin(9600);
  Serial.println("ms,mode,adc,V,C,D9");
}

void loop() {
  unsigned long now = millis();
  if (!first && now - lastSample < 500) return;
  first = false;
  lastSample = now;
  int adc = analogRead(tempPin);
  float voltage = adc * (5.0 / 1024.0);
  float tempC = (voltage - 0.5) * 100.0;

  if (mode == 0) {
    fanOn = (now / 5000UL) % 2 == 0;
  } else if (mode == 1) {
    fanOn = tempC >= onC;
  } else if (mode == 2) {
    if (tempC >= onC) fanOn = true;
    if (tempC <= offC) fanOn = false;
  }
  digitalWrite(fanPin, fanOn ? HIGH : LOW);
  Serial.print(now); Serial.print(',');
  Serial.print(mode); Serial.print(',');
  Serial.print(adc); Serial.print(',');
  Serial.print(voltage, 3); Serial.print(',');
  Serial.print(tempC, 2); Serial.print(',');
  Serial.println(fanOn ? 1 : 0);
}
