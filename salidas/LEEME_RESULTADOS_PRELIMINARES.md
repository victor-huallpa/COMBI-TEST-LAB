# Resultados preliminares incluidos

Los CSV y PNG incluidos se generaron ejecutando el script de 30 repeticiones en el entorno de construcción.

**Limitación de esta corrida:** AllPairsPy no estaba instalado en dicho entorno. Por eso las columnas de AllPairsPy están vacías y no existe comparación estadística contra esa herramienta en estos archivos.

Además, `known_minimum` está en `null` en los benchmarks. Por tanto, no se puede aceptar ni rechazar la hipótesis de estar a menos del 20% del mínimo de Colbourn.

Después de instalar `requirements.txt`, ejecute:

```bat
python experimentos\run_all.py
```

El script regenerará CSV y figuras; AllPairsPy se incorporará si se instaló correctamente. Para evaluar la hipótesis de Colbourn, primero complete el mínimo verificado y su referencia en `datos/benchmarks.json`.
