# Created by Emre Guzel
# Created on Mar 11, 2026
# This program runs a servo motor on GP8

from machine import Pin, GP
import time

servo = GP(Pin(8))
servo.freq(50) 

def set_angle(angle):
    duty = int(1638 + (angle / 180) * (8192 - 1638))
    servo.duty_u16(duty)

try:
    while True:
        set_angle(180)
        time.sleep(1) 

        # Set to 0 degrees
        set_angle(0)
        time.sleep(1) 

except KeyboardInterrupt:
    servo.deinit()