# -*- coding: utf-8 -*-
"""
Created on Wed Nov  5 13:44:01 2025

@author: vizo
"""

import datetime
import matplotlib.pyplot as plt
from math import tan, sin, cos, atan, pi

J = 97.6 * pi / 180 # inclination of a shell in rad
G = 90 * pi / 180 # RAAN of an orbital plane in rad

target_iso = "2026-02-10"
target = datetime.datetime.strptime(target_iso, "%Y-%m-%d").date()
#S = 160 * 2 * pi / 365.25 # days since vernal (Spring) equinox in rad

year = target.year
march20 = datetime.date(year, 3, 20)
equinox = datetime.date(year - 1, 3, 20) if target < march20 else march20

S = (target - equinox).days * 2 * pi / 365.25

E = 23.44 * pi / 180 # obliquity of the ecliptic in rad

df = 1E-3 # step for φ in rad
road = 5E-5 # marks a section where dot product is less (= 0)

## ECI basis :

f = df / 2
track = []
sects = []
strip = []

while f < 2 * pi:
    
    # inclination and its differential :
    f1 = f - df / 2
    f2 = f + df / 2
    
    i1 = atan(tan(J) * sin(f1 - G))
    i2 = atan(tan(J) * sin(f2 - G))
    
    di = i2 - i1
    i = (i2 + i1) / 2
    
    # Dot product of Earth velocity and satellite velocity :
    dp = sin(S) * cos(i) * sin(f) * df +\
         cos(S) * cos(E) * cos(i) * cos(f) * df +\
         cos(S) * sin(E) * cos(i) * di
         
    track.append(dp / df) # scaling
    
    # Taking sections of interest by φ :
    if strip:
        
        if abs(dp) > road:
            
            strip.append((len(track) - 2, f - df))
            sects.append(strip)
            strip = []
    else:
        if abs(dp) < road:
            
            strip.append((len(track) - 1, f))
            
    f += df # advancing φ

plt.plot(track, zorder = 2) # foreground

def rad2dms(a):
    
    d = a * 180 / pi
    m = (d - int(d)) * 60
    s = (m - int(m)) * 60
    
    return f'{int(d):03d}° {int(m):2d}′ {s:2.0f}″'

for e in sects:
    
    print(f'Section {rad2dms(e[0][1])}  ->  {rad2dms(e[1][1])}')
    
    t = e[0][0]
    while t <= e[1][0]:
        
        plt.axvline(t, color='#FDBA74', zorder=1)
        t += 1
