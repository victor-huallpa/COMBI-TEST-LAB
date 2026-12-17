# COMBI-TEST LAB

**Generador de arreglos de cobertura para pruebas combinatorias de software**

Proyecto académico para el curso de Combinatoria / Matemática Discreta. Implementa generación voraz de suites de pruebas de fuerza t=2 y t=3, con restricciones lógicas, medición de cobertura y comparación experimental.

## 1. Funcionalidades

- Registro de parámetros y dominios.
- Cálculo del producto cartesiano exhaustivo.
- Conteo de interacciones t-way no restringidas y válidas.
- Restricciones de tipo implicación (`A -> B`) y exclusión (`no A y B`).
- Generador voraz con desempate aleatorio reproducible por semilla.
- Línea base de selección aleatoria.
- Contraste con AllPairsPy en los experimentos.
- Medición de cobertura acumulada.
- Exportación a CSV y pruebas parametrizadas para pytest.
- Experimentos con 30 semillas, Wilcoxon y tres figuras PNG a 300 dpi.

## 2. Requisitos

- Python 3.10 o superior.
- Windows 10/11, Linux o macOS.
- Conexión a internet durante la instalación de dependencias.

## 3. Instalación rápida en Windows

1. Descomprima el ZIP.
2. Abra la carpeta `COMBI_TEST_LAB`.
3. En la barra de direcciones del Explorador escriba `cmd` y presione Enter.
4. Ejecute:

```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Consulte `INSTALACION_Y_EJECUCION.txt` para instrucciones completas y solución de errores.

## 4. Ejecutar la aplicación

```bat
streamlit run app.py
```

Se abrirá la interfaz en el navegador. Si no se abre automáticamente, visite `http://localhost:8501`.

## 5. Ejecutar pruebas

```bat
pytest -q
```

Las pruebas de propiedades usan Hypothesis.

## 6. Ejecutar experimento completo

Desde la raíz del proyecto:

```bat
python experimentos\run_all.py
```

El comando regenera:

- `salidas/resultados_30_repeticiones.csv`
- `salidas/resumen_estadistico_wilcoxon.csv`
- `experimentos/figuras/01_cobertura_acumulada.png`
- `experimentos/figuras/02_mapa_calor_interacciones.png`
- `experimentos/figuras/03_coordenadas_paralelas.png`

## 7. Estructura

```text
COMBI_TEST_LAB/
├── app.py
├── nucleo/
│   ├── __init__.py
│   └── modelo.py
├── experimentos/
│   ├── run_all.py
│   └── figuras/
├── tests/
│   ├── test_nucleo.py
│   └── test_propiedades.py
├── datos/
│   └── benchmarks.json
├── docs/
├── salidas/
├── requirements.txt
├── README.md
├── INSTALACION_Y_EJECUCION.txt
├── instalar_windows.bat
└── iniciar_windows.bat
```

## 8. Fundamento matemático

Para parámetros `P1,...,Pk`, el número de configuraciones exhaustivas es:

\[
N = \prod_{i=1}^{k}|D_i|
\]

Una interacción de fuerza `t` selecciona `t` parámetros distintos y un valor de cada dominio. Sin restricciones, el total es:

\[
I_t = \sum_{S \subseteq \{1,\ldots,k\}, |S|=t}\prod_{i\in S}|D_i|
\]

Con restricciones, el universo cubierto se construye a partir de las interacciones que aparecen en al menos una configuración completa válida. El algoritmo voraz selecciona en cada iteración la configuración que cubre el mayor número de interacciones aún no cubiertas. Los empates se resuelven aleatoriamente, controlados por una semilla.

La referencia `producto de los t dominios más grandes` se muestra como cota teórica solicitada por el enunciado. En presencia de restricciones, debe interpretarse con cautela: no necesariamente es una cota inferior estricta del problema restringido.

## 9. Alcance y limitaciones documentadas

- El ejemplo `validacion_4x3` reproduce 81 configuraciones exhaustivas y cota de referencia 9 para t=2.
- `despliegue_web_demo` es un escenario ilustrativo con restricciones lógicas; no representa un sistema productivo real.
- No se carga un mínimo oficial de Colbourn porque el equipo debe identificar y citar la instancia exacta de la tabla de referencia. El campo `known_minimum` queda en `null` hasta completar esa evidencia.
- El generador enumera configuraciones completas válidas. Para dominios muy grandes, el crecimiento combinatorio puede exigir técnicas adicionales de generación incremental.
- El artículo y el póster deben actualizarse con resultados experimentales reproducidos y datos reales del equipo antes de la entrega final.

## 10. Integridad académica

El núcleo combinatorio está implementado en Python con algoritmos propios y biblioteca estándar. AllPairsPy se utiliza únicamente como línea base experimental, no para construir la suite principal. Las dependencias, herramientas y fuentes externas deben declararse en la versión final del trabajo.

## 11. Equipo

Completar antes de presentar:

- Integrante 1: [Nombre completo]
- Integrante 2: [Nombre completo]
- Integrante 3: [Nombre completo]
- Integrante 4: [Nombre completo]
- Docente: Dr. Fidel Huanco Ramos
- Universidad Nacional de Juliaca

## Fuentes bibliográficas iniciales

El borrador del artículo incluye una bibliografía inicial sobre interacción de fallos, estrategias voraces, IPOG/IPOG-D, restricciones y medición de cobertura. La lista debe cotejarse con la biblioteca institucional antes de la versión final. Referencias de contexto: NIST, *Combinatorial Methods for Trust and Assurance ACTS*, y las publicaciones identificadas en `docs/articulo_borrador.md`.

## Ejecución rápida en Windows

- Doble clic en `instalar_windows.bat` para crear el entorno e instalar dependencias.
- Doble clic en `iniciar_windows.bat` para abrir la aplicación.
- Ejecutar `experimentos/ejecutar_experimentos_windows.bat` para regenerar los experimentos.
