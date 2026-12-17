# Manual Visual y Funcional de COMBI-TEST LAB

Este documento describe **qué hace** el proyecto **COMBI-TEST LAB** y **cómo funciona en su parte visual**, detallando cada sección de la interfaz gráfica desarrollada en Streamlit (`app.py`).

---

## 1. ¿Qué es y qué hace el proyecto?

**COMBI-TEST LAB** es una aplicación web interactiva orientada a la ingeniería de software y la matemática discreta. Su objetivo principal es **generar arreglos de cobertura óptimos o aproximados (suites de pruebas combinatorias)** de fuerza $t = 2$ (pares) o $t = 3$ (ternas), permitiendo:
1. **Modelar dominios de prueba**: Registrar parámetros y sus respectivos valores discretos.
2. **Aplicar restricciones lógicas**: Definir reglas de implicación ($A \rightarrow B$) o exclusión ($\neg(A \land B)$) para descartar combinaciones inválidas o físicamente imposibles.
3. **Generación Voraz (Greedy)**: Construir una suite reducida de casos de prueba que cubra todas las interacciones válidas de pares o ternas.
4. **Visualización Interactiva**: Analizar métricas clave, gráficos de cobertura acumulada, mapas de calor de interacciones y diagramas de coordenadas paralelas.
5. **Exportación y Automatización**: Descargar los resultados en formato CSV o en código fuente parametrizado para **pytest**.

---

## 2. Funcionamiento de la Parte Visual (`app.py`)

La interfaz de usuario está construida utilizando **Streamlit**, estructurándose en una barra lateral de configuración (*Sidebar*) y un panel principal dividido en etapas secuenciales.

### A. Barra Lateral (Sidebar): Configuración Global
* **Cargador de Ejemplos (Benchmarks)**: Permite seleccionar plantillas predefinidas almacenadas en `datos/benchmarks.json` (por ejemplo, escenarios de despliegue web o validaciones). Al pulsar *"Cargar configuración seleccionada"*, la interfaz se actualiza automáticamente con los parámetros y restricciones del ejemplo.
* **Fuerza de Cobertura ($t$)**: Un selector numérico para elegir entre **2** (cobertura por pares, la más común en testing) o **3** (cobertura por ternas).
* **Semilla Aleatoria**: Un campo numérico para fijar la semilla del generador pseudoaleatorio, garantizando la **reproducibilidad** de los desempates en el algoritmo voraz.

---

### B. Sección 1: Registro de Parámetros y Dominios
* **Componente Visual**: Una tabla interactiva y dinámica (`st.data_editor`).
* **Uso**: El usuario puede modificar los nombres de los parámetros y escribir sus valores separados por comas (ej. valores `activo, inactivo, pendiente`). Las filas se pueden añadir o eliminar en tiempo real.
* **Validación**: La aplicación valida automáticamente que los nombres sean únicos y procesa los dominios para construir el espacio de trabajo.

---

### C. Sección 2: Restricciones Lógicas
* **Componente Visual**: Un formulario desplegable (`st.expander` y `st.form`) con selectores dinámicos en columnas.
* **Uso**: Permite relacionar parámetros de forma intuitiva:
  * Seleccionar el tipo de regla: `implica` o `excluye`.
  * Elegir el **Parámetro A** y uno de sus **Valores A**.
  * Elegir el **Parámetro B** (excluyendo automáticamente al parámetro A) y su **Valor B**.
* **Visualización de Restricciones**: Debajo del formulario, una tabla muestra las restricciones activas actualmente, acompañadas de un botón para eliminarlas todas si se desea reiniciar el diseño.

---

### D. Sección 3: Generación y Validación de la Suite
* **Componente Visual**: Un botón principal de acción (*"⚙️ Generar suite de pruebas"*).
* **Indicadores Métricos (`st.metric`)**: Una vez generado el conjunto, se despliega una barra con 5 métricas clave en tarjetas limpias:
  1. **Producto exhaustivo**: Total de combinaciones posibles sin restricciones ($N = \prod |D_i|$).
  2. **Configuraciones válidas**: Número de combinaciones que respetan las restricciones lógicas.
  3. **Interacciones teóricas**: Cantidad total de interacciones de fuerza $t$.
  4. **Interacciones válidas**: Interacciones que efectivamente deben cubrirse.
  5. **Casos generados**: El tamaño de la suite de pruebas resultante (la eficiencia del algoritmo voraz).

---

### E. Visualizaciones Avanzadas (Gráficos Interactivos con Plotly)
La aplicación incluye herramientas visuales interactivas impulsadas por **Plotly** para auditar la calidad del arreglo generado:

1. **Gráfico de Cobertura Acumulada**:
   * *Qué muestra*: Una línea con marcadores que ilustra cómo evoluciona el porcentaje de cobertura acumulada de interacciones a medida que se añaden más casos de prueba a la suite. Permite ver el rendimiento decreciente marginal del algoritmo voraz.
2. **Mapa de Calor de Interacciones (Heatmap)**:
   * *Qué muestra*: Una matriz visual de presencia/ausencia de cobertura por cada interacción (columnas) evaluada en diferentes prefijos de la suite (por ejemplo, los primeros 1, 3, 6 casos y la totalidad). Utiliza una escala de colores en tonos azules (`Blues`) para identificar claramente el momento en que cada interacción queda cubierta.
3. **Coordenadas Paralelas (Parallel Coordinates)**:
   * *Qué muestra*: Un diagrama multidimensional donde cada eje vertical representa un parámetro del sistema y cada línea horizontal representa un caso de prueba de la suite. Facilita la inspección visual de la distribución espacial y la diversidad de las combinaciones generadas.

---

### F. Sección de Exportación
* **Componentes Visuales**: Botones de descarga directa (`st.download_button`).
* **Opciones**:
  * **Descargar suite CSV**: Exporta el arreglo en formato de valores separados por comas para su uso en otras herramientas de testing.
  * **Descargar pruebas pytest**: Genera un archivo `.py` listo para ejecutarse con el framework **pytest**, conteniendo la suite estructurada en pruebas parametrizadas.

---

## 3. Resumen de Tecnologías Visuales y de Interfaz

* **Framework Web**: Streamlit (Python).
* **Gráficos interactivos**: Plotly Express.
* **Manipulación de datos**: Pandas.
* **Estilo**: Diseño fluido (`layout="wide"`) optimizado para visualización de tablas anchas y gráficos complejos.
