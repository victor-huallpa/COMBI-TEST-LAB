# Manual de usuario — COMBI-TEST LAB

## 1. Introducción y propósito

COMBI-TEST LAB es una aplicación para reducir el número de casos de prueba mediante arreglos de cobertura combinatoria. En lugar de probar todas las configuraciones posibles, construye una suite que cubre todas las interacciones válidas de fuerza dos o tres.

## 2. Requisitos e instalación

Se requiere Python 3.10 o superior y las dependencias listadas en `requirements.txt`. En Windows, siga el archivo `INSTALACION_Y_EJECUCION.txt`.

## 3. Ejecución

Desde la carpeta del proyecto, active el entorno virtual y ejecute:

```bat
streamlit run app.py
```

La aplicación se abre en el navegador en `http://localhost:8501`.

## 4. Pantalla principal

La pantalla contiene:
- Barra lateral: selección de ejemplo, fuerza de cobertura y semilla.
- Registro de parámetros: tabla editable con nombre y valores.
- Restricciones lógicas: formulario para implicaciones y exclusiones.
- Generación: botón que ejecuta el algoritmo voraz.
- Resultados: métricas, tabla de casos y visualizaciones.
- Exportación: descargas CSV y pytest.

## 5. Procedimiento de uso

### 5.1 Cargar un ejemplo
En la barra lateral, seleccione una configuración y pulse **Cargar configuración seleccionada**. El caso 4×3 permite reproducir la validación mínima del enunciado.

### 5.2 Registrar parámetros
En la tabla, escriba un nombre por parámetro. En la columna de valores, separe cada alternativa mediante comas. Ejemplo:

| Parámetro | Valores |
|---|---|
| Sistema operativo | Linux, Windows |
| Navegador | Chrome, Firefox, Edge |

Cada dominio debe contener al menos un valor. Los nombres deben ser únicos y los valores no deben repetirse dentro de un dominio.

### 5.3 Registrar restricciones
Abra el apartado **Agregar una implicación o exclusión**.

- **Implica**: si se cumple el valor A, también debe cumplirse el valor B. Se representa como A → B.
- **Excluye**: no se permite que A y B ocurran simultáneamente.

Seleccione ambos parámetros y sus valores y pulse **Agregar restricción**.

### 5.4 Generar la suite
Seleccione t=2 para cobertura de pares o t=3 para cobertura de ternas. Defina una semilla y pulse **Generar suite de pruebas**.

### 5.5 Interpretar los indicadores
- **Producto exhaustivo**: número de configuraciones antes de aplicar restricciones.
- **Configuraciones válidas**: configuraciones que satisfacen todas las restricciones.
- **Interacciones teóricas**: total de interacciones t-way sin restricciones.
- **Interacciones válidas**: interacciones presentes en al menos una configuración completa válida.
- **Casos generados**: tamaño de la suite construida.
- **Cobertura**: porcentaje de interacciones válidas cubiertas.

Una cobertura de 100% significa que cada interacción válida de fuerza t aparece al menos una vez en la suite.

### 5.6 Visualizaciones
- Curva acumulada: muestra cómo aumenta la cobertura a medida que se agregan casos.
- Mapa de calor: muestra qué interacciones se cubren tras 1, 3, 6 y todos los casos.
- Coordenadas paralelas: representa las configuraciones de la suite final.

### 5.7 Exportar resultados
Pulse **Descargar suite CSV** para guardar las filas de configuración. Pulse **Descargar pruebas pytest** para obtener un archivo de pruebas parametrizadas que comprueba dominios y restricciones.

## 6. Mensajes de error frecuentes

| Mensaje o situación | Causa probable | Solución |
|---|---|---|
| Nombres repetidos | Dos parámetros tienen el mismo nombre | Asigne nombres únicos |
| Dominio vacío | Un parámetro no tiene valores | Ingrese al menos un valor |
| No existe configuración válida | Las restricciones son contradictorias | Revise implicaciones y exclusiones |
| Fuerza t inválida | Hay menos parámetros que la fuerza seleccionada | Registre más parámetros o reduzca t |
| Falta una librería | No se instalaron las dependencias | Ejecute `pip install -r requirements.txt` |

## 7. Preguntas frecuentes

**¿Qué significa t=2?**  
Que se cubren todas las combinaciones válidas de valores para cada par de parámetros.

**¿Qué significa t=3?**  
Que se cubren todas las combinaciones válidas para cada grupo de tres parámetros.

**¿La suite contiene todas las configuraciones?**  
No necesariamente. Busca cubrir todas las interacciones requeridas con menos casos que el producto exhaustivo.

**¿Para qué sirve la semilla?**  
Controla los desempates aleatorios del algoritmo voraz y permite reproducir una ejecución.

**¿Qué ocurre si agrego restricciones?**  
Se excluyen las configuraciones incompatibles y el universo de cobertura se limita a las interacciones que pueden aparecer en alguna configuración completa válida.

**¿La cota de referencia siempre es alcanzable?**  
No. El producto de los t dominios más grandes es una referencia teórica solicitada por el enunciado; no garantiza el tamaño óptimo, especialmente con restricciones.

## 8. Alcance de la versión

La versión actual enumera configuraciones completas válidas antes de construir la suite. Para sistemas con dominios extremadamente grandes se requiere ampliar el algoritmo con generación incremental o técnicas de escalabilidad.
