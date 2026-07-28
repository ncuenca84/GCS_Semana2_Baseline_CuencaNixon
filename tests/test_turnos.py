"""Pruebas básicas del Sistema de Turnos (Baseline v1.0).

Placeholder funcional que valida los requisitos REQ-001..REQ-004.
Ejecutar con:  python3 -m unittest discover -s tests -v
"""

import os
import sys
import unittest

# Permite importar src/ sin instalar el paquete
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from turnos import GestorTurnos  # noqa: E402


class TestGestorTurnos(unittest.TestCase):

    def setUp(self):
        self.gestor = GestorTurnos()

    def test_registrar_asigna_turno(self):
        """REQ-001: turnos correlativos y únicos."""
        self.assertEqual(self.gestor.registrar("Ana"), 1)
        self.assertEqual(self.gestor.registrar("Luis"), 2)

    def test_fifo_orden(self):
        """REQ-002: se atiende al más antiguo primero (FIFO)."""
        self.gestor.registrar("Ana")
        self.gestor.registrar("Luis")
        self.assertEqual(self.gestor.llamar_siguiente(), (1, "Ana"))
        self.assertEqual(self.gestor.llamar_siguiente(), (2, "Luis"))

    def test_conteo_en_espera(self):
        """REQ-003: contador de turnos en espera."""
        self.assertEqual(self.gestor.en_espera(), 0)
        self.gestor.registrar("Ana")
        self.assertEqual(self.gestor.en_espera(), 1)

    def test_cola_vacia(self):
        """REQ-004: llamar con cola vacía no falla y devuelve None."""
        self.assertIsNone(self.gestor.llamar_siguiente())


if __name__ == "__main__":
    unittest.main()
