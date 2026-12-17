"""Ejecuta el experimento completo y regenera CSV y figuras.

Comando desde la carpeta raíz:
    python experimentos/run_all.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
import warnings
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import pandas as pd
import matplotlib.pyplot as plt

from nucleo.modelo import (
    construir_modelo, generar_suite_voraz, generar_suite_aleatoria,
    generar_asignaciones_validas, universo_interacciones,
    interacciones_de_fila, cota_inferior_teorica,
)

OUT = ROOT / "salidas"
FIG = ROOT / "experimentos" / "figuras"
OUT.mkdir(exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)


def generar_allpairs(modelo, t):
    try:
        from allpairspy import AllPairs
    except ImportError:
        return None
    nombres = modelo.nombres
    dominios = [list(p.valores) for p in modelo.parametros]

    def filtro(fila_parcial):
        parcial = {nombres[i]: str(v) for i, v in enumerate(fila_parcial)}
        from nucleo.modelo import restriccion_parcial_valida
        return all(restriccion_parcial_valida(parcial, r) for r in modelo.restricciones)

    filas = []
    for fila in AllPairs(dominios, n=t, filter_func=filtro):
        filas.append({nombres[i]: str(fila[i]) for i in range(len(nombres))})
    return filas


def wilcoxon_seguro(a, b):
    try:
        from scipy.stats import wilcoxon
        if len(a) != len(b) or len(a) < 2:
            return None
        if all(x == y for x, y in zip(a, b)):
            return 1.0
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return float(wilcoxon(a, b, zero_method="wilcox", alternative="two-sided").pvalue)
    except Exception:
        return None


def curva_cobertura(suite, modelo, t, universo, max_casos):
    cubiertas = set()
    valores = [0.0]
    for fila in suite[:max_casos]:
        cubiertas.update(interacciones_de_fila(fila, modelo.nombres, t))
        valores.append(100.0 * len(cubiertas & universo) / len(universo) if universo else 100.0)
    return valores


def crear_figuras(modelo, t, voraz, aleatoria, allpairs, universo, cota, nombre):
    # Figura 1: cobertura acumulada por cantidad de casos.
    max_casos = max(len(voraz), len(aleatoria), len(allpairs or []), cota, 1)
    fig, ax = plt.subplots(figsize=(10, 5.8))
    for etiqueta, suite in [
        ("Voraz", voraz), ("Aleatoria", aleatoria),
        ("AllPairsPy", allpairs if allpairs is not None else [])
    ]:
        if suite:
            curva = curva_cobertura(suite, modelo, t, universo, max_casos)
            ax.plot(range(len(curva)), curva, marker="o", markersize=3, label=etiqueta)
    ax.axvline(cota, linestyle="--", label=f"Cota de referencia = {cota}")
    ax.set_xlabel("Número de casos de prueba")
    ax.set_ylabel("Cobertura acumulada (%)")
    ax.set_ylim(0, 105)
    ax.set_title(f"Cobertura acumulada · {nombre}")
    ax.grid(True, alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG / "01_cobertura_acumulada.png", dpi=300)
    plt.close(fig)

    # Figura 2: mapa de calor de interacciones cubiertas tras 1, 3, 6 y todos los casos.
    interacciones = sorted(universo, key=str)
    snapshots = [1, 3, 6, len(voraz)]
    matriz = []
    etiquetas = []
    for n in snapshots:
        prefijo = voraz[:n]
        cubiertas = set()
        for fila in prefijo:
            cubiertas.update(interacciones_de_fila(fila, modelo.nombres, t))
        matriz.append([1 if x in cubiertas else 0 for x in interacciones])
        etiquetas.append(f"Primeros {min(n, len(voraz))} casos")
    fig, ax = plt.subplots(figsize=(12, 4.8))
    ax.imshow(matriz, aspect="auto", interpolation="nearest", vmin=0, vmax=1)
    ax.set_yticks(range(len(etiquetas)), etiquetas)
    ax.set_xlabel("Interacciones válidas (cada columna representa una interacción)")
    ax.set_title("Mapa de calor de interacciones cubiertas")
    fig.tight_layout()
    fig.savefig(FIG / "02_mapa_calor_interacciones.png", dpi=300)
    plt.close(fig)

    # Figura 3: coordenadas paralelas de la suite final.
    indices = []
    for p in modelo.parametros:
        indices.append([p.valores.index(f[p.nombre]) for f in voraz])
    fig, ax = plt.subplots(figsize=(11, 5.8))
    posiciones = list(range(len(modelo.parametros)))
    for fila_idx in range(len(voraz)):
        ax.plot(posiciones, [indices[j][fila_idx] for j in range(len(indices))],
                alpha=0.35, linewidth=1)
    ax.set_xticks(posiciones, modelo.nombres, rotation=20, ha="right")
    ax.set_ylabel("Índice ordinal del valor en el dominio")
    ax.set_title("Coordenadas paralelas de la suite voraz")
    ax.grid(True, alpha=0.25)
    fig.tight_layout()
    fig.savefig(FIG / "03_coordenadas_paralelas.png", dpi=300)
    plt.close(fig)


def main():
    config_path = ROOT / "datos" / "benchmarks.json"
    benchmarks = json.loads(config_path.read_text(encoding="utf-8"))
    filas_resultados = []
    filas_estadistica = []

    for key, cfg in benchmarks.items():
        modelo = construir_modelo(cfg)
        t = 2
        allpairs = generar_allpairs(modelo, t)
        tamanos_voraz, tamanos_aleatorios, tamanos_allpairs = [], [], []
        mejor_voraz = None
        mejor_aleatorio = None

        for semilla in range(30):
            inicio = time.perf_counter()
            res_v = generar_suite_voraz(modelo, t, semilla)
            tiempo_voraz = time.perf_counter() - inicio
            res_a = generar_suite_aleatoria(modelo, t, semilla)
            if mejor_voraz is None or len(res_v["suite"]) < len(mejor_voraz):
                mejor_voraz = res_v["suite"]
            if mejor_aleatorio is None or len(res_a["suite"]) < len(mejor_aleatorio):
                mejor_aleatorio = res_a["suite"]
            tamanos_voraz.append(len(res_v["suite"]))
            tamanos_aleatorios.append(len(res_a["suite"]))
            if allpairs is not None:
                tamanos_allpairs.append(len(allpairs))
            filas_resultados.append({
                "benchmark": key, "semilla": semilla, "fuerza_t": t,
                "algoritmo_voraz_casos": len(res_v["suite"]),
                "aleatorio_casos": len(res_a["suite"]),
                "allpairspy_casos": len(allpairs) if allpairs is not None else None,
                "cobertura_voraz_pct": res_v["cobertura"]["porcentaje"],
                "cobertura_aleatoria_pct": res_a["cobertura"]["porcentaje"],
                "tiempo_voraz_segundos": tiempo_voraz,
                "evaluaciones_ganancia_voraz": res_v["conteo_operaciones"]["evaluaciones_ganancia"],
                "interacciones_examinadas_voraz": res_v["conteo_operaciones"]["interacciones_examinadas"],
                "cobertura_allpairspy_pct": (
                    __import__("nucleo.modelo", fromlist=["medir_cobertura"])
                    .medir_cobertura(allpairs, modelo, t)["porcentaje"]
                    if allpairs is not None else None
                ),
            })

        # Wilcoxon se aplica a las dos líneas base con variación pareada por semilla:
        # voraz frente a aleatoria. AllPairsPy es determinista para una configuración
        # fija, por lo que su tamaño se informa descriptivamente y no se replica como
        # si fueran 30 observaciones independientes.
        p_random = wilcoxon_seguro(tamanos_voraz, tamanos_aleatorios)
        known_min = cfg.get("known_minimum")
        filas_estadistica.append({
            "benchmark": key,
            "repeticiones": 30,
            "media_voraz": sum(tamanos_voraz) / len(tamanos_voraz),
            "desv_std_voraz": pd.Series(tamanos_voraz).std(ddof=1),
            "media_aleatoria": sum(tamanos_aleatorios) / len(tamanos_aleatorios),
            "allpairspy_casos": tamanos_allpairs[0] if tamanos_allpairs else None,
            "p_wilcoxon_voraz_vs_aleatorio": p_random,
            "menor_conocido_colbourn": known_min,
            "ratio_vs_menor_conocido": (
                (sum(tamanos_voraz) / len(tamanos_voraz)) / known_min
                if known_min else None
            ),
            "nota": (
                "AllPairsPy no instalado en esta corrida; mínimo Colbourn no cargado."
                if allpairs is None and not known_min else
                "Mínimo Colbourn no cargado; no se evalúa la hipótesis del 20%."
                if not known_min else
                "AllPairsPy se informa descriptivamente; verificar procedencia del mínimo Colbourn."
            )
        })

        validas = generar_asignaciones_validas(modelo)
        universo = universo_interacciones(validas, modelo.nombres, t)
        cota = cota_inferior_teorica(modelo, t)
        crear_figuras(
            modelo, t, mejor_voraz or [], mejor_aleatorio or [], allpairs,
            universo, cota, cfg["nombre"]
        )

    pd.DataFrame(filas_resultados).to_csv(OUT / "resultados_30_repeticiones.csv", index=False)
    pd.DataFrame(filas_estadistica).to_csv(OUT / "resumen_estadistico_wilcoxon.csv", index=False)
    print("Experimento finalizado.")
    print(f"CSV: {OUT}")
    print(f"Figuras PNG (300 dpi): {FIG}")
    if any(x.get("known_minimum") is None for x in benchmarks.values()):
        print("AVISO: no se cargaron mínimos conocidos de Colbourn; esa hipótesis queda pendiente.")


if __name__ == "__main__":
    main()
