# Pipeline de Orquestación de Tareas

Este proyecto implementa un motor de orquestación de tareas ligero en Python, capaz de coordinar tareas dependientes utilizando un Grafo Acíclico Dirigido (DAG).

## Características

- **Ejecución en Paralelo**: Las tareas sin dependencias mutuas se ejecutan simultáneamente utilizando un pool de hilos.
- **Gestión de Dependencias**: El orquestador asegura que una tarea solo comience cuando todas sus dependencias hayan sido completadas con éxito.
- **Extensible**: Se incluyen tipos de tareas para extracción de datos, ejecución de código Python, consultas SQL y notificaciones.

## Estructura del Proyecto

- `task.py`: Clase base `Task` y gestión de estados.
- `orchestrator.py`: Motor de ejecución y resolución de dependencias.
- `tasks_impl.py`: Implementaciones específicas de tareas.
- `main.py`: Definición y ejecución del pipeline de ejemplo.

## Cómo Ejecutar

1. Asegúrate de tener Python instalado.
2. Ejecuta el script principal:
   ```bash
   python main.py
   ```

## Ejemplo de Pipeline

```mermaid
graph TD
    A[Extract_Data_A] --> C[Transform_Data]
    B[Extract_Data_B] --> C[Transform_Data]
    C --> D[Update_Database]
    D --> E[Send_Final_Notification]
```
