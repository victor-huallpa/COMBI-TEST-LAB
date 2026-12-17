"""Implementación propia de generación de arreglos de cobertura.

El núcleo no utiliza itertools ni librerías de generación combinatoria.
Las restricciones admitidas son implicaciones y exclusiones entre pares
(parámetro, valor), evaluadas mediante lógica proposicional.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, Iterable, Iterator, List, Sequence, Tuple
import csv
import io
import random


@dataclass(frozen=True)
class Parametro:
    nombre: str
    valores: Tuple[str, ...]

    def __post_init__(self):
        if not self.nombre.strip():
            raise ValueError("El nombre del parámetro no puede estar vacío.")
        if not self.valores:
            raise ValueError(f"El parámetro '{self.nombre}' debe tener al menos un valor.")
        if len(set(self.valores)) != len(self.valores):
            raise ValueError(f"El parámetro '{self.nombre}' contiene valores duplicados.")


@dataclass(frozen=True)
class Restriccion:
    tipo: str
    parametro_a: str
    valor_a: str
    parametro_b: str
    valor_b: str

    def __post_init__(self):
        if self.tipo not in ("implica", "excluye"):
            raise ValueError("El tipo de restricción debe ser 'implica' o 'excluye'.")
        if self.parametro_a == self.parametro_b:
            raise ValueError("Una restricción debe relacionar dos parámetros distintos.")


@dataclass
class ModeloCombinatorio:
    parametros: List[Parametro]
    restricciones: List[Restriccion]

    def __post_init__(self):
        if not self.parametros:
            raise ValueError("Registre al menos un parámetro.")
        nombres = [p.nombre for p in self.parametros]
        if len(nombres) != len(set(nombres)):
            raise ValueError("Los nombres de los parámetros deben ser únicos.")
        mapa = {p.nombre: set(p.valores) for p in self.parametros}
        for r in self.restricciones:
            if r.parametro_a not in mapa or r.parametro_b not in mapa:
                raise ValueError("Una restricción referencia un parámetro inexistente.")
            if r.valor_a not in mapa[r.parametro_a] or r.valor_b not in mapa[r.parametro_b]:
                raise ValueError("Una restricción referencia un valor inexistente.")

    @property
    def nombres(self) -> List[str]:
        return [p.nombre for p in self.parametros]

    @property
    def dominios(self) -> List[Tuple[str, ...]]:
        return [p.valores for p in self.parametros]

    @property
    def total_exhaustivo(self) -> int:
        total = 1
        for p in self.parametros:
            total *= len(p.valores)
        return total

    def como_dict(self) -> dict:
        return {
            "parametros": [{"nombre": p.nombre, "valores": list(p.valores)} for p in self.parametros],
            "restricciones": [
                {
                    "tipo": r.tipo,
                    "parametro_a": r.parametro_a,
                    "valor_a": r.valor_a,
                    "parametro_b": r.parametro_b,
                    "valor_b": r.valor_b,
                } for r in self.restricciones
            ],
        }


def construir_modelo(datos: dict) -> ModeloCombinatorio:
    parametros = [
        Parametro(str(p["nombre"]), tuple(str(v) for v in p["valores"]))
        for p in datos.get("parametros", [])
    ]
    restricciones = [
        Restriccion(
            str(r["tipo"]), str(r["parametro_a"]), str(r["valor_a"]),
            str(r["parametro_b"]), str(r["valor_b"])
        )
        for r in datos.get("restricciones", [])
    ]
    return ModeloCombinatorio(parametros, restricciones)


def combinaciones_indices(n: int, k: int) -> List[Tuple[int, ...]]:
    """Genera combinaciones de índices sin repetición, mediante recursión propia."""
    if k < 0 or k > n:
        return []
    resultado: List[Tuple[int, ...]] = []

    def backtrack(inicio: int, actual: List[int]):
        if len(actual) == k:
            resultado.append(tuple(actual))
            return
        faltan = k - len(actual)
        ultimo = n - faltan
        for i in range(inicio, ultimo + 1):
            actual.append(i)
            backtrack(i + 1, actual)
            actual.pop()

    backtrack(0, [])
    return resultado


def producto_cartesiano(dominios: Sequence[Sequence[str]]) -> Iterator[Tuple[str, ...]]:
    """Producto cartesiano implementado recursivamente, sin itertools.product."""
    if not dominios:
        yield tuple()
        return

    def backtrack(posicion: int, parcial: List[str]):
        if posicion == len(dominios):
            yield tuple(parcial)
            return
        for valor in dominios[posicion]:
            parcial.append(valor)
            yield from backtrack(posicion + 1, parcial)
            parcial.pop()

    yield from backtrack(0, [])


def restriccion_parcial_valida(asignacion: Dict[str, str], r: Restriccion) -> bool:
    """Evalúa una restricción cuando los dos parámetros ya están asignados."""
    if r.parametro_a not in asignacion or r.parametro_b not in asignacion:
        return True
    a = asignacion[r.parametro_a] == r.valor_a
    b = asignacion[r.parametro_b] == r.valor_b
    if r.tipo == "implica":
        # A -> B equivale a ¬A ∨ B.
        return not a or b
    # Exclusión: no pueden cumplirse simultáneamente A y B.
    return not (a and b)


def asignacion_valida(asignacion: Dict[str, str], restricciones: Sequence[Restriccion]) -> bool:
    return all(restriccion_parcial_valida(asignacion, r) for r in restricciones)


def generar_asignaciones_validas(modelo: ModeloCombinatorio) -> List[Dict[str, str]]:
    """Enumera asignaciones válidas con poda temprana de restricciones."""
    resultado: List[Dict[str, str]] = []
    parcial: Dict[str, str] = {}

    def backtrack(posicion: int):
        if posicion == len(modelo.parametros):
            resultado.append(dict(parcial))
            return
        parametro = modelo.parametros[posicion]
        for valor in parametro.valores:
            parcial[parametro.nombre] = valor
            if all(restriccion_parcial_valida(parcial, r) for r in modelo.restricciones):
                backtrack(posicion + 1)
            del parcial[parametro.nombre]

    backtrack(0)
    return resultado


def contar_interacciones_teoricas(modelo: ModeloCombinatorio, t: int) -> int:
    """Cuenta interacciones no restringidas: suma de productos de dominios por cada t-subconjunto."""
    if t < 1 or t > len(modelo.parametros):
        raise ValueError("La fuerza t debe estar entre 1 y el número de parámetros.")
    total = 0
    for indices in combinaciones_indices(len(modelo.parametros), t):
        subtotal = 1
        for i in indices:
            subtotal *= len(modelo.parametros[i].valores)
        total += subtotal
    return total


def universo_interacciones(
    asignaciones_validas: Sequence[Dict[str, str]],
    nombres: Sequence[str],
    t: int
) -> set:
    """Construye el universo de interacciones válidas y extendibles."""
    if t < 1 or t > len(nombres):
        raise ValueError("La fuerza t debe estar entre 1 y el número de parámetros.")
    subconjuntos = combinaciones_indices(len(nombres), t)
    universo = set()
    for fila in asignaciones_validas:
        for indices in subconjuntos:
            universo.add(tuple((nombres[i], fila[nombres[i]]) for i in indices))
    return universo


def interacciones_de_fila(fila: Dict[str, str], nombres: Sequence[str], t: int) -> set:
    resultado = set()
    for indices in combinaciones_indices(len(nombres), t):
        resultado.add(tuple((nombres[i], fila[nombres[i]]) for i in indices))
    return resultado


def cota_inferior_teorica(modelo: ModeloCombinatorio, t: int) -> int:
    """Cota de referencia solicitada: producto de los t dominios más grandes.

    Es una referencia teórica para el caso no restringido; con restricciones
    puede dejar de ser una cota estricta del problema restringido.
    """
    if t < 1 or t > len(modelo.parametros):
        raise ValueError("La fuerza t debe estar entre 1 y el número de parámetros.")
    tamanos = sorted((len(p.valores) for p in modelo.parametros), reverse=True)
    resultado = 1
    for n in tamanos[:t]:
        resultado *= n
    return resultado


def medir_cobertura(suite: Sequence[Dict[str, str]], modelo: ModeloCombinatorio, t: int) -> dict:
    validas = generar_asignaciones_validas(modelo)
    universo = universo_interacciones(validas, modelo.nombres, t)
    cubiertas = set()
    for fila in suite:
        cubiertas.update(interacciones_de_fila(fila, modelo.nombres, t))
    cubiertas &= universo
    total = len(universo)
    porcentaje = (100.0 * len(cubiertas) / total) if total else 100.0
    return {
        "cubiertas": len(cubiertas),
        "requeridas": total,
        "porcentaje": porcentaje,
        "completo": len(cubiertas) == total,
    }


def generar_suite_voraz(modelo: ModeloCombinatorio, t: int, semilla: int = 42) -> dict:
    """Set-cover voraz con desempate aleatorio reproducible."""
    validas = generar_asignaciones_validas(modelo)
    if not validas:
        raise ValueError("Las restricciones hacen que no exista ninguna configuración válida.")
    universo = universo_interacciones(validas, modelo.nombres, t)
    if not universo:
        raise ValueError("No existen interacciones que cubrir para la fuerza indicada.")

    cubiertas_por_fila = [
        interacciones_de_fila(fila, modelo.nombres, t) & universo for fila in validas
    ]
    pendientes = set(universo)
    seleccionadas: List[Dict[str, str]] = []
    indices_disponibles = set(range(len(validas)))
    rng = random.Random(semilla)
    historial = []
    evaluaciones_ganancia = 0
    interacciones_examinadas = 0

    while pendientes:
        ganancias = []
        mejor = -1
        for idx in indices_disponibles:
            evaluaciones_ganancia += 1
            interacciones_examinadas += len(cubiertas_por_fila[idx])
            ganancia = len(cubiertas_por_fila[idx] & pendientes)
            if ganancia > mejor:
                mejor = ganancia
                ganancias = [idx]
            elif ganancia == mejor:
                ganancias.append(idx)
        if mejor <= 0:
            raise RuntimeError("El algoritmo no pudo cubrir todas las interacciones válidas.")
        elegido = rng.choice(ganancias)
        fila = validas[elegido]
        seleccionadas.append(dict(fila))
        pendientes.difference_update(cubiertas_por_fila[elegido])
        indices_disponibles.remove(elegido)
        historial.append({
            "casos": len(seleccionadas),
            "cubiertas": len(universo) - len(pendientes),
            "requeridas": len(universo),
            "porcentaje": 100.0 * (len(universo) - len(pendientes)) / len(universo),
        })

    return {
        "suite": seleccionadas,
        "historial": historial,
        "cobertura": medir_cobertura(seleccionadas, modelo, t),
        "universo": universo,
        "asignaciones_validas": len(validas),
        "conteo_operaciones": {
            "evaluaciones_ganancia": evaluaciones_ganancia,
            "interacciones_examinadas": interacciones_examinadas,
            "interpretacion": "Contadores de trabajo del algoritmo; no equivalen a instrucciones de CPU."
        },
    }


def generar_suite_aleatoria(modelo: ModeloCombinatorio, t: int, semilla: int = 42) -> dict:
    """Línea base aleatoria: ordena al azar las configuraciones válidas y toma las útiles."""
    validas = generar_asignaciones_validas(modelo)
    if not validas:
        raise ValueError("Las restricciones hacen que no exista ninguna configuración válida.")
    universo = universo_interacciones(validas, modelo.nombres, t)
    rng = random.Random(semilla)
    indices = list(range(len(validas)))
    rng.shuffle(indices)
    pendientes = set(universo)
    suite = []
    historial = []
    for idx in indices:
        ganancia = interacciones_de_fila(validas[idx], modelo.nombres, t) & pendientes
        if ganancia:
            suite.append(dict(validas[idx]))
            pendientes.difference_update(ganancia)
            historial.append({
                "casos": len(suite),
                "cubiertas": len(universo) - len(pendientes),
                "requeridas": len(universo),
                "porcentaje": 100.0 * (len(universo) - len(pendientes)) / len(universo),
            })
        if not pendientes:
            break
    return {
        "suite": suite,
        "historial": historial,
        "cobertura": medir_cobertura(suite, modelo, t),
    }


def exportar_csv(suite: Sequence[Dict[str, str]], nombres: Sequence[str]) -> str:
    salida = io.StringIO()
    escritor = csv.DictWriter(salida, fieldnames=list(nombres))
    escritor.writeheader()
    escritor.writerows(suite)
    return salida.getvalue()


def generar_archivo_pytest(modelo: ModeloCombinatorio, suite: Sequence[Dict[str, str]]) -> str:
    """Genera un módulo pytest parametrizado que valida dominios y restricciones."""
    nombres = modelo.nombres
    nombre_seguro = []
    for n in nombres:
        limpio = "".join(c if c.isalnum() else "_" for c in n)
        if not limpio or limpio[0].isdigit():
            limpio = "p_" + limpio
        nombre_seguro.append(limpio)

    valores = {p.nombre: list(p.valores) for p in modelo.parametros}
    filas = [dict(f) for f in suite]
    lineas = [
        '"""Pruebas parametrizadas exportadas desde COMBI-TEST LAB."""',
        "import pytest",
        "",
        f"CASES = {filas!r}",
        f"DOMAINS = {valores!r}",
        f"RESTRICTIONS = {[r.__dict__ for r in modelo.restricciones]!r}",
        "",
        '@pytest.mark.parametrize("case", CASES)',
        "def test_configuracion_generada_es_valida(case):",
        "    for parameter, domain in DOMAINS.items():",
        "        assert case[parameter] in domain",
        "    for rule in RESTRICTIONS:",
        '        a = case[rule["parametro_a"]] == rule["valor_a"]',
        '        b = case[rule["parametro_b"]] == rule["valor_b"]',
        '        if rule["tipo"] == "implica":',
        "            assert (not a) or b",
        "        else:",
        "            assert not (a and b)",
        "",
    ]
    return "\n".join(lineas)
