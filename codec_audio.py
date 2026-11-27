#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as signal
from scipy.io import wavfile
from scipy.fft import dct
from itertools import repeat, compress, groupby

def ilen(iterable):
    """
    Return the number of items in iterable.

    >>> ilen(x for x in range(1000000) if x % 3 == 0)
    333334
    """
    # using zip() to wrap the input with 1-tuples which compress() reads as true values.
    return sum(compress(repeat(1), zip(iterable)))

def rle_encode(iterable, *, length_first=True):
    """
    >>> "".join(rle_encode("AAAABBBCCDAA"))
    '4A3B2C1D2A'
    >>> "".join(rle_encode("AAAABBBCCDAA", length_first=False))
    'A4B3C2D1A2'
    """
    pares = []
    for valor, grupo in groupby(iterable):
        repeticiones = ilen(grupo)
        if length_first:
            pares.append((repeticiones, valor))
        else:
            pares.append((valor, repeticiones))

    return pares

def compresion(senal):
    N = 512
    w = signal.windows.hamming(N)
    print(senal.shape)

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
    Xq = np.round(Xw / Q)
    # Se elige esto de manera arbitraria como prueba 
    Fc = 3
    umbral = int(np.floor(N / Fc))
    Xq[:, umbral:] = 0

    pares = []
    for ventana in Xq:
        pares.extend(rle_encode(ventana, length_first=False))

    return np.asarray(pares).ravel()











# Codigo especifico para el archivo de prueba
# Esto se podria generalizar mejor

fs, audio = wavfile.read('compresion_de_audio/smash.wav')

print(f"Canales: {audio.ndim}")
print(f"Fs: {fs} Hz")
print(f"Data Type: {audio.dtype}")

res = compresion(audio.astype(np.float64))
print(res.shape)