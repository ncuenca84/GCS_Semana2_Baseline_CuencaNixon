# SDD v1 — Documento de Diseño de Software

**Proyecto:** Sistema de Turnos
**Versión:** 1.0
**Autor:** Nixon Cuena
**Fecha:** 2026-07-28
**Estado:** Aprobado para Baseline v1.0

---

## 1. Introducción

Este documento describe el diseño del **Sistema de Turnos** definido en `SRS_v1.md`. El diseño
es deliberadamente simple para priorizar la gestión de configuración por encima del tamaño del
código.

## 2. Arquitectura general

Arquitectura **monolítica en capas** dentro de un único proceso de línea de comandos:

```
+-------------------------------------------+
|                CLI (main)                 |   Capa de presentación
|   demostración: registra y llama turnos   |
+-------------------------------------------+
                    |
                    v
+-------------------------------------------+
|             GestorTurnos                  |   Capa de lógica de negocio
|  registrar() / llamar_siguiente()         |
|  en_espera()                              |
+-------------------------------------------+
                    |
                    v
+-------------------------------------------+
|        Cola en memoria (FIFO)             |   Capa de datos (volátil)
|         collections.deque                 |
+-------------------------------------------+
```

## 3. Componentes

| Componente | Responsabilidad | Requisitos que cubre |
|------------|-----------------|----------------------|
| `GestorTurnos` | Núcleo de negocio: asigna turnos correlativos y administra la cola FIFO. | REQ-001, REQ-002, REQ-003, REQ-004 |
| `registrar(nombre)` | Registra un cliente y devuelve su número de turno. | REQ-001 |
| `llamar_siguiente()` | Extrae y devuelve el turno más antiguo; controla la cola vacía. | REQ-002, REQ-004 |
| `en_espera()` | Devuelve la cantidad de turnos pendientes. | REQ-003 |
| CLI `main()` | Punto de entrada de demostración por consola. | — |

## 4. Modelo de datos

- **Turno** = entero correlativo (`1, 2, 3, ...`).
- **Cola** = `collections.deque` de tuplas `(numero_turno, nombre_cliente)`.
- **Contador** = entero que almacena el último turno asignado.

No hay persistencia en v1.0: los datos viven solo durante la ejecución (decisión consciente,
ver sección 6).

## 5. Diseño de configuración

La configuración se externaliza en `config/config.example` (plantilla no real). Parámetros
previstos:

- `PREFIJO_TURNO`: prefijo visual del turno (ej. `A`).
- `LIMITE_COLA`: máximo de turnos en espera.
- `MENSAJE_BIENVENIDA`: texto mostrado en consola.

El archivo real (`config/config.local`) se ignora por Git para no versionar valores del entorno.

## 6. Decisiones técnicas

1. **Python 3.8+ sin dependencias externas** — maximiza portabilidad y reproducibilidad (REQ-006).
2. **Cola en memoria (`deque`)** en lugar de base de datos — mantiene la práctica enfocada en
   gestión de configuración, no en infraestructura. La persistencia se plantea como mejora futura.
3. **FIFO estricto** — modela con fidelidad un sistema real de atención por orden de llegada (REQ-002).
4. **Manejo controlado de cola vacía** — evita excepciones no gestionadas y mejora la robustez (REQ-004).

## 7. Trabajo futuro (fuera de la baseline v1.0)

- Persistencia (archivo o base de datos).
- Interfaz web o gráfica.
- Prioridades de atención (turnos preferenciales).

---

_Documento aprobado como parte de la línea base **v1.0**._
