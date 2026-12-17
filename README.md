# Sistema de Gestión de Estudiantes — Paso 1

Avance inicial de una aplicación de consola en Python. En esta versión se implementan el menú, el registro de estudiantes con tres notas y la consulta de registros en memoria.

## Entorno

Python 3.9 o superior, Visual Studio Code y Git. No se requieren paquetes externos.

En Mac, dentro de la carpeta del proyecto:

```bash
python3 --version
python3 main.py
```

## Diseño previsto

Los cuatro archivos `flujo_*.md` describen las funcionalidades previstas para el sistema completo, incluidas las que se implementarán en el Paso 2. La identificación es única, las calificaciones se validan entre 0 y 10 y se planifica una aprobación con promedio mínimo de 7/10.

Los datos de este primer avance se pierden al cerrar. En el siguiente paso se añadirá persistencia, búsqueda, actualización, eliminación y cálculo de resultados.
