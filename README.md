## Requisitos

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) como gestor de dependencias

## Instalación

Clonar el repositorio y, parado en la raíz del proyecto, instalar las dependencias:

```bash
uv sync
```

Esto crea el entorno virtual (`.venv`) e instala las dependencias declaradas en `pyproject.toml` (incluyendo `pytest` como dependencia de desarrollo).

Activar el entorno virtual:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux / macOS
source .venv/bin/activate
```

## Cómo ejecutar el script

Con el entorno virtual activado, parado en la raíz del proyecto:

```bash
python main.py
```

Esto corre una demostración completa del sistema: carga un lote de datos de ejemplo, muestra el resultado de cada operación disponible (formateo de registros, consulta por DNI, extremos de edad, segmentación por umbral, promedio de edad), y finalmente demuestra el manejo de un caso de error (DNI duplicado).

## Cómo correr las pruebas

Con el entorno virtual activado, parado en la raíz del proyecto:

```bash
pytest -v
```

El flag `-v` muestra el detalle de cada test ejecutado. La suite cubre:

- **`test_persona.py`**: creación válida, validación de edad negativa, inmutabilidad.
- **`test_registro_personas.py`**: construcción con datos válidos y con DNI duplicado, acceso por DNI (existente e inexistente), formateo de registros, extremos de edad (con datos y con registro vacío), segmentación por edad (umbral por defecto y caso límite), promedio de edad (con datos y con registro vacío).

> **Nota técnica**: como `tests/` no tiene `__init__.py` (siguiendo la recomendación de pytest para proyectos simples), el paquete `ciudadanos` se resuelve mediante la configuración `pythonpath = ["."]` en `pyproject.toml`, bajo `[tool.pytest.ini_options]`.

## Decisiones de diseño

- **Inmutabilidad de `Persona`**: implementada con `@dataclass(frozen=True)`. Cualquier intento de reasignar un atributo después de la creación lanza `FrozenInstanceError`.
- **Separación de responsabilidades en la validación**: `Persona` valida únicamente reglas intrínsecas a sí misma (edad no negativa). La unicidad de DNI se valida en `RegistroPersonas`, porque es una regla que depende del conjunto de personas, no de una persona aislada.
- **Excepciones propias con jerarquía común**: todas las excepciones del dominio heredan de `CiudadanosError`, permitiendo capturarlas todas juntas (`except CiudadanosError`) o cada una por separado según la necesidad de quien consuma la librería.
- **Estrategia "fail loud"**: se decidió que tanto `obtener_edad` con un DNI inexistente como las métricas (`persona_mayor_edad`, `persona_menor_edad`, `promedio_edad`) sobre un registro vacío lancen excepciones propias, en vez de devolver valores por defecto (`None`, `0`). Esto evita que errores de uso pasen desapercibidos.
- **Empates en extremos de edad**: `persona_mayor_edad` y `persona_menor_edad` devuelven una única `Persona` (la primera encontrada según el orden de inserción) en caso de empate. Ver "Mejoras futuras" para la alternativa considerada.
- **Criterio de corte en `segmentar_por_edad`**: con el umbral por defecto (25), una persona con edad exactamente igual al umbral cae en el grupo de "mayores o iguales" (`edad < umbral` vs. `edad >= umbral`).
- **Acceso eficiente por DNI**: `RegistroPersonas` usa un diccionario interno indexado por DNI (`dict[str, Persona]`), garantizando acceso en tiempo O(1) en vez de recorrer una lista.

## Mejoras futuras

- **Persistencia**: reemplazar el almacenamiento en memoria por una base de datos (SQLite para un caso simple, PostgreSQL si el volumen escala), para que el registro sobreviva entre ejecuciones.
- **Empates en extremos de edad**: extender `persona_mayor_edad`/`persona_menor_edad` para devolver una lista con todas las personas empatadas en el valor extremo, en vez de solo la primera encontrada.
- **Validación de entrada más robusta**: sumar validación de formato de DNI (longitud, solo dígitos) y de campos no vacíos (nombre, apellido).
- **Desacoplar el formato de entrada**: introducir una capa de "parser/adapter" que traduzca el formato crudo (tuplas) a objetos `Persona`, para que `RegistroPersonas` no dependa de un formato de entrada específico si el sistema legacy cambiara.