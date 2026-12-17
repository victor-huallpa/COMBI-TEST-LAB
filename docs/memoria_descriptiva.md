# Memoria descriptiva — COMBI-TEST LAB

## 1. Ficha técnica

**Nombre:** COMBI-TEST LAB  
**Descripción:** Generador de arreglos de cobertura para pruebas combinatorias de software.  
**Institución:** Universidad Nacional de Juliaca.  
**Facultad:** Ciencias de Ingenierías.  
**Escuela:** Ingeniería de Software y Sistemas.  
**Curso:** [Completar nombre oficial del curso].  
**Docente:** Dr. Fidel Huanco Ramos.  
**Equipo:** [Completar nombres de tres o cuatro integrantes].  
**Versión:** 1.0 académica.

## 2. Problema que resuelve

La prueba exhaustiva de un sistema puede requerir evaluar el producto cartesiano de todos los valores de sus parámetros. Cuando aumenta la cantidad de parámetros, el número de configuraciones crece rápidamente. COMBI-TEST LAB aborda este problema mediante suites reducidas que cubren interacciones de fuerza t=2 y t=3, respetando restricciones lógicas entre valores.

## 3. Objetivo general

Desarrollar un sistema en Python que genere arreglos de cobertura combinatoria con un algoritmo voraz propio, evalúe restricciones lógicas, mida la cobertura alcanzada y contraste experimentalmente sus resultados con líneas base.

## 4. Fundamento matemático

El producto cartesiano de los dominios determina el espacio exhaustivo de configuraciones. Para k parámetros con dominios D1,...,Dk, el tamaño es N=∏|Di|. El principio de multiplicación justifica este conteo. Las combinaciones de índices permiten seleccionar los subconjuntos de t parámetros; para cada subconjunto se consideran las asignaciones de valores correspondientes. Las restricciones se modelan mediante lógica proposicional: una implicación A→B equivale a ¬A∨B, mientras que una exclusión prohíbe la conjunción A∧B. El algoritmo voraz resuelve una aproximación del problema de cobertura de conjuntos: en cada paso elige la configuración que cubre más interacciones aún pendientes.

## 5. Módulos y funcionalidades

1. **Gestión de parámetros:** registra nombres y dominios.
2. **Motor lógico:** evalúa implicaciones y exclusiones.
3. **Generador de configuraciones válidas:** aplica poda temprana al enumerar el producto cartesiano.
4. **Generador voraz:** construye suites para t=2 y t=3, con semilla reproducible.
5. **Medición:** calcula cobertura acumulada y cobertura final.
6. **Exportación:** produce CSV y módulos pytest parametrizados.
7. **Experimentación:** compara algoritmo voraz, selección aleatoria y AllPairsPy.
8. **Visualización:** produce curva de cobertura, mapa de calor y coordenadas paralelas.

## 6. Arquitectura y tecnologías

La arquitectura separa la interfaz (`app.py`), el núcleo matemático (`nucleo/`), los experimentos (`experimentos/`), las pruebas (`tests/`) y los datos (`datos/`). El núcleo utiliza Python y algoritmos propios. Streamlit implementa la interfaz; Plotly, las gráficas interactivas; Pandas, el tratamiento de resultados; Matplotlib, las figuras científicas; pytest e Hypothesis, las pruebas; SciPy, la prueba de Wilcoxon; y AllPairsPy, la comparación externa.

## 7. Validación y experimentación

El caso de validación mínima contiene cuatro parámetros de tres valores. El producto exhaustivo debe ser 3⁴=81 y la cota de referencia para t=2 es 3×3=9. Las pruebas automatizadas verifican estos resultados y que la suite cubra el 100% de las interacciones válidas.

El script `experimentos/run_all.py` realiza 30 ejecuciones con semillas diferentes, calcula tamaños de suite y porcentajes de cobertura, aplica Wilcoxon a comparaciones pareadas y guarda resultados CSV. También genera tres figuras PNG con resolución de 300 dpi.

**Resultados numéricos:** completar a partir de `salidas/resultados_30_repeticiones.csv` y `salidas/resumen_estadistico_wilcoxon.csv` después de ejecutar el experimento en el entorno definitivo. No insertar cifras no reproducidas.

## 8. Limitaciones y trabajo pendiente

El benchmark de despliegue web incluido es demostrativo y no sustituye el sistema real requerido por el enunciado. Se debe incorporar una configuración real con restricciones, documentar su procedencia y seleccionar una instancia identificable de las tablas de Colbourn para evaluar la hipótesis de desviación menor al 20%. El campo `known_minimum` está sin completar hasta disponer de la fuente exacta.

## 9. Enlaces

- Repositorio: [Agregar URL de GitHub/GitLab].
- Video de demostración (máximo cinco minutos): [Agregar enlace].
- Versión Zenodo/DOI (opcional): [Agregar enlace].
