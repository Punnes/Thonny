from time import sleep
from irover import *

i = IROVER()
i.OK()

L = None
R = None
_ = None

def turn_left(duration):
    i.stop()
    sleep(0.5)
    i.sl(40)
    sleep(duration)

def turn_right(duration):
    i.stop()
    sleep(0.5)
    i.sr(40)
    sleep(duration) 

def move_forward(duration):
    i.stop()
    sleep(0.5)
    i.fd(40)
    sleep(duration)

#* บอกจำนวนรอบ
n = 1

while True:
    if L < _ and R < _:
        i.fd(40)
    elif L < _ and R >= _:
        i.sl(40)
    elif L >= _ and R < _:
        i.sr(40)
    else:
        if n == 1:
            pass
        if n == 2:
            pass
        if n == 3:
            pass
        if n == 4:
            pass
        if n == 5:
            pass
