from __future__ import annotations

import json
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

from nucleo.modelo import (
    Parametro, Restriccion, ModeloCombinatorio,
    generar_suite_voraz, generar_suite_aleatoria,
    generar_asignaciones_validas, contar_interacciones_teoricas,
    cota_inferior_teorica, medir_cobertura, exportar_csv,
    generar_archivo_pytest, universo_interacciones, interacciones_de_fila,
)

ROOT = Path(__file__).parent
st.set_page_config(page_title="COMBI-TEST LAB", page_icon="🧪", layout="wide")

st.title("🧪 COMBI-TEST LAB")
st.caption("Generador de arreglos de cobertura para pruebas combinatorias de software")
st.markdown(
    "Construye suites de pruebas de fuerza **t = 2** o **t = 3**, "
    "aplicando restricciones lógicas y midiendo la cobertura alcanzada."
)

def cargar_benchmarks():
    path = ROOT / "datos" / "benchmarks.json"
    return json.loads(path.read_text(encoding="utf-8"))

benchmarks = cargar_benchmarks()
if "restricciones" not in st.session_state:
    st.session_state.restricciones = []
if "resultado" not in st.session_state:
    st.session_state.resultado = None
if "modelo_actual" not in st.session_state:
    st.session_state.modelo_actual = None

with st.sidebar:
    st.header("Configuración")
    opciones = list(benchmarks.keys())
    elegido = st.selectbox("Cargar ejemplo", opciones, format_func=lambda k: benchmarks[k]["nombre"])
    if st.button("Cargar configuración seleccionada", use_container_width=True):
        cfg = benchmarks[elegido]
        st.session_state.param_df = pd.DataFrame([
            {"Parametro": p["nombre"], "Valores (separados por coma)": ", ".join(p["valores"])}
            for p in cfg["parametros"]
        ])
        st.session_state.restricciones = list(cfg.get("restricciones", []))
        st.session_state.resultado = None
        st.rerun()
    fuerza = st.selectbox("Fuerza de cobertura", [2, 3], index=0)
    semilla = st.number_input("Semilla aleatoria", min_value=0, max_value=2_000_000_000, value=42, step=1)
    st.info("La semilla permite reproducir los desempates del algoritmo voraz.")

if "param_df" not in st.session_state:
    cfg = benchmarks[elegido]
    st.session_state.param_df = pd.DataFrame([
        {"Parametro": p["nombre"], "Valores (separados por coma)": ", ".join(p["valores"])}
        for p in cfg["parametros"]
    ])
    st.session_state.restricciones = list(cfg.get("restricciones", []))

st.subheader("1. Registro de parámetros y dominios")
st.write("Edite la tabla. Escriba los valores de cada parámetro separados por comas.")
df = st.data_editor(
    st.session_state.param_df,
    num_rows="dynamic",
    use_container_width=True,
    key="parametros_editor",
    column_config={
        "Parametro": st.column_config.TextColumn("Parámetro"),
        "Valores (separados por coma)": st.column_config.TextColumn("Valores"),
    },
)
st.session_state.param_df = df

def parse_parametros(frame):
    parametros = []
    for _, row in frame.iterrows():
        nombre = str(row.get("Parametro", "")).strip()
        raw = str(row.get("Valores (separados por coma)", "")).strip()
        if not nombre and not raw:
            continue
        valores = tuple(v.strip() for v in raw.split(",") if v.strip())
        parametros.append(Parametro(nombre, valores))
    return parametros

try:
    parametros = parse_parametros(df)
    mapa_dominios = {p.nombre: p.valores for p in parametros}
    if len(mapa_dominios) != len(parametros):
        raise ValueError("Los nombres de parámetros deben ser únicos.")
except Exception as exc:
    st.error(f"Revise los parámetros: {exc}")
    parametros = []
    mapa_dominios = {}

st.subheader("2. Restricciones lógicas")
with st.expander("Agregar una implicación o exclusión", expanded=True):
    if len(parametros) >= 2:
        with st.form("form_restriccion"):
            c1, c2, c3, c4, c5 = st.columns([1.0, 1.2, 1.2, 1.2, 1.2])
            tipo = c1.selectbox("Tipo", ["implica", "excluye"])
            pa = c2.selectbox("Parámetro A", list(mapa_dominios))
            va = c3.selectbox("Valor A", list(mapa_dominios.get(pa, ())))
            pb_opciones = [n for n in mapa_dominios if n != pa]
            pb = c4.selectbox("Parámetro B", pb_opciones)
            vb = c5.selectbox("Valor B", list(mapa_dominios.get(pb, ())))
            if st.form_submit_button("Agregar restricción"):
                st.session_state.restricciones.append({
                    "tipo": tipo, "parametro_a": pa, "valor_a": va,
                    "parametro_b": pb, "valor_b": vb,
                })
                st.session_state.resultado = None
                st.rerun()
    else:
        st.info("Registre al menos dos parámetros para definir restricciones.")

