#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as signal
from random import uniform

A = np.float64([[uniform(0.1, 2) for _ in range(5)] for _ in range(5)])
P = np.float64([[uniform(0, 2*np.pi) for _ in range(5)] for _ in range(5)])
F = np.float64([100, 200, 300, 400, 500])
Fs = 22050
f = F/Fs
cycles = 10
N = int(Fs//F[0])*cycles
n = np.arange(N)

w = signal.windows.hamming(N)

x = np.zeros((N,5))

for i in range(5):
    for j in range(5):
        x[:,i] += A[j][i]*np.cos(2*np.pi*f[j]*n + P[j][i])
    x[:,i] *= w

plt.plot (x)
plt.show()

# Las señales a utilizar
x1 = x[:,0]
x2 = x[:,1]
x3 = x[:,2]
x4 = x[:,3]
x5 = x[:,4]

fp = np.array([1, 3, 5, 7, 9]) / 20
Fp = fp * Fs

# Crear las portadoras
portadoras = np.cos(2 * np.pi * n[:, None] * fp)
canales = x * portadoras
transmitida = canales.sum(axis=1)

frecuencias = np.arange(N) * Fs / N
espectro = np.fft.fft(transmitida)
magnitud = np.abs(espectro) / N

plt.figure()
plt.plot(1000*n/Fs, transmitida)
plt.xlabel("Tiempo (ms)")
plt.ylabel("Amplitud")
plt.show()


plt.figure()
plt.plot(frecuencias / 1000, magnitud)
plt.xlabel("Frecuencia (kHz)")
plt.ylabel("Magnitud |FFT| / N")

plt.show()