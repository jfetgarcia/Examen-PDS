#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as signal
from scipy.io import wavfile
from scipy.fft import dct, idct
from itertools import repeat, compress, groupby, chain

def ilen(iterable):
    # using zip() to wrap the input with 1-tuples which compress() reads as true values.
    return sum(compress(repeat(1), zip(iterable)))

def rle_encode(iterable, *, length_first=True):
    pares = []
    for valor, grupo in groupby(iterable):
        repeticiones = ilen(grupo)
        if length_first:
            pares.append((repeticiones, valor))
        else:
            pares.append((valor, repeticiones))

    return pares

def rle_decode(iterable, *, length_first=True):
    pares = np.asarray(iterable).reshape(-1, 2)

    if length_first:
        repeticiones, valores = pares.T
    else:
        valores, repeticiones = pares.T

    return np.repeat(valores, repeticiones)

def compresion(senal, Fc=3):
    N = 512
    w = signal.windows.hamming(N)

    # Confirmacion de si se ocupa padding
    resto = len(senal) % N
    if resto:
        pad = N - resto
        senal = np.pad(senal, (0, pad), mode="constant")

    muestras = senal.reshape(-1, N)
    muestras_hamming = muestras * w
    # Transformada de Cosenos
    Xw = dct(muestras_hamming, type=2, axis=1, norm="ortho")

    # obteniendo la cuantización
    k = np.arange(N, dtype=np.float64)
    Q = 1 + 10**((3*k)/(2*N))
    Xq = np.round(Xw / Q).astype(np.int32)

    umbral = int(np.floor(N / Fc))
    Xq[:, umbral:] = 0

    pares = []
    for ventana in Xq:
        pares.extend(rle_encode(ventana, length_first=False))

    return np.asarray(pares, dtype=np.int32).ravel()


def descompresion(cm, num_muestras=None):
    N = 512

    # Separacion de los ventanas
    ventanas = []
    inicio = 0
    acumulado = 0

    for i in range(1, cm.size, 2):
        repeticiones = int(cm[i])

        acumulado += repeticiones
        if acumulado == N:
            cw = cm[inicio:i + 1]
            ventanas.append(rle_decode(cw, length_first=False))
            inicio = i + 1
            acumulado = 0

    # Descuantizar
    Xq = np.stack(ventanas)
    k = np.arange(N)
    Q = 1.0 + 10.0 ** (3.0 * k / (2.0 * N))
    bloques_rec = idct(Xq * Q, type=2, axis=1, norm="ortho")

    bloques_rec =  bloques_rec / signal.windows.hamming(N)

    return bloques_rec.ravel()[:num_muestras]


# Codigo especifico para el archivo de prueba
# Esto se podria generalizar mejor

fs, audio = wavfile.read('compresion_de_audio/smash.wav')

print(f"Canales: {audio.ndim}")
print(f"Fs: {fs} Hz")
print(f"Data Type: {audio.dtype}")

audio64 = audio.astype(np.float64)
energia_audio = np.sum(audio64**2)

factores_comp = np.array([1, 2, 2.5, 3, 4, 5, 10, 15, 20])
cr = np.empty(factores_comp.size)
snr = np.empty(factores_comp.size)

for i, Fc in enumerate(factores_comp):
    cm = compresion(audio64, Fc)
    audio64_desc = descompresion(cm, num_muestras=audio64.size)

    cr[i] = audio.nbytes / cm.nbytes

    energia_error = np.sum((audio64 - audio64_desc)**2)

    snr[i] = 10 * np.log10(energia_audio / energia_error)

# Esto solo se usa para la grafica
fc_grafica = 1.0 / factores_comp

plt.figure()
plt.plot(fc_grafica, cr, "o-", label="Filtrado frecuencia")
plt.ylabel("CR")
plt.xlabel("FC")
plt.legend()
plt.show()

plt.figure()
plt.plot(fc_grafica, snr, "o-", label="Filtrado frecuencia")
plt.ylabel("SNR (dB)")
plt.xlabel("FC")
plt.legend()
plt.show()
