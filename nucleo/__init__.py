"""Núcleo matemático de COMBI-TEST LAB."""
from .modelo import (
    ModeloCombinatorio, Parametro, Restriccion,
    construir_modelo, generar_asignaciones_validas,
    producto_cartesiano, combinaciones_indices,
    contar_interacciones_teoricas, universo_interacciones,
    cota_inferior_teorica, generar_suite_voraz,
    generar_suite_aleatoria, medir_cobertura,
    exportar_csv, generar_archivo_pytest,
)
