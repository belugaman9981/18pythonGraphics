from vpython import *
import numpy as np

clockR = 2
clockT = clockR / 10
majorTickL = clockR / 10
majorTickT = 2 * np.pi * clockR / 500
majorTickW = clockT


for theta in np.linspace(0, 2 * np.pi, 13):
    tick = box(axis = vector(np.cos(theta), np.sin(theta), 0),color = color.white,length = majorTickL, width = majorTickW, height = majorTickT,pos = vector((clockR - majorTickL/2) * np.cos(theta), (clockR - majorTickL/2) * np.sin(theta), 0))
    

clockFace = cylinder(
    axi = vector(0, 0, 1),
    color = vector(0, 1, 1),
    length = clockT,
    radius = clockR
)

while True: