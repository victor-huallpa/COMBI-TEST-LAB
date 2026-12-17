from nucleo.modelo import (
    construir_modelo, generar_suite_voraz, generar_asignaciones_validas,
    cota_inferior_teorica, medir_cobertura, generar_archivo_pytest,
)

def modelo_4x3():
    return construir_modelo({
        "parametros": [
            {"nombre": f"P{i}", "valores": ["A", "B", "C"]}
            for i in range(1, 5)
        ],
        "restricciones": [],
    })

def test_validacion_minima_81_y_cota_9():
    modelo = modelo_4x3()
    assert modelo.total_exhaustivo == 81
    assert cota_inferior_teorica(modelo, 2) == 9

def test_voraz_cubre_100_por_ciento_fuerza_2():
    modelo = modelo_4x3()
    resultado = generar_suite_voraz(modelo, 2, semilla=17)
    assert resultado["cobertura"]["porcentaje"] == 100.0
    assert resultado["cobertura"]["completo"]

def test_voraz_cubre_100_por_ciento_fuerza_3():
    modelo = modelo_4x3()
    resultado = generar_suite_voraz(modelo, 3, semilla=17)
    assert resultado["cobertura"]["porcentaje"] == 100.0

def test_restricciones_logicas():
    modelo = construir_modelo({
        "parametros": [
            {"nombre": "Auth", "valores": ["Local", "SSO"]},
            {"nombre": "IdP", "valores": ["Ninguno", "Azure"]},
        ],
        "restricciones": [
            {"tipo": "excluye", "parametro_a": "Auth", "valor_a": "Local",
             "parametro_b": "IdP", "valor_b": "Azure"},
            {"tipo": "excluye", "parametro_a": "Auth", "valor_a": "SSO",
             "parametro_b": "IdP", "valor_b": "Ninguno"},
        ],
    })
    validas = generar_asignaciones_validas(modelo)
    assert len(validas) == 2
    assert all(not (r["Auth"] == "Local" and r["IdP"] == "Azure") for r in validas)

def test_exportacion_pytest_contiene_parametrizacion():
    modelo = modelo_4x3()
    suite = generar_suite_voraz(modelo, 2, 1)["suite"]
    contenido = generar_archivo_pytest(modelo, suite)
    compile(contenido, "test_suite_generada.py", "exec")
    assert "@pytest.mark.parametrize" in contenido
