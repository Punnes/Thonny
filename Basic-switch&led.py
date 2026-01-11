from time import sleep
from machine import Pin

sw1 = Pin(34,Pin.IN)
sw2 = Pin(35,Pin.IN)
sw3 = Pin(0,Pin.IN)

led1 = Pin(18,Pin.OUT)
led2 = Pin(19,Pin.OUT)
led3 = Pin(23,Pin.OUT)

while True :
    if not sw1() :
        led1(1)
    else :
        led1(0)
    
    if not sw2() :
        led2(1)
    else :
        led2(0)
        
    if not sw3() :
        led3(1)
    else :
        led3(0)
    