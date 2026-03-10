// Created by Emre Guzel
// Created on Mar 11 2026
// This progam runs servo motor

//setting the lbary 
#include <Servo.h>
Servo servoNumber8;

// setting the pin
void setup()
{
  servoNumber8.attach(8);
 servoNumber8.write(0);
}

// setting the degrees
void loop()
{
 servoNumber8.write(180);
  delay(1000); // Wait for 1000 millisecond(s)
  servoNumber8.write(0);
  delay(1000); // Wait for 1000 millisecond(s)
}