from math import *
import numpy as np
import matplotlib.pyplot as plt
from numpy.fft import fft, ifft, fftfreq
plt.rcParams['figure.figsize'] = [8, 6]

import matplotlib.animation
matplotlib.rcParams['animation.embed_limit'] = 2**128

from scipy.signal import find_peaks

T1 = 1.0
k = 0.0
L = 1.0
mpl1 = 0.1
T2 = 100.0
mpl2 = 0.1 # original was 0.12
Ns = 3000
Nm = Ns + 1

m1 =mpl1*L/Nm
m2 = mpl2*L/Nm

dt = 0.0001
totaltime = 3.0

t = 0.0
nsteps = int(totaltime/dt)-1

vdrive = 10.0

y0vals1 = []
height1 = 0.0
y0vals2 = []

for i in range(nsteps):
    if dt*i < 0.01:
        height1 = height1 + vdrive*dt
        y0vals1 += [height1]
        y0vals2 += [0]
    elif dt*i < 0.02:
        height1 = height1 - vdrive*dt
        y0vals1 += [height1]
        y0vals2 += [0]
    else:
        y0vals1 += [0]
        y0vals2 += [0]

        

y2 = [ 0.0 ]*Nm        
v2 = [ 0.0 ]*Nm
yList2 = [y2]

y2 = list(np.array(y2)+np.array(v2)*dt)
yList2 += [y2]

y1 = [ 0.0 ]*Nm        
v1 = [ 0.0 ]*Nm


tList = [t]

yList1 = [y1]
t = t + dt
y1 = list(np.array(y1)+np.array(v1)*dt)
yList1 += [y1]
tList += [t]

for i in range(nsteps):
    t = t + dt
    a1 = []
    a2 = []
    for j in range(Nm):
        if j == 0 or j == Nm-1:
            a1 += [ 0.0 ]
            a2 += [ 0.0 ]
        else:
            a1 += [(T1/mpl1)*(y1[j+1]-2.0*y1[j]+y1[j-1])/(L/Ns)**2 -k*(y1[j]-y2[j])/m1]
            a2 += [(T2/mpl2)*(y2[j+1]-2.0*y2[j]+y2[j-1])/(L/Ns)**2-k*(y2[j]-y1[j])/m2]

    y1 = list(np.array(a1)*dt**2+2.0*np.array(yList1[i+1])-np.array(yList1[i]))
    y1[0]=y0vals1[i]
    y2 = list(np.array(a2)*dt**2+2.0*np.array(yList2[i+1])-np.array(yList2[i]))
    y2[0]=y0vals2[i]
    tList+=[t]
    yList1 += [y1]
    yList2 += [y2]
    
newyList2 = []
for i in range (nsteps):
    ny2 = []
    for j in range(Nm):
        ny2 += [yList2[i][j] + 0.025]
    newyList2 += [ny2]
    
kzerodat=yList1

# make specgram for simulation
simdatkzero = []
for i in range (nsteps):
    simdatkzero += [kzerodat[i][5]]
    

plt.specgram(simdatkzero,Fs=1/dt)

plt.xlabel('Time')

plt.ylabel('Frequency')
plt.ylim(0,5000)
plt.show()