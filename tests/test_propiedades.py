from hypothesis import given, strategies as st
from nucleo.modelo import (
    Parametro, ModeloCombinatorio, contar_interacciones_teoricas,
    combinaciones_indices, generar_suite_voraz,
)

@given(st.lists(st.lists(st.integers(min_value=0, max_value=20),
                         min_size=1, max_size=4, unique=True),
                min_size=1, max_size=5))
def test_producto_exhaustivo_coincide_con_producto_de_dominios(dominios):
    parametros = [
        Parametro(f"P{i}", tuple(str(x) for x in dominio))
        for i, dominio in enumerate(dominios)
    ]
    modelo = ModeloCombinatorio(parametros, [])
    esperado = 1
    for dominio in dominios:
        esperado *= len(dominio)
    assert modelo.total_exhaustivo == esperado

@given(st.integers(min_value=1, max_value=9),
       st.integers(min_value=0, max_value=9))
def test_numero_de_combinaciones_indices(n, k):
    resultado = combinaciones_indices(n, k)
    if k > n:
        assert resultado == []
    else:
        assert len(resultado) >= 1

@given(st.integers(min_value=2, max_value=4))
def test_suite_voraz_cubre_pares_en_modelo_binario(n):
    parametros = [Parametro(f"P{i}", ("0", "1")) for i in range(n)]
    modelo = ModeloCombinatorio(parametros, [])
    resultado = generar_suite_voraz(modelo, 2, semilla=123)
    assert resultado["cobertura"]["completo"]
