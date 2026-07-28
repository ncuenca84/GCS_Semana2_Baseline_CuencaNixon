"""Sistema de Turnos — implementación mínima (Baseline v1.0).

Gestiona una cola de atención FIFO: registra clientes, entrega números de
turno correlativos y llama al siguiente en orden de llegada.

Cubre los requisitos REQ-001..REQ-004 del SRS v1.
Ejecutable con Python 3.8+ sin dependencias externas (REQ-006).
"""

from collections import deque


class GestorTurnos:
    """Núcleo de negocio del Sistema de Turnos (cola FIFO en memoria)."""

    def __init__(self):
        self._cola = deque()      # tuplas (numero_turno, nombre_cliente)
        self._ultimo_turno = 0    # contador del último turno asignado

    def registrar(self, nombre):
        """Registra un cliente y devuelve su número de turno correlativo (REQ-001)."""
        self._ultimo_turno += 1
        self._cola.append((self._ultimo_turno, nombre))
        return self._ultimo_turno

    def llamar_siguiente(self):
        """Devuelve el siguiente turno en orden de llegada (REQ-002).

        Si la cola está vacía, devuelve None sin lanzar excepción (REQ-004).
        """
        if not self._cola:
            return None
        return self._cola.popleft()

    def en_espera(self):
        """Devuelve la cantidad de turnos actualmente en espera (REQ-003)."""
        return len(self._cola)


def main():
    """Demostración por consola del Sistema de Turnos."""
    gestor = GestorTurnos()
    print("=== Sistema de Turnos (Baseline v1.0) ===")

    for cliente in ("Ana", "Luis", "Marta"):
        turno = gestor.registrar(cliente)
        print(f"Registrado {cliente} -> turno A{turno:03d}")

    print(f"\nTurnos en espera: {gestor.en_espera()}")

    print("\nAtendiendo en orden de llegada (FIFO):")
    siguiente = gestor.llamar_siguiente()
    while siguiente is not None:
        numero, nombre = siguiente
        print(f"  Llamando turno A{numero:03d} - {nombre}")
        siguiente = gestor.llamar_siguiente()

    # Caso controlado: cola vacía (REQ-004)
    if gestor.llamar_siguiente() is None:
        print("\nNo hay turnos en espera.")


if __name__ == "__main__":
    main()
