# SRS v1 — Especificación de Requisitos de Software

**Proyecto:** Sistema de Turnos
**Versión:** 1.0 (candidata a línea base)
**Autor:** Nixon Cuena
**Fecha:** 2026-07-28
**Estado:** Aprobado para Baseline v1.0

---

## 1. Propósito

Definir los requisitos del **Sistema de Turnos**, una aplicación mínima que gestiona una cola
de atención: registra clientes, entrega números de turno y llama al siguiente en orden de
llegada (FIFO). Este documento es un elemento de configuración y forma parte de la línea base.

## 2. Alcance

El sistema permite:
- Registrar un cliente y asignarle un número de turno.
- Consultar cuántos turnos hay en espera.
- Llamar (atender) al siguiente turno respetando el orden de llegada.

Queda **fuera de alcance** en v1.0: persistencia en base de datos, interfaz gráfica,
autenticación de usuarios y notificaciones.

## 3. Definiciones

- **Turno:** número correlativo asignado a un cliente al registrarse.
- **FIFO:** First In, First Out — el primero en llegar es el primero en ser atendido.
- **RF:** Requisito Funcional. **RNF:** Requisito No Funcional.

## 4. Requisitos funcionales

| ID      | Requisito | Prioridad | Criterio de aceptación |
|---------|-----------|-----------|------------------------|
| REQ-001 | El sistema debe registrar un nuevo cliente y asignarle un número de turno correlativo único. | Alta | Al registrar, el turno devuelto es igual al último asignado + 1. |
| REQ-002 | El sistema debe llamar al siguiente turno en orden de llegada (FIFO). | Alta | El turno atendido es siempre el más antiguo en espera. |
| REQ-003 | El sistema debe informar la cantidad de turnos actualmente en espera. | Media | El contador refleja registros menos atendidos. |
| REQ-004 | El sistema debe impedir llamar a un turno cuando la cola está vacía, devolviendo un aviso controlado. | Alta | Con la cola vacía, la operación no falla y notifica "sin turnos en espera". |

## 5. Requisitos no funcionales

| ID      | Requisito | Categoría | Criterio de aceptación |
|---------|-----------|-----------|------------------------|
| REQ-005 | El sistema debe responder a cada operación (registrar / llamar / consultar) en menos de 1 segundo con hasta 1000 turnos en cola. | Rendimiento | Medición local por debajo de 1 s. |
| REQ-006 | El código debe ejecutarse con Python 3.8+ sin dependencias externas, para asegurar portabilidad y reproducibilidad. | Portabilidad | `python3 src/turnos.py` corre en una instalación estándar. |
| REQ-007 | El sistema debe permitir consultar el número de turno que está siendo atendido actualmente (turno en curso). | Usabilidad | Tras llamar un turno, el sistema informa el número atendido; añadido **después** de la Baseline v1.0 (cambio controlado). |

## 6. Trazabilidad

| Requisito | Componente de diseño (SDD) | Prueba asociada |
|-----------|----------------------------|-----------------|
| REQ-001   | `GestorTurnos.registrar()` | `test_registrar_asigna_turno` |
| REQ-002   | `GestorTurnos.llamar_siguiente()` | `test_fifo_orden` |
| REQ-003   | `GestorTurnos.en_espera()` | `test_conteo_en_espera` |
| REQ-004   | `GestorTurnos.llamar_siguiente()` | `test_cola_vacia` |

---

_Documento aprobado como parte de la línea base **v1.0**._
