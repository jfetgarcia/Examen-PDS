#!/usr/bin/env python3

import numpy as np
from scipy import signal

Fs = 8000
f_paso = 2000
f_rechazo = 1200
rizado = 0.5
atenuacion = 40

# se trabaja en Hz. Por eso no se usa omega/2
Omega_paso = 2 * Fs * np.tan(np.pi * f_paso / Fs)
Omega_rechazo = 2 * Fs * np.tan(np.pi * f_rechazo / Fs)

nu_p = 1.0
nu_s = Omega_paso / Omega_rechazo

# N es el orden para el filtro
N, Wn = signal.cheb1ord(nu_p, nu_s, rizado, atenuacion, analog=True)

print(f"Orden mínimo = {N}, borde normalizado Wn = {Wn:g}")

# Se usa un prototipo en paso bajos para pasarlo despues
z_paso, p_paso, k_paso = signal.cheby1(N, rizado, Wn, analog=True, output="zpk")

# Obtener funcion de transferencia
b_pb, a_pb = signal.zpk2tf(z_paso, p_paso, k_paso)
print("Numerador del prototipo:", b_pb)
print("Denominador del prototipo:", a_pb)
