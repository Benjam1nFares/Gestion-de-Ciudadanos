import pytest
from ciudadanos.registro_personas import RegistroPersonas
from ciudadanos.exceptions import DNINoEncontradoError, DNIDuplicadoError, RegistroVacioError
from ciudadanos.persona import Persona


@pytest.fixture
def registro_ejemplo():
    datos = [
        ('11111111', 'Pedro', 'Pascal', 24),
        ('22222222', 'Chandler', 'Bing', 30),
        ('33333333', 'Travis', 'Barker', 18)
    ]
    return RegistroPersonas(datos)

def test_obtener_edad_dni_existente(registro_ejemplo):
    assert registro_ejemplo.obtener_edad('11111111') == 24

def test_obtener_edad_dni_inexistente(registro_ejemplo):
    with pytest.raises(DNINoEncontradoError):
        registro_ejemplo.obtener_edad('99999999')

def test_construccion_dni_duplicado():
    datos_duplicados = [
        ("11111111", "Julian", "Casablancas", 52),
        ("22222222", "Maria", "Paz", 23),
        ("11111111", "Jule", "Whitehouse", 19)
    ]
    with pytest.raises(DNIDuplicadoError):
        RegistroPersonas(datos_duplicados)

def test_formatear_registros(registro_ejemplo):
    resultado = registro_ejemplo.formatear_registros()
    assert resultado == {
            '11111111': ('Pedro', 'Pascal', 24),
            '22222222': ('Chandler', 'Bing', 30),
            '33333333': ('Travis', 'Barker', 18)
    }

def test_persona_mayor_edad(registro_ejemplo):
    resultado = registro_ejemplo.persona_mayor_edad()
    assert resultado == Persona('22222222', 'Chandler', 'Bing', 30)

def test_persona_menor_edad(registro_ejemplo):
    resultado = registro_ejemplo.persona_menor_edad()
    assert resultado == Persona('33333333', 'Travis', 'Barker', 18)

def test_persona_mayor_edad_registro_vacio():
    registro_vacio = RegistroPersonas([])
    with pytest.raises(RegistroVacioError):
        registro_vacio.persona_mayor_edad()

def test_persona_menor_edad_registro_vacio():
    registro_vacio = RegistroPersonas([])
    with pytest.raises(RegistroVacioError):
        registro_vacio.persona_menor_edad()

def test_segmentar_por_edad_default(registro_ejemplo):
    menores, mayores_iguales = registro_ejemplo.segmentar_por_edad()
    assert menores == [Persona('11111111', 'Pedro', 'Pascal', 24), Persona('33333333', 'Travis', 'Barker', 18)]
    assert mayores_iguales == [Persona('22222222', 'Chandler', 'Bing', 30)]

def test_segmentar_por_edad_caso_limite():
    datos = [('44444444', 'Enzo', 'Fernandez', 25)]
    registro = RegistroPersonas(datos)
    menores, mayores_iguales = registro.segmentar_por_edad()
    assert menores == []
    assert mayores_iguales == [Persona('44444444', 'Enzo', 'Fernandez', 25)]

def test_promedio_edad(registro_ejemplo):
    assert registro_ejemplo.promedio_edad() == 24.0

def test_promedio_edad_registro_vacio():
    registro_vacio = RegistroPersonas([])
    with pytest.raises(RegistroVacioError):
        registro_vacio.promedio_edad()


