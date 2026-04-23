from math import *
# That gave us all the math stuff we need, like definitions for sin, cos, absolute value, etc...

import numpy as np
# That gave us tools for dealing with large arrays/lists, and functions to operate on those lists

import matplotlib.pyplot as plt
# That gave us the ability to create plots

from numpy.fft import fft, ifft, fftfreq
from scipy import signal
from scipy.fft import fftshift

waves = np.loadtxt('DATA.csv',skiprows=1,unpack=True,delimiter=',')
time1 = waves[0]
data1 = waves[1]

plt.rcParams['figure.figsize'] = [16, 6]
plt.plot(time1,data1,label="Sound Data",markersize=1,marker='o')
plt.xlabel("time")
plt.ylabel("force")
plt.xticks([0.03, 0.06, 0.09, 0.12, 0.15, 0.18])
plt.grid()
plt.legend()
plt.show()