# Examen-PDS

Examen curso de Procesamiento Digital de Señales 

## Archivos del directorio

| File | Descripción |
| --- | --- |
| `README.md` | Descripción general del contenido del proyecto. |
| `Tarea-5-reporte.pdf` | Reporte de resultados de la tarea. |
| `dft_signal.py` | Calcula y grafica la DFT de la señal con ruido. |
| `environment.yml` | Archivo con dependencias para crear ambiente de conda |
| `filter_signal.py` | Filtra el ruido armónico de 60 Hz, calcula métricas de calidad y genera el audio filtrado. |
| `la_muerte_del_angel.wav` | Audio original utilizado como señal de referencia. |
| `la_muerte_del_angel_power_noise.wav` | Audio contaminado con ruido armónico de 60 Hz. |
| `pole_zero.py` | Grafica los polos, los ceros y la respuesta en frecuencia del filtro peine IIR. |
| `sdft_signal.py` | Analiza y grafica el espectro de la señal en cuatro ventanas temporales. |

## Preparar ambiente
1.  Ejecutar archivo de ambiente 
```
conda env create -f environment.yml
conda activate pds-examen
```
2. Ejemplo de usar script
```
python3 pregunta1.py
```
3. Salir de ambiente
```
conda deactivate
```

## Troubleshooting
When installing the conda enviroment. The base enviroment might not activate. This can
result in the `conda` commands not being recognized. This can be fixed by running the
conda binary as follows:
```
<PATH TO MINIFORGE INSTALL>/miniforge3/bin/conda init
```
The terminal should show `(base)` at the start of the line if the conda base
enviroment was succesfully enabled.

