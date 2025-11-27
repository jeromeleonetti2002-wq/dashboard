const int sensor1Pin = A0
const int sensor2Pin = A1

void setup() {
  Serial.begin(9600);
  // put your setup code here, to run once:
}

void loop() {
  // put your main code here, to run repeatedly:
  int sensor1Value = analogRead(sensor1Pin);
  int sensor2Value = analogRead(sensor2Pin);
  Serial.print(sensor1Value);
  Serial.print(";");
  Serial.print(sensor2Value);
  Serial.print(";");

  delay(1000);
}
