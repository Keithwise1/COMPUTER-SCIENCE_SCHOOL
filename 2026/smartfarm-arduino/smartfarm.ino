// Motor Pins
int in1 = 8; int in2 = 9;   // Left
int in3 = 10; int in4 = 11; // Right

// Ultrasonic Pins
const int trigPin = 12;
const int echoPin = 13;

// Brake Light Pin
const int brakeLight = 2;

void setup() {
  pinMode(in1, OUTPUT); pinMode(in2, OUTPUT);
  pinMode(in3, OUTPUT); pinMode(in4, OUTPUT);
  pinMode(trigPin, OUTPUT); pinMode(echoPin, INPUT);
  pinMode(brakeLight, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  int distance = getDistance();
  
  if (distance >70 || distance == 0) { 
    // Path is clear
    digitalWrite(brakeLight, LOW); // Brakes OFF
    moveForward();
  } else {
    // Obstacle detected!
    digitalWrite(brakeLight, HIGH); // Brakes ON!
    stopMotors();
    delay(800); // Pause to show the brake lights
    
    moveBackward();
    delay(600);
    
    turnRight();
    delay(500);
    
    stopMotors();
    delay(200);
  }
}

int getDistance() {
  digitalWrite(trigPin, LOW); delayMicroseconds(2);
  digitalWrite(trigPin, HIGH); delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  long duration = pulseIn(echoPin, HIGH);
  return duration * 0.034 / 2;
}

void moveForward() {
  digitalWrite(in1, HIGH); digitalWrite(in2, LOW);
  digitalWrite(in3, HIGH); digitalWrite(in4, LOW);
}

void moveBackward() {
  digitalWrite(in1, LOW); digitalWrite(in2, HIGH);
  digitalWrite(in3, LOW); digitalWrite(in4, HIGH);
}

void turnRight() {
  digitalWrite(in1, HIGH); digitalWrite(in2, LOW);
  digitalWrite(in3, LOW); digitalWrite(in4, HIGH);
}

void stopMotors() {
  digitalWrite(in1, LOW); digitalWrite(in2, LOW);
  digitalWrite(in3, LOW); digitalWrite(in4, LOW);
}
