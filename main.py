"""Sistema de Gestión de Estudiantes: interfaz de consola (Python 3)."""

from pathlib import Path
from estudiantes import (
    cargar_estudiantes, guardar_estudiantes, registrar_estudiante,
    mostrar_estudiantes, buscar_estudiante, eliminar_estudiante,
    calcular_promedios, modificar_estudiante,
)

ARCHIVO_DATOS = Path(__file__).with_name("estudiantes.json")


def mostrar_menu():
    print("\n" + "=" * 45)
    print("       SISTEMA DE GESTIÓN DE ESTUDIANTES")
    print("=" * 45)
    print("1. Registrar estudiante")
    print("2. Mostrar todos los estudiantes")
    print("3. Buscar por identificación o nombre")
    print("4. Calcular promedios y resultados")
    print("5. Eliminar estudiante")
    print("6. Modificar estudiante")
    print("7. Guardar y salir")
    print("=" * 45)


def leer_opcion():
    # El ciclo se repite hasta recibir una opción válida.
    while True:
        opcion = input("Seleccione una opción (1-7): ").strip()
        if opcion in {"1", "2", "3", "4", "5", "6", "7"}:
            return opcion
        print("Opción no válida. Intente nuevamente.")


def main():
    try:
        estudiantes = cargar_estudiantes(ARCHIVO_DATOS)
    except (OSError, ValueError) as error:
        print(f"No se pueden cargar los datos: {error}. Revise el archivo antes de continuar.")
        return
    print("Bienvenido/a al Sistema de Gestión de Estudiantes.")
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        cambio = False
        # Condicionales: cada opción dirige a la función correspondiente.
        if opcion == "1":
            cambio = registrar_estudiante(estudiantes)
        elif opcion == "2":
            mostrar_estudiantes(estudiantes)
        elif opcion == "3":
            buscar_estudiante(estudiantes)
        elif opcion == "4":
            calcular_promedios(estudiantes)
        elif opcion == "5":
            cambio = eliminar_estudiante(estudiantes)
        elif opcion == "6":
            cambio = modificar_estudiante(estudiantes)
        elif opcion == "7":
            if guardar_estudiantes(estudiantes, ARCHIVO_DATOS):
                print("Datos guardados. ¡Hasta pronto!")
                break
        if cambio:
            guardar_estudiantes(estudiantes, ARCHIVO_DATOS)


if __name__ == "__main__":
    main()
