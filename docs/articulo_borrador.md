# COMBI-TEST LAB: generación voraz de arreglos de cobertura para pruebas combinatorias de software

**Autores:** [Nombres de los integrantes]  
**Filiación:** Escuela Profesional de Ingeniería de Software y Sistemas, Universidad Nacional de Juliaca, Perú.

> Borrador estructural. Este documento no debe presentarse como artículo final hasta incorporar resultados reproducidos, doce referencias bibliográficas verificadas, la plantilla IEEE oficial y los datos del sistema real del equipo.

## Resumen

Las pruebas combinatorias permiten reducir el número de configuraciones evaluadas mediante la cobertura sistemática de interacciones entre parámetros. Este trabajo presenta COMBI-TEST LAB, una herramienta desarrollada en Python para generar suites de cobertura de fuerza dos y tres bajo restricciones lógicas. El núcleo implementa enumeración de configuraciones válidas, construcción voraz basada en ganancia marginal, desempate aleatorio reproducible y medición de cobertura. La evaluación contempla comparación con selección aleatoria y AllPairsPy, treinta ejecuciones con semillas distintas y análisis mediante la prueba de rangos con signo de Wilcoxon. El caso mínimo de validación considera cuatro parámetros con tres valores cada uno, cuyo espacio exhaustivo contiene 81 configuraciones y cuya referencia inferior indicada por el enunciado es nueve para fuerza dos. Los resultados experimentales cuantitativos deberán incorporarse desde los archivos CSV generados por el programa, junto con una instancia de referencia de Colbourn y un sistema real restringido.

**Palabras clave:** pruebas combinatorias, covering arrays, cobertura t-way, algoritmo voraz, restricciones lógicas, pruebas de software.

## Abstract

Combinatorial testing reduces the number of evaluated configurations by systematically covering interactions among input parameters. This paper presents COMBI-TEST LAB, a Python application for generating strength-two and strength-three covering suites under logical constraints. Its core implements valid-configuration enumeration, a greedy construction strategy based on marginal gain, reproducible randomized tie-breaking, and coverage measurement. The experimental protocol includes random selection and AllPairsPy baselines, thirty runs with different seeds, and the Wilcoxon signed-rank test. The minimum validation case includes four parameters with three values each, yielding 81 exhaustive configurations and a reference lower bound of nine for pairwise coverage as specified in the assignment. Quantitative results must be inserted from the generated CSV files, together with a Colbourn reference instance and a real constrained system.

**Keywords:** combinatorial testing, covering arrays, t-way coverage, greedy algorithm, logical constraints, software testing.

## I. Introducción

El crecimiento del número de parámetros y valores de configuración incrementa el costo de la prueba exhaustiva. El principio de multiplicación establece que el espacio de configuraciones es el producto de los tamaños de los dominios. La cobertura combinatoria ofrece una alternativa: seleccionar un subconjunto de configuraciones que cubra las interacciones de una fuerza determinada. El objetivo de este trabajo es diseñar, implementar y evaluar un generador voraz de suites t-way con restricciones lógicas, mediante una aplicación accesible desde una interfaz gráfica.

## II. Trabajos relacionados

La literatura sobre pruebas combinatorias estudia la relación entre interacciones de parámetros y fallos de software [1]. Las estrategias de generación incluyen métodos voraces para construir suites [2], IPOG para cobertura t-way [3] y extensiones que reducen el costo de enumerar interacciones [4]. También se han estudiado restricciones, priorización y evaluación empírica frente a pruebas aleatorias [5], [6]. Los trabajos de medición de cobertura y aplicaciones industriales muestran la necesidad de definir con precisión el espacio de entrada y la validez de las configuraciones [7]–[12]. COMBI-TEST LAB se diferencia como prototipo académico reproducible y de alcance limitado: enumera las configuraciones válidas y aplica una heurística voraz de máxima ganancia marginal.

## III. Fundamento matemático y metodología

### A. Espacio exhaustivo

Para k parámetros con dominios D_i, el total de configuraciones es:

\[
N=\prod_{i=1}^{k}|D_i|.
\]

### B. Interacciones de fuerza t

Para cada subconjunto S de t parámetros se consideran las asignaciones de valores posibles. En ausencia de restricciones:

\[
I_t=\sum_{|S|=t}\prod_{i\in S}|D_i|.
\]

En presencia de restricciones, el universo se define mediante las interacciones que aparecen en al menos una configuración completa válida.

### C. Restricciones

La implicación A→B se evalúa como ¬A∨B. La exclusión de A y B se evalúa como ¬(A∧B). La enumeración aplica poda temprana cuando una asignación parcial viola una restricción ya evaluable.

### D. Algoritmo voraz

En cada iteración se selecciona la configuración válida que cubre la mayor cantidad de interacciones pendientes. Los empates se resuelven mediante un generador pseudoaleatorio controlado por una semilla. El proceso termina cuando el universo de interacciones queda cubierto.

### E. Diseño experimental

- Caso de validación 4×3.
- Caso de configuración de sistema con restricciones, sustituible por un sistema real documentado.
- Treinta semillas independientes.
- Líneas base: selección aleatoria y AllPairsPy.
- Métricas: número de casos, porcentaje de cobertura y tiempo de ejecución (añadir medición temporal si se amplía el script).
- Estadística: prueba de rangos con signo de Wilcoxon para comparaciones pareadas.
- Referencia óptima: incorporar instancia exacta y mínimo conocido de las tablas de Colbourn.

## IV. Resultados

