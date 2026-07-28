from ciudadanos.persona import Persona
from ciudadanos.exceptions import DNIDuplicadoError
from ciudadanos.exceptions import DNINoEncontradoError
from ciudadanos.exceptions import RegistroVacioError


class RegistroPersonas:

    def __init__(self, datos_crudos: list[tuple]):
        self._personas = {}
        for dni, nombre, apellido, edad in datos_crudos:
            if dni not in self._personas:
                self._personas[dni] = Persona(dni, nombre, apellido, edad)
            else:
                raise DNIDuplicadoError(f'El DNI {dni} ya existe')

    def obtener_edad(self, dni:str) -> int:
        if dni in self._personas:
            persona = self._personas[dni]
            return persona.edad
        else:
            raise DNINoEncontradoError(f'El DNI {dni} no existe')

    def formatear_registros(self) -> dict: #cambiamos '11111111': Persona(dni='11111111', nombre='Pedro', apellido='Paez', edad=24) por '11111111': ('Pedro', 'Paez', 24)
        resultado = {}
        for persona in self._personas.values():
            resultado[persona.dni] = (persona.nombre, persona.apellido, persona.edad)
        return resultado

    def persona_mayor_edad(self) -> Persona:
        if self._personas:
            return max(self._personas.values(), key=lambda p: p.edad)
        else:
            raise RegistroVacioError('El registro no puede ser vacio')

    def persona_menor_edad(self) -> Persona:
        if self._personas:
            return min(self._personas.values(), key=lambda p: p.edad)
        else:
            raise RegistroVacioError('El registro no puede ser vacio')

    def segmentar_por_edad(self, umbral: int = 25) -> tuple[list[Persona], list[Persona]]:
        menores = []
        mayores_iguales = []
        for persona in self._personas.values():
            if persona.edad < umbral:
                menores.append(persona)
            else:
                mayores_iguales.append(persona)
        return menores, mayores_iguales

    def promedio_edad(self) -> float:
        if self._personas:
            edades = [persona.edad for persona in self._personas.values()]
            return sum(edades) / len(edades)
        else:
            raise RegistroVacioError('El registro no puede ser vacio')

