# Análisis de complejidad y conteo de operaciones

Sean:
- `k`: número de parámetros.
- `d_i`: tamaño del dominio del parámetro i.
- `N = ∏ d_i`: configuraciones exhaustivas.
- `M`: configuraciones válidas después de restricciones.
- `Q`: número de interacciones válidas de fuerza t.
- `s`: número de casos seleccionados por la suite.
- `C(k,t)`: número de subconjuntos de t parámetros.

## Enumeración de configuraciones válidas

En el peor caso sin restricciones, se visitan las N asignaciones. Cada asignación puede requerir comprobar hasta r restricciones. El costo superior simplificado es O(N·r), además del costo de construir cada asignación. La poda temprana puede reducir el número de ramas visitadas, pero no cambia el peor caso exponencial del producto cartesiano.

## Construcción del universo de interacciones

Cada configuración válida produce C(k,t) interacciones. La construcción directa tiene costo O(M·C(k,t)) en cantidad de interacciones insertadas, sin contar el costo de hashing de las tuplas.

## Algoritmo voraz

En cada iteración se evalúa la ganancia de cada fila todavía disponible. En el peor caso se realizan hasta M evaluaciones en la primera iteración, M−1 en la siguiente y así sucesivamente. Si cada intersección examina hasta C(k,t) interacciones, una cota superior simplificada es O(s·M·C(k,t)); en el peor caso s≤M, por lo que puede alcanzar O(M²·C(k,t)). El almacenamiento de las interacciones por fila y del universo es O(M·C(k,t)+Q).

El algoritmo es una heurística voraz de cobertura de conjuntos. No garantiza encontrar una suite de tamaño óptimo.

## Conteo operacional implementado

La función `generar_suite_voraz` registra:
- `evaluaciones_ganancia`: cantidad de veces que se calcula la ganancia marginal de una fila.
- `interacciones_examinadas`: suma del número de interacciones de las filas evaluadas.

Estos contadores representan trabajo algorítmico observable, no instrucciones de CPU ni una cuenta exacta de operaciones de máquina.

## Contraste experimental

`experimentos/run_all.py` guarda por semilla:
- tiempo medido con `time.perf_counter()` en segundos;
- evaluaciones de ganancia;
- interacciones examinadas;
- tamaño de suite y cobertura.

Para el informe se debe comparar el crecimiento de los contadores con el tiempo observado, usando los mismos benchmarks, equipo, versión de Python y dependencias. No extrapolar a sistemas grandes a partir de los dos casos de demostración.
