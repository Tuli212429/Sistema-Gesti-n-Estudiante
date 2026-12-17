# Diagramas de flujo del sistema

## Flujo general del sistema (diseño previsto)
```mermaid
flowchart TD
    A([Inicio]) --> B[Cargar estudiantes]
    B --> C[Mostrar menú y solicitar opción]
    C --> D{Opción válida}
    D -->|No| E[Mostrar error] --> C
    D -->|Sí| F{Opción elegida}
    F -->|1| G[Registrar]
    F -->|2| H[Listar]
    F -->|3| I[Buscar por ID o nombre]
    F -->|4| J[Calcular promedios]
    F -->|5| K[Eliminar con confirmación]
    F -->|6| L[Modificar]
    F -->|7| M[Guardar y salir] --> N([Fin])
    G --> O[Guardar cambios]
    K --> O
    L --> O
    O --> C
    H --> C
    I --> C
    J --> C
```


## Registro de estudiantes
```mermaid
flowchart TD
    A([Inicio]) --> B[/Solicitar ID/]
    B --> C{ID vacío o repetido}
    C -->|Sí| D[Informar error] --> Z([Fin])
    C -->|No| E[/Solicitar nombre/]
    E --> F{Nombre vacío}
    F -->|Sí| D
    F -->|No| G[Iniciar contador de notas]
    G --> H[/Solicitar nota/]
    H --> I{Número entre 0 y 10}
    I -->|No| H
    I -->|Sí| J[Almacenar nota]
    J --> K{Tres notas completadas}
    K -->|No| H
    K -->|Sí| L[Agregar estudiante]
    L --> M[Confirmar registro] --> Z
```


## Consulta por ID o nombre y promedio
```mermaid
flowchart TD
    A([Inicio]) --> B[/Ingresar ID o nombre/]
    B --> C{Consulta vacía}
    C -->|Sí| D[Mostrar error] --> Z([Fin])
    C -->|No| E[Buscar coincidencias]
    E --> F{Hay coincidencias}
    F -->|No| G[Informar no encontrado] --> Z
    F -->|Sí| H[Recorrer coincidencias]
    H --> I[Sumar notas y dividir entre 3]
    I --> J{Promedio >= 7}
    J -->|Sí| K[Mostrar APROBADO]
    J -->|No| L[Mostrar REPROBADO]
    K --> M{Quedan coincidencias}
    L --> M
    M -->|Sí| H
    M -->|No| Z
```


## Modificación y eliminación
```mermaid
flowchart TD
    A([Inicio]) --> B[/Solicitar ID/]
    B --> C{Existe estudiante}
    C -->|No| D[Informar no encontrado] --> Z([Fin])
    C -->|Sí| E{Operación}
    E -->|Modificar| F[/Ingresar nombre y tres notas válidas/]
    F --> G[Actualizar registro]
    E -->|Eliminar| H{Confirma eliminación}
    H -->|No| Z
    H -->|Sí| I[Eliminar registro]
    G --> J[Confirmar cambio] --> Z
    I --> J
```
