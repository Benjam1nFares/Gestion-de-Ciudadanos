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
