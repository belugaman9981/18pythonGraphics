from vpython import *
import numpy as np
import time

clockR = 1
clockT = clockR / 10

majorTickL = clockR / 7 
majorTickT = 2 * np.pi * clockR / 400
majorTickW = clockT * 1.2

minorTickL = clockR / 12
minorTickT = 2 * np.pi * clockR / 600
minorTickW = clockT * 1.2

minuteHandL = clockR - majorTickL
minuteHandT = minuteHandL / 25
minuteHandOffset = clockT / 2 + minuteHandT

hourHandL = .75 * majorTickL
hourHandT = minuteHandT * 1.25
hourHandOffset = clockT + hourHandT

secondHandL = clockR - majorTickL / 2
secondHandT = secondHandL / 50
secondHandOffset = clockT * 1.5 + secondHandT

hubRadius = clockT / 2

secondAngle = np.pi / 2
minuteAngle = np.pi / 2
hourAngle   = np.pi / 2

minuteInc = .0001
secondInc = minuteInc * 60
hourInc   = minuteInc / 12

for thetaθ in np.linspace (0, 2 * np.pi, 13):
    
    majorTick = box (axis = vector (clockR * np.cos (thetaθ), clockR * np.sin (thetaθ), 0), 
                     color = color.black, length = majorTickL,
                    width = majorTickW, height = majorTickT, 
                    pos = vector ((clockR - majorTickL / 2)* np.cos (thetaθ), 
                     (clockR - majorTickL / 2) * np.sin (thetaθ), 0))
    # the THICK lines...
    
for thetaθ in np.linspace (0, 2 * np.pi, 61):
    
    minorTick = box (axis = vector (clockR * np.cos (thetaθ), clockR * np.sin (thetaθ), 0), 
                    color = color.black, length = minorTickL,
                    width = minorTickW, height = minorTickT, 
                    pos = vector ((clockR - minorTickL / 2)* np.cos (thetaθ), 
                    (clockR - minorTickL / 2) * np.sin (thetaθ), 0))
     #the thinner lines
     
clockFace = cylinder(axis = vector (0, 0, 1), color = vector (0, 1, 0.8), 
                    lenght = clockT, radius = clockR, pos = vector (0, 0, -clockR / 2))
# the acual "cLOcK"

secondHand = arrow (axis = vector (0, 1, 0), color = color.red, shaftwidth = secondHandT, 
                    length = secondHandL, pos = vector(0, 0, secondHandOffset))
#theSECOND hanf

minuteHand = arrow (axis = vector (0, 1, 0), color = color.red, shaftwidth = minuteHandT, 
                    length = minuteHandL, pos = vector(0, 0, minuteHandOffset))
#the MINUTE HAND


hourHand = arrow (axis = vector (0, 1, 0), color = color.red, shaftwidth = hourHandT, 
                  length = hourHandL, pos = vector(0, 0, hourHandOffset))

#the HOUR HAND

hub = cylinder (axis = vector (0, 0, 1) color = color.red, radius = hubRadius, lenght = 2 * clockT)
#the Spinner ThINg

while True:
    
    rate(5000)

    hour   = time.localtime(time.time())[3]
    
    if hour > 12:
        hour = hour - 12
        
    minute = time.localtime(time.time())[4]
    second = time.localtime(time.time())[5]

    hourAngle   = - ((hour   + minute / 60) / 12) * 2 * np.pi + np.pi / 2
    minuteAngle = - ((minute + second / 60) / 60) * 2 * np.pi + np.pi / 2
    secondAngle = - (second / 60) * 2 * np.pi + np.pi / 2 
    
    print (second)

    hourHand.axis   = vector (hourHandL * np.cos (hourAngle), hourHandL * np.sin (hourAngle))
    
    minuteHand.axis = vector (minuteHandL * np.cos (minuteAngle), minuteHandL * np.sin (minuteAngle))
    
    secondHand.axis = vector (secondHandL * np.cos (secondAngle), secondHandL * np.sin (secondAngle))
