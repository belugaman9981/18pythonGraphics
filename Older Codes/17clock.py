from vpython import *
import numpy as np
import time

clockR = 1
clockT = clockR / 10


@@ -29,11 +29,11 @@ hubRadius = clockT / 2

secondAngle = np.pi / 2
minuteAngle = np.pi / 2
hourAngle   = np.pi / 2

minuteInc = .0001

secondInc = minuteInc * 60
hourInc   = minuteInc / 12

for thetaθ in np.linspace (0, 2 * np.pi, 13):
    


@@ -76,13 +76,23 @@ hub = cylinder (axis = vector (0, 0, 1) color = color.red, radius = hubRadius, l

while True:
    
    rate(5000)

    hour   = time.localtime(time.time())[3]
    
    if hour > 12:
        hour = hour - 12
        
    minute = time.localtime(time.time())[4]
    second = time.localtime(time.time())[5]

    hourAngle   = - (hour / 12) * 2 * np.pi + np.pi / 2
    minuteAngle = - (minute / 60) * 2 * np.pi + np.pi / 2
    secondAngle = - (second / 60) * 2 * np.pi + np.pi / 2 
    
    print (second)

    hourHand.axis   = vector (hourHandL * np.cos (hourAngle), hourHandL * np.sin (hourAngle))
    
    minuteHand.axis = vector (minuteHandL * np.cos (minuteAngle), minuteHandL * np.sin (minuteAngle))