"""Paso 1: registro y consulta básica en memoria."""

NOTA_MINIMA = 0.0
NOTA_MAXIMA = 10.0

def solicitar_nota(numero):
    """Solicita una nota entre 0 y 10 y valida la entrada."""
    while True:
        entrada = input(f"Ingrese la calificación {numero} (0 a 10): ").strip()
        try:
            nota = float(entrada.replace(",", "."))
            if NOTA_MINIMA <= nota <= NOTA_MAXIMA:
                return nota
            print("La nota debe estar entre 0 y 10.")
        except ValueError:
            print("Entrada incorrecta. Escriba un número, por ejemplo 8.5.")


def registrar_estudiante(estudiantes):
    """Registra un estudiante si su identificador no está repetido."""
    print("\n--- REGISTRO DE ESTUDIANTE ---")
    identificacion = input("Identificación del estudiante: ").strip()

    if not identificacion:
        print("La identificación no puede estar vacía.")
        return

    # Condicional: evita registrar dos veces el mismo identificador.
    if any(e["identificacion"].lower() == identificacion.lower() for e in estudiantes):
        print("Ya existe un estudiante con esa identificación.")
        return

    nombre = input("Nombre completo: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    notas = [solicitar_nota(i) for i in range(1, 4)]
    estudiante = {
        "identificacion": identificacion,
        "nombre": nombre,
        "notas": notas
    }
    estudiantes.append(estudiante)
    print(f"Estudiante {nombre} registrado correctamente.")


def mostrar_estudiantes(estudiantes):
    """Muestra todos los estudiantes registrados."""
    print("\n--- LISTA DE ESTUDIANTES ---")
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return

    # Bucle for: recorre y presenta cada registro.
    for estudiante in estudiantes:
        print(
            f"ID: {estudiante['identificacion']} | "
            f"Nombre: {estudiante['nombre']} | "
            f"Notas: {', '.join(f'{n:.2f}' for n in estudiante['notas'])}"
        )


