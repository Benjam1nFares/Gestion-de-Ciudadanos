class CiudadanosError(Exception):
    "Excepción base de la que heredan todos los errores del dominio de gestión de ciudadanos"

class EdadInvalidaError(CiudadanosError):
    "Crear una Persona con edad negativa"

class DNIDuplicadoError(CiudadanosError):
    "Construir un RegistroPersonas con dos registros de igual DNI"

class DNINoEncontradoError(CiudadanosError):
    "Consultar por un DNI que no existe"

class RegistroVacioError(CiudadanosError):
    "Pedir métricas sin datos registrados"