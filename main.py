from ciudadanos.registro_personas import RegistroPersonas
from ciudadanos.exceptions import DNIDuplicadoError

def main():
    datos = [
        ('11111111', 'Julian', 'Casablancas', 52),
        ('22222222', 'Maria', 'Paz', 23),
        ('33333333', 'Santiago', 'Chad', 32),
        ('44444444', 'Matt', 'Damon', 15),
        ('55555555', 'Enzo', 'Fernandez', 25)
    ]

    registro = RegistroPersonas(datos)

    print('=== Registros formateados ===')
    print(registro.formatear_registros())

    print('=== Edad de Julian (DNI 11111111) ===')
    print(registro.obtener_edad('11111111'))

    print('=== Persona de mayor edad ===')
    print(registro.persona_mayor_edad())

    print('=== Persona de menor edad ===')
    print(registro.persona_menor_edad())

    print('=== Segmentación por edad (umbral 25)  ===')
    menores, mayores_iguales = registro.segmentar_por_edad()
    print('Menores a 25')
    print(menores)
    print('Mayores o igual a 25')
    print(mayores_iguales)

    print('=== Promedio de edad ===')
    print(registro.promedio_edad())

    print("\n=== Probando manejo de DNI duplicado ===")

    datos_duplicados = [
        ("11111111", "Julian", "Casablancas", 52),
        ("22222222", "Maria", "Paz", 23),
        ("11111111", "Jule", "Whitehouse", 19)
    ]

    try:
        RegistroPersonas(datos_duplicados)
    except DNIDuplicadoError as e:
        print(f"Excepción capturada con éxito: {e}")

if __name__ == "__main__":
    main()