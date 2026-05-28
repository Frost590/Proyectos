"""
tests/pruebas_escritorio.py
----------------------------
Pruebas automáticas que verifican los 4 casos de escritorio
definidos en el proyecto (Sección 6 del documento).

Ejecutar con:
    python tests/pruebas_escritorio.py

No requiere librerías externas; usa solo el módulo estándar unittest.

Autores: Alex Alarcón Olarte / Daniel Cantor Laiseca
"""

import unittest
import sys
import os

# Permitir importar desde la raíz del proyecto
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from core.operaciones import consultar_saldo, retirar, consignar
from utils.formato import formatear_moneda


class TestConsultaSaldo(unittest.TestCase):
    """Verifica que consultar saldo no modifica el saldo."""

    def test_saldo_no_cambia(self):
        saldo_original = 500_000.0
        saldo_resultado, _ = consultar_saldo(saldo_original, [])
        self.assertEqual(saldo_resultado, saldo_original)

    def test_historial_registrado(self):
        _, historial = consultar_saldo(500_000.0, [])
        self.assertTrue(any("Consulta" in e for e in historial))


class TestRetiro(unittest.TestCase):
    """
    Caso 1 – Retiro válido
    Caso 3 – Retiro con saldo insuficiente
    """

    def setUp(self):
        self.saldo_inicial = 500_000.0

    def _retirar_simulado(self, monto: float):
        """Helper: simula entrada del usuario para retirar."""
        import unittest.mock as mock
        with mock.patch("builtins.input", return_value=str(monto)):
            return retirar(self.saldo_inicial, [])

    def test_retiro_valido(self):
        """Caso 1: retiro de $100,000 desde saldo de $500,000."""
        nuevo_saldo, historial = self._retirar_simulado(100_000)
        self.assertEqual(nuevo_saldo, 400_000.0)
        self.assertTrue(any("Retiro exitoso" in e for e in historial))

    def test_retiro_saldo_insuficiente(self):
        """Caso 3: intento de retirar $800,000 con saldo de $500,000."""
        nuevo_saldo, historial = self._retirar_simulado(800_000)
        self.assertEqual(nuevo_saldo, self.saldo_inicial)  # Saldo sin cambios
        self.assertTrue(any("insuficiente" in e for e in historial))

    def test_retiro_monto_cero(self):
        """Monto de 0 debe ser rechazado."""
        nuevo_saldo, historial = self._retirar_simulado(0)
        self.assertEqual(nuevo_saldo, self.saldo_inicial)
        self.assertTrue(any("inválido" in e for e in historial))

    def test_retiro_monto_negativo(self):
        """Monto negativo debe ser rechazado."""
        nuevo_saldo, historial = self._retirar_simulado(-50_000)
        self.assertEqual(nuevo_saldo, self.saldo_inicial)


class TestConsignacion(unittest.TestCase):
    """Caso 4 – Consignación válida."""

    def setUp(self):
        self.saldo_inicial = 500_000.0

    def _consignar_simulado(self, monto: float):
        import unittest.mock as mock
        with mock.patch("builtins.input", return_value=str(monto)):
            return consignar(self.saldo_inicial, [])

    def test_consignacion_valida(self):
        """Caso 4: consignar $200,000 sobre saldo de $500,000 → $700,000."""
        nuevo_saldo, historial = self._consignar_simulado(200_000)
        self.assertEqual(nuevo_saldo, 700_000.0)
        self.assertTrue(any("Consignación exitosa" in e for e in historial))

    def test_consignacion_monto_negativo(self):
        """Monto negativo debe ser rechazado."""
        nuevo_saldo, historial = self._consignar_simulado(-1)
        self.assertEqual(nuevo_saldo, self.saldo_inicial)


class TestFormatoMoneda(unittest.TestCase):
    """Verifica el formato de presentación de moneda."""

    def test_formato_basico(self):
        self.assertEqual(formatear_moneda(500_000.0), "$500,000.00")

    def test_formato_millones(self):
        self.assertEqual(formatear_moneda(1_234_567.5), "$1,234,567.50")

    def test_formato_cero(self):
        self.assertEqual(formatear_moneda(0), "$0.00")


if __name__ == "__main__":
    print("=" * 50)
    print("  PRUEBAS DE ESCRITORIO – ATM UniCundinamarca")
    print("=" * 50)
    unittest.main(verbosity=2)