if st.session_state.restricciones:
    st.dataframe(pd.DataFrame(st.session_state.restricciones), use_container_width=True)
    if st.button("Eliminar todas las restricciones"):
        st.session_state.restricciones = []
        st.session_state.resultado = None
        st.rerun()
else:
    st.caption("No hay restricciones configuradas.")

st.subheader("3. Generación y validación")
c1, c2 = st.columns([1, 3])
generar = c1.button("⚙️ Generar suite de pruebas", type="primary", use_container_width=True)
if generar:
    try:
        modelo = ModeloCombinatorio(parametros, [
            Restriccion(**r) for r in st.session_state.restricciones
        ])
        resultado = generar_suite_voraz(modelo, int(fuerza), int(semilla))
        st.session_state.modelo_actual = modelo
        st.session_state.resultado = {
            "modelo": modelo, "resultado": resultado, "fuerza": int(fuerza),
            "semilla": int(semilla),
        }
    except Exception as exc:
        st.error(f"No se pudo generar la suite: {exc}")

if st.session_state.resultado:
    estado = st.session_state.resultado
    modelo = estado["modelo"]
    resultado = estado["resultado"]
    suite = resultado["suite"]
    cobertura = resultado["cobertura"]
    validas = resultado["asignaciones_validas"]
    teoricas = contar_interacciones_teoricas(modelo, estado["fuerza"])
    cota = cota_inferior_teorica(modelo, estado["fuerza"])
    exhaustivo = modelo.total_exhaustivo

    st.success(f"Suite generada. Cobertura de interacciones válidas: {cobertura['porcentaje']:.2f}%.")
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("Producto exhaustivo", f"{exhaustivo:,}")
    m2.metric("Configuraciones válidas", f"{validas:,}")
    m3.metric("Interacciones teóricas", f"{teoricas:,}")
    m4.metric("Interacciones válidas", f"{cobertura['requeridas']:,}")
    m5.metric("Casos generados", len(suite))
    st.caption(
        f"Cota de referencia solicitada: {cota} casos. Es una referencia teórica no restringida; "
        "no necesariamente constituye una cota estricta cuando existen restricciones."
    )

    st.markdown("#### Suite final")
    st.dataframe(pd.DataFrame(suite), use_container_width=True, hide_index=True)

    st.markdown("#### Cobertura acumulada")
    hist = pd.DataFrame(resultado["historial"])
    fig = px.line(hist, x="casos", y="porcentaje", markers=True,
                  labels={"casos": "Número de casos", "porcentaje": "Cobertura (%)"},
                  title="Cobertura acumulada del algoritmo voraz")
    fig.update_yaxes(range=[0, 105])
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Mapa de calor de interacciones")
    universo = sorted(resultado["universo"], key=str)
    snapshots = [1, 3, 6, len(suite)]
    matriz = []
    etiquetas = []
    for n in snapshots:
        prefijo = suite[:n]
        cubiertas = set()
        for fila in prefijo:
            cubiertas.update(interacciones_de_fila(fila, modelo.nombres, estado["fuerza"]))
        matriz.append([1 if x in cubiertas else 0 for x in universo])
        etiquetas.append(f"Primeros {min(n, len(suite))} casos")
    heat = pd.DataFrame(matriz, index=etiquetas,
                        columns=[f"I{i+1}" for i in range(len(universo))])
    fig_h = px.imshow(heat, aspect="auto", color_continuous_scale="Blues",
                      labels={"x": "Interacciones", "y": "Avance", "color": "Cubierta"},
                      title="Interacciones cubiertas por prefijo de la suite")
    st.plotly_chart(fig_h, use_container_width=True)

    st.markdown("#### Coordenadas paralelas de la suite final")
    codificado = pd.DataFrame()
    for p in modelo.parametros:
        codificado[p.nombre] = [p.valores.index(f[p.nombre]) for f in suite]
    if len(codificado.columns) >= 2:
        fig_p = px.parallel_coordinates(
            codificado, color=codificado.columns[0],
            labels={c: c for c in codificado.columns},
            title="Coordenadas paralelas de las configuraciones generadas"
        )
        st.plotly_chart(fig_p, use_container_width=True)

    st.markdown("#### Exportación")
    csv_texto = exportar_csv(suite, modelo.nombres)
    pytest_texto = generar_archivo_pytest(modelo, suite)
    e1, e2 = st.columns(2)
    e1.download_button("⬇️ Descargar suite CSV", csv_texto,
                       file_name="suite_combinatoria.csv", mime="text/csv",
                       use_container_width=True)
    e2.download_button("⬇️ Descargar pruebas pytest", pytest_texto,
                       file_name="test_suite_generada.py", mime="text/x-python",
                       use_container_width=True)
else:
    st.info("Configure los parámetros y las restricciones; luego genere la suite para ver los resultados.")

st.divider()
st.caption("COMBI-TEST LAB · Proyecto académico de combinatoria aplicada a pruebas de software.")
