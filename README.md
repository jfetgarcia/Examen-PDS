# Examen-PDS

Examen curso de Procesamiento Digital de Señales 

## Archivos del directorio

| File | Descripción |
| --- | --- |
| `README.md` | Descripción general del contenido del proyecto. |
| `Examen.pdf` | Reporte de resultados del Examen |
| `dft_signal.py` | Calcula y grafica la DFT de la señal con ruido. |
| `environment.yml` | Archivo con dependencias para crear ambiente de conda |
| `pregunta1.py` | Realiza modulación de pregunta 1 |
| `pregunta2.py` | Realiza filtrado en frecuencia de pregunta 2 |
| `codec_audio.py` | Hace compresion y decompresion de audio pregunta 3 |
| `filtro_iir.py` | Obtiene orden del filtro y forma del filtro pregunta 4 |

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