Insertar las tablas generadas por `salidas/resultados_30_repeticiones.csv` y `salidas/resumen_estadistico_wilcoxon.csv`. Incorporar las tres figuras de `experimentos/figuras/`.

**No reportar valores p, medias ni tamaños de suite hasta ejecutar el experimento en el entorno de entrega y revisar los archivos CSV.** La hipótesis de estar a menos del 20% del mínimo de Colbourn no puede evaluarse hasta cargar un mínimo conocido verificable.

## V. Discusión

Analizar si la reducción de casos compensa el costo de generación, la sensibilidad al desempate aleatorio, el efecto de las restricciones y la diferencia frente a AllPairsPy. Considerar amenazas a la validez: tamaño limitado de benchmarks, carácter demostrativo de los datos iniciales, dependencia de la enumeración exhaustiva y posible variación entre versiones de herramientas.

## VI. Conclusiones y trabajo futuro

COMBI-TEST LAB implementa un flujo reproducible para modelar parámetros, restricciones y cobertura t-way. La validación mínima permite comprobar el conteo exhaustivo de 81 configuraciones y la referencia de nueve casos para t=2. Las conclusiones de desempeño deben redactarse después de ejecutar los experimentos y contrastar las líneas base. Como trabajo futuro se propone incorporar generación incremental para espacios grandes, más tipos de restricciones y benchmarks públicos identificados.

## Referencias

[1] D. R. Kuhn, D. R. Wallace, and A. M. Gallo, Jr., “Software Fault Interactions and Implications for Software Testing,” *IEEE Transactions on Software Engineering*, vol. 30, no. 6, pp. 418–421, Jun. 2004, doi: 10.1109/TSE.2004.24.

[2] R. C. Bryce, C. J. Colbourn, and M. B. Cohen, “A Framework of Greedy Methods for Constructing Interaction Test Suites,” in *Proc. 27th Int. Conf. on Software Engineering (ICSE)*, 2005, pp. 146–155, doi: 10.1109/ICSE.2005.1553557.

[3] Y. Lei, R. N. Kacker, D. R. Kuhn, V. Okun, and J. Lawrence, “IPOG: A General Strategy for T-Way Software Testing,” in *Proc. 14th IEEE Int. Conf. and Workshops on the Engineering of Computer-Based Systems (ECBS)*, 2007, pp. 549–556, doi: 10.1109/ECBS.2007.47.

[4] Y. Lei, R. N. Kacker, D. R. Kuhn, V. Okun, and J. Lawrence, “IPOG/IPOG-D: Efficient Test Generation for Multi-way Combinatorial Testing,” *Software Testing, Verification and Reliability*, vol. 18, no. 3, pp. 125–148, 2008, doi: 10.1002/stvr.381.

[5] R. C. Bryce and C. J. Colbourn, “Prioritized Interaction Testing for Pair-wise Coverage with Seeding and Constraints,” *Information and Software Technology*, vol. 48, no. 10, pp. 960–970, 2006, doi: 10.1016/j.infsof.2006.03.004.

[6] M. Grindal, J. Offutt, and S. F. Andler, “Combination Testing Strategies: A Survey,” *Software Testing, Verification and Reliability*, vol. 15, no. 3, pp. 167–199, 2005, doi: 10.1002/stvr.319.

[7] D. R. Kuhn and M. J. Reilly, “An Investigation of the Applicability of Design of Experiments to Software Testing,” in *Proc. 27th Annual NASA/IEEE Software Engineering Workshop*, 2002, pp. 91–95, doi: 10.1109/SEW.2002.1199454.

[8] D. R. Wallace and D. R. Kuhn, “Failure Modes in Medical Device Software: An Analysis of 15 Years of Recall Data,” *International Journal of Reliability, Quality and Safety Engineering*, vol. 8, no. 4, pp. 351–371, 2001, doi: 10.1142/S021853930100058X.

[9] L. S. Ghandehari, J. Czerwonka, Y. Lei, S. Shafiee, R. N. Kacker, and D. R. Kuhn, “An Empirical Comparison of Combinatorial and Random Testing,” in *Proc. IEEE Int. Conf. on Software Testing, Verification and Validation (ICST)*, 2014, pp. 68–77.

[10] W. Wang, S. Sampath, Y. Lei, R. Kacker, D. R. Kuhn, and J. Lawrence, “Using Combinatorial Testing to Build Navigation Graphs for Dynamic Web Applications,” *Software Testing, Verification and Reliability*, vol. 26, no. 4, pp. 318–346, 2016.

[11] D. R. Kuhn, R. N. Kacker, and Y. Lei, “Measuring and Specifying Combinatorial Coverage of Test Input Configurations,” *Innovations in Systems and Software Engineering*, vol. 12, no. 4, pp. 249–261, 2016.

[12] K. Khadka, J. Chandrasekaran, Y. Lei, R. N. Kacker, and D. R. Kuhn, “Synthetic Data Generation Using Combinatorial Testing and Variational Autoencoder,” in *Proc. IEEE Int. Conf. on Software Testing, Verification and Validation Workshops (ICSTW)*, 2023, pp. 228–236.

**Nota bibliográfica:** la lista inicial contiene doce publicaciones localizadas en el repositorio bibliográfico de combinatorial testing de NIST y páginas editoriales/DOI. Antes de entregar, comprobar los metadatos finales y añadir DOI persistentes a las referencias [9]–[12] cuando estén disponibles en la biblioteca institucional. Las referencias [1]–[8] incluyen artículos de revista o congresos indexados; las referencias [3] y [4] documentan IPOG/IPOG-D, línea base académica relevante para el tema.
