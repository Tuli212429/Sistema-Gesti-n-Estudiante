"""Lógica de estudiantes y persistencia de datos en JSON."""

import json
import math
from pathlib import Path

NOTA_MINIMA = 0.0
NOTA_MAXIMA = 10.0
NOTA_APROBACION = 7.0


def cargar_estudiantes(nombre_archivo):
    """Carga una lista válida; no sobrescribe un archivo dañado."""
    ruta = Path(nombre_archivo)
    if not ruta.exists():
        return []
    with ruta.open(encoding="utf-8") as archivo:
        datos = json.load(archivo)
    if not isinstance(datos, list):
        raise ValueError("Se esperaba una lista de estudiantes")
    ids = set()
    for e in datos:
        if (not isinstance(e, dict)
            or not isinstance(e.get("identificacion"), str)
            or not e["identificacion"].strip()
            or e["identificacion"].casefold() in ids
            or not isinstance(e.get("nombre"), str)
            or not e["nombre"].strip()
            or not isinstance(e.get("notas"), list)
            or len(e["notas"]) != 3
            or not all(type(n) in (int, float) and math.isfinite(n)
                       and NOTA_MINIMA <= n <= NOTA_MAXIMA for n in e["notas"])):
            raise ValueError("Registro inválido o duplicado")
        ids.add(e["identificacion"].casefold())
    return datos


def guardar_estudiantes(estudiantes, nombre_archivo):
    """Escribe primero un temporal para evitar dañar el original."""
    ruta = Path(nombre_archivo)
    temporal = ruta.with_suffix(".json.tmp")
    try:
        with temporal.open("w", encoding="utf-8") as archivo:
            json.dump(estudiantes, archivo, ensure_ascii=False, indent=4)
        temporal.replace(ruta)
        return True
    except OSError as error:
        print(f"Error al guardar: {error}. Los cambios siguen en memoria.")
        return False


def solicitar_nota(numero):
    """Repite la entrada hasta aceptar un número entre 0 y 10."""
    while True:
        entrada = input(f"Ingrese la calificación {numero} (0 a 10): ").strip()
        try:
            nota = float(entrada.replace(",", "."))
            if math.isfinite(nota) and NOTA_MINIMA <= nota <= NOTA_MAXIMA:
                return nota
            print("La nota debe estar entre 0 y 10.")
        except ValueError:
            print("Entrada incorrecta. Escriba un número, por ejemplo 8.5.")


def encontrar_id(estudiantes, identificacion):
    for estudiante in estudiantes:
        if estudiante["identificacion"].casefold() == identificacion.casefold():
            return estudiante
    return None


def promedio_y_resultado(notas):
    """Calcula la media y aplica el criterio de aprobación."""
    promedio = sum(notas) / len(notas)
    if promedio >= NOTA_APROBACION:
        resultado = "APROBADO"
    else:
        resultado = "REPROBADO"
    return promedio, resultado


def registrar_estudiante(estudiantes):
    print("\n--- REGISTRO DE ESTUDIANTE ---")
    identificacion = input("Identificación del estudiante: ").strip()
    if not identificacion:
        print("La identificación no puede estar vacía.")
        return False
    if encontrar_id(estudiantes, identificacion):
        print("Ya existe un estudiante con esa identificación.")
        return False
    nombre = input("Nombre completo: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return False
    notas = []
    # El ciclo solicita exactamente tres notas válidas.
    for i in range(1, 4):
        notas.append(solicitar_nota(i))
    estudiantes.append({"identificacion": identificacion, "nombre": nombre, "notas": notas})
    print(f"Estudiante {nombre} registrado correctamente.")
    return True


def mostrar_ficha(estudiante):
    notas = ", ".join(f"{n:.2f}" for n in estudiante["notas"])
    promedio, resultado = promedio_y_resultado(estudiante["notas"])
    print(f"ID: {estudiante['identificacion']} | Nombre: {estudiante['nombre']}")
    print(f"Notas: {notas} | Promedio: {promedio:.2f} | {resultado}")


def mostrar_estudiantes(estudiantes):
    print("\n--- LISTA DE ESTUDIANTES ---")
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return
    for estudiante in estudiantes:
        mostrar_ficha(estudiante)


def buscar_estudiante(estudiantes):
    print("\n--- BUSCAR ESTUDIANTE ---")
    consulta = input("Ingrese identificación o nombre: ").strip().casefold()
    if not consulta:
        print("La consulta no puede estar vacía.")
        return
    encontrados = []
    for estudiante in estudiantes:
        if (consulta == estudiante["identificacion"].casefold()
            or consulta in estudiante["nombre"].casefold()):
            encontrados.append(estudiante)
    if encontrados:
        for estudiante in encontrados:
            mostrar_ficha(estudiante)
    else:
        print("No se encontró un estudiante.")


def calcular_promedios(estudiantes):
    print("\n--- PROMEDIOS Y RESULTADOS ---")
    if not estudiantes:
        print("No hay estudiantes para evaluar.")
        return
    for estudiante in estudiantes:
        promedio, resultado = promedio_y_resultado(estudiante["notas"])
        print(f"{estudiante['nombre']}: promedio {promedio:.2f} - {resultado}")


def modificar_estudiante(estudiantes):
    print("\n--- MODIFICAR ESTUDIANTE ---")
    estudiante = encontrar_id(estudiantes, input("Ingrese identificación: ").strip())
    if not estudiante:
        print("No se encontró un estudiante.")
        return False
    nombre = input("Nuevo nombre (Enter para conservar): ").strip()
    notas = []
    for i in range(1, 4):
        notas.append(solicitar_nota(i))
    estudiante["nombre"] = nombre or estudiante["nombre"]
    estudiante["notas"] = notas
    print("Estudiante actualizado correctamente.")
    return True


def eliminar_estudiante(estudiantes):
    print("\n--- ELIMINAR ESTUDIANTE ---")
    estudiante = encontrar_id(estudiantes, input("Identificación del estudiante: ").strip())
    if not estudiante:
        print("No se encontró un estudiante.")
        return False
    confirmacion = input(f"¿Confirma eliminar a {estudiante['nombre']}? (s/n): ").strip().casefold()
    if confirmacion == "s":
        estudiantes.remove(estudiante)
        print("Estudiante eliminado correctamente.")
        return True
    print("Operación cancelada.")
    return False
