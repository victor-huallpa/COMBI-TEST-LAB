# Lista de verificación frente al enunciado

| Requisito del documento | Implementación | Estado |
|---|---|---|
| Python 3.10+ | Núcleo Python | Incluido |
| Interfaz Streamlit | `app.py` | Incluido |
| Núcleo propio | `nucleo/modelo.py` | Incluido |
| Producto cartesiano y conteo | `producto_cartesiano`, `total_exhaustivo` | Incluido |
| Conteo C(k,t) e interacciones | `combinaciones_indices`, `contar_interacciones_teoricas` | Incluido |
| Implicaciones y exclusiones | Evaluación lógica propia | Incluido |
| Voraz t=2 y t=3 con semilla | `generar_suite_voraz` | Incluido |
| Cobertura y cota de referencia | Funciones del núcleo y métricas UI | Incluido |
| Exportación CSV y pytest | Exportadores del núcleo | Incluido |
| Validación 4×3: 81 y 9 | Pruebas automatizadas | Incluido |
| Pytest e Hypothesis | Carpeta `tests/` | Incluido |
| Contraste AllPairsPy | Script experimental | Incluido; ejecutar |
| 30 repeticiones y Wilcoxon | `experimentos/run_all.py` | Incluido; ejecutar |
| CSV de resultados | Script experimental | Se genera al ejecutar |
| Tres figuras PNG a 300 dpi | Script experimental | Se generan al ejecutar |
| Sistema real con restricciones | Datos del equipo aún no proporcionados | Pendiente |
| Instancia de Colbourn y mínimo | Referencia exacta aún no proporcionada | Pendiente |
| Análisis temporal y conteo de operaciones | Conteo conceptual; cronometraje ampliable | Parcial |
| Manual de usuario | `docs/manual_usuario.md` | Incluido |
| Memoria descriptiva | `docs/memoria_descriptiva.md` | Incluido |
| Póster 90×120 / A0 | Contenido base y discrepancia documentada | Pendiente de maquetación/confirmación |
| Artículo IEEE 6–8 páginas y 12 referencias | Borrador estructural | Pendiente de resultados, fuentes y plantilla |
| Video de demostración | Guion no generado; debe grabarse | Pendiente |
| GitHub/GitLab y commits | No se puede crear en una cuenta externa sin acceso | Pendiente |

## Observación sobre el alcance

La entrega contiene una base funcional de software y documentación. Los elementos marcados como pendientes dependen de información externa del equipo, ejecución en el entorno de destino, plantilla oficial o acceso a servicios externos. No deben declararse como concluidos sin completar esas acciones.
