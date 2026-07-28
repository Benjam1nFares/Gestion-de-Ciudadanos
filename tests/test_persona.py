import pytest
from ciudadanos.persona import Persona
from ciudadanos.exceptions import EdadInvalidaError
from dataclasses import FrozenInstanceError

def test_crear_persona_valida():
    persona = Persona('22222222', 'Maria', 'Paz', 23)
    assert persona.dni == '22222222'
    assert persona.nombre == 'Maria'
    assert persona.apellido == 'Paz'
    assert persona.edad == 23

def test_edad_negativa_excepcion():
    with pytest.raises(EdadInvalidaError):
        Persona('22222222', 'Maria', 'Paz', -23)

def test_persona_inmutable():
    persona = Persona('22222222', 'Maria', 'Paz', 23)
    with pytest.raises(FrozenInstanceError):
        persona.edad = 80
