"""Paso 1: versión inicial. Menú, registro y consulta básica."""
from estudiantes import registrar_estudiante, mostrar_estudiantes

def main():
    estudiantes = []
    while True:
        print("\nSISTEMA DE GESTIÓN DE ESTUDIANTES")
        print("1. Registrar estudiante\n2. Mostrar estudiantes\n3. Salir")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            registrar_estudiante(estudiantes)
        elif opcion == "2":
            mostrar_estudiantes(estudiantes)
        elif opcion == "3":
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()
