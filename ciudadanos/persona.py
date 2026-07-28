from dataclasses import dataclass
from ciudadanos.exceptions import EdadInvalidaError

@dataclass(frozen=True)
class Persona:
    dni: str
    nombre: str
    apellido: str
    edad: int

    def __post_init__(self):
        if self.edad < 0:
            raise EdadInvalidaError(f"La edad ingresada no puede ser negativa - DNI {self.dni}: {self.edad}")