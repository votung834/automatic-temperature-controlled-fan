// Automatic Temperature-Controlled Fan | V0.5 | Vo Thanh Tung
const bool sweep = false;
const int fanPin = 9;
const int minimumPWM = 64;
const float onC = 30.0, offC = 26.0, fullC = 40.0;
const int levels[] = {0, 64, 128, 191, 255};
bool fanOn = false;

void setup() {
  pinMode(fanPin, OUTPUT);
  analogWrite(fanPin, 0);
  Serial.begin(9600);
  Serial.println("ms,adc,C,pwm");
}

void loop() {
  unsigned long now = millis();
  int adc = analogRead(A0);
  float tempC = (adc * (5.0 / 1024.0) - 0.5) * 100.0;
  int pwm = 0;
  if (sweep) {
    // Repeat five levels, each held for 15 seconds.
    pwm = levels[(now / 15000UL) % 5];
  } else {
    if (tempC >= onC) fanOn = true;
    if (tempC <= offC) fanOn = false;
    if (fanOn) {
      float fraction = (tempC - onC) / (fullC - onC);
      fraction = constrain(fraction, 0.0, 1.0);
      pwm = minimumPWM + int(fraction * (255 - minimumPWM) + 0.5);
    }
  }
  analogWrite(fanPin, pwm);
  Serial.print(now); Serial.print(',');
  Serial.print(adc); Serial.print(',');
  Serial.print(tempC, 2); Serial.print(',');
  Serial.println(pwm);
  delay(250);
}
