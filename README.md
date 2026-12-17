# Sistema de Gestión de Estudiantes

Proyecto académico de desarrollo de software en Python 3. Aplicación de consola para registrar, consultar y gestionar los resultados académicos de estudiantes.

## Paso 1: configuración y avance inicial

- Entorno: Python 3.9 o superior, Visual Studio Code y Git/GitHub.
- Se creó el repositorio y se implementaron el menú, el registro de estudiantes y el listado en memoria.
- [Versión inicial con sus diagramas](https://github.com/Tuli212429/Sistema-Gesti-n-Estudiante/tree/085c04578b89886192a66d4d8b04c985d84c6f6f).
- [Diagramas de flujo (cuatro diagramas Mermaid)](DIAGRAMAS.md): menú, registro, consulta y promedio, modificación y eliminación.

## Paso 2: desarrollo completo

1. Registrar estudiante con identificación única, nombre y tres calificaciones.
2. Mostrar estudiantes registrados.
3. Buscar por identificación o nombre.
4. Calcular el promedio y determinar aprobado o reprobado.
5. Eliminar un estudiante con confirmación.
6. Modificar nombre y calificaciones.
7. Guardar y salir.

Las notas se validan de 0 a 10; el promedio mínimo para aprobar es 7/10. Se utilizan condicionales, bucles while y for, funciones y comentarios. Los datos se guardan en JSON en el equipo local; no se deben publicar datos personales.

## Arquitectura

- `main.py`: menú, validación de opciones y coordinación del programa.
- `estudiantes.py`: reglas de negocio, CRUD, promedios, validación y persistencia.
- `DIAGRAMAS.md`: cuatro diagramas de flujo del diseño.
- `.gitignore`: excluye datos locales, caché y archivos temporales.

## Ejecución en macOS

Descargar el proyecto con Code > Download ZIP. Descomprimir, abrir la carpeta en Visual Studio Code y ejecutar en Terminal > New Terminal:

```bash
python3 --version
python3 main.py
```

No se requieren paquetes externos. El archivo `estudiantes.json` se genera localmente. Para Windows se puede usar `python main.py`.

## Verificación

La versión completa se verificó localmente mediante diez pruebas automatizadas y una ejecución de consola con datos ficticios. Caso: Ana, notas 8, 9 y 7, promedio 8 (APROBADO). El sistema permite corregir y eliminar registros y conserva los datos al reiniciar.
