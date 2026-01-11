from time import sleep
from irover import *

i = IROVER()
i.OK()

speed = (55, 56)
rotate = 40
tr = 0.65

while True:
    i.stop()
    sleep(1)

    #----rotate-90-degrees----
    i.sr(rotate)
    sleep(tr)
    i.stop()
    sleep(1)

    #---Go-ahead----
    i.fd2(*speed)
    sleep(1)
    i.stop()
    sleep(1)

    #----rotate-90-degrees----
    i.sr(rotate)
    sleep(tr)
    i.stop()
    sleep(1)

    #---Go-ahead----
    i.fd2(*speed)
    sleep(1.7)
    i.stop()
    sleep(1)

    #----rotate-90-degrees----
    i.sr(rotate)
    sleep(tr)
    i.stop()
    sleep(1)

    #---Go-ahead----
    i.fd2(*speed)
    sleep(2)
    i.stop()
    sleep(1)

    #----rotate-90-degrees----
    i.sr(rotate)
    sleep(tr)
    i.stop()
    sleep(1)

    #---Go-ahead----
    i.fd2(*speed)
    sleep(1.7)
    i.stop()
    sleep(1)

    #----rotate-90-degrees----
    i.sr(rotate)
    sleep(tr)
    i.stop()
    sleep(1)

    #---Go-ahead----
    i.fd2(*speed)
    sleep(1)
    i.stop()
    sleep(1)
    
    #----rotate-90-degrees----
    i.sl(rotate)
    sleep(tr)
    i.stop()
    sleep(1)

    #---Go-ahead----
    i.fd2(*speed)
    sleep(3)
    i.stop()
    sleep(1)
