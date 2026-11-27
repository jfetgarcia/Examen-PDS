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


def convolucion_senales(s1, s2):
    # Usar modo full para obtener convolucion 
    # incluyendo los extremos sin traslape
    res = np.convolve(s1,s2,mode='full')
    return res

def filtrado_frecuencia(s1, s2):
   # Fijar el largo, sin esto el largo de las convoluciones
   # no es el mismo largo que el de la IFFT
   L = s1.size + s2.size - 1
   # Transformar ambas senales con Fourier
   # Esto traslada las senales al dominio de la frecuencia
   X = np.fft.fft(s1,n=L)
   H = np.fft.fft(s2,n=L)
   # se aplica el filtrado (multiplicacion en frec)
   Y = X * H
   # Regresar al dominio discreto con transformada inversa
   # Necesario para obtener la señal real y hacer la comparacion
   y_omega = np.fft.ifft(Y).real

   return y_omega

def filtrado_potencia(s1,s2):
    N = s1.size + s2.size - 1
    L = 1
    # Buscando cual potencia de 2 es la mejor
    while L < N:
        L *= 2
    
    X = np.fft.fft(s1, n=L)
    H = np.fft.fft(s2, n=L)
    Y = X * H
    y_omega = np.fft.ifft(Y).real
    # Recortar la señal para poder comparar
    return y_omega[:N]

def snr_db(ref, filtrada):
    p_ref = np.mean(np.abs(ref) ** 2)
    p_error = np.mean(np.abs(ref-filtrada) ** 2)
    if p_error == 0:
        return np.inf
    return 10 * np.log10(p_ref / p_error)

y_n = convolucion_senales(x1,x2)
plt.figure()
plt.plot(y_n, label="Convolución")
plt.legend()
plt.show()


y_f = filtrado_frecuencia(x1,x2)

plt.figure()
plt.plot(y_f, label="Filtrado frecuencia")
plt.legend()
plt.show()

snr = snr_db(y_n, y_f)

error_max = np.max(np.abs(y_n - y_f))
print(f"Error absoluto máximo: {error_max:.3e}")
print(f"SNR (dB): {snr}")
print(f"Se considera dentro de tolerancia: {np.allclose(y_n, y_f)}")
