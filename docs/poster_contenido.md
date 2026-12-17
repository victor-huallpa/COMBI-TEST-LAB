# Póster científico — COMBI-TEST LAB

**Formato de trabajo:** vertical, 90 × 120 cm, de acuerdo con la sección 5.5 del documento.  
**Nota:** el enunciado también menciona A0 en la sección inicial. Confirmar con el docente cuál de los dos formatos prevalece antes de imprimir.

## Encabezado
- COMBI-TEST LAB
- Generación de arreglos de cobertura para pruebas combinatorias de software
- Integrantes: [Nombres]
- Universidad Nacional de Juliaca — Facultad de Ciencias de Ingenierías
- Escuela Profesional de Ingeniería de Software y Sistemas
- Curso y docente: [Completar] — Dr. Fidel Huanco Ramos
- Logotipo institucional: [Insertar archivo oficial]

## Problema
La prueba exhaustiva crece como el producto de los dominios de los parámetros. Evaluar todas las configuraciones puede ser costoso.

## Pregunta
¿Puede un algoritmo voraz generar suites reducidas que cubran el 100% de las interacciones válidas de fuerza dos y tres, respetando restricciones lógicas?

## Hipótesis
El algoritmo voraz genera suites completas con tamaño competitivo frente a AllPairsPy y se mantiene a menos del 20% del mínimo conocido de la instancia seleccionada de Colbourn. Esta hipótesis debe evaluarse con una instancia identificada y datos experimentales reproducidos.

## Fundamento matemático
- Producto cartesiano: N = ∏ |D_i|.
- Implicación: A → B ≡ ¬A ∨ B.
- Exclusión: ¬(A ∧ B).
- Cobertura t-way: todas las interacciones válidas de cada subconjunto de t parámetros deben aparecer al menos una vez.
- Algoritmo voraz: máxima ganancia marginal por iteración.

## Arquitectura
Interfaz Streamlit → Modelo matemático → Restricciones lógicas → Generador voraz → Medición → Exportación y experimentos.

## Validación mínima
Cuatro parámetros, tres valores por parámetro:
- Producto exhaustivo: 3⁴ = 81.
- Cota de referencia para t=2: 3 × 3 = 9.
- Criterio de aceptación: cobertura del 100%.

## Resultados
Insertar:
1. `01_cobertura_acumulada.png`
2. `02_mapa_calor_interacciones.png`
3. `03_coordenadas_paralelas.png`

Añadir tabla de medias, desviaciones estándar y p-valores desde `resumen_estadistico_wilcoxon.csv`.

## Conclusiones
Redactar únicamente después de ejecutar los experimentos. Informar cobertura, reducción de casos, comparación con las líneas base y limitaciones.

## Código QR
Insertar QR al repositorio o al video de demostración de hasta cinco minutos.
