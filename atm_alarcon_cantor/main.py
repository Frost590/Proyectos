"""
Cajero Automático (ATM) en Consola
Universidad de Cundinamarca – Sede Facatativá
Pensamiento Algorítmico – Primer Semestre 2025

Autores:
  Alex Alarcón Olarte
  Daniel Cantor Laiseca

Archivo principal: punto de entrada del programa.
"""

from core.autenticacion import validar_pin
from core.menu import ejecutar_menu
from data.cuenta import saldo_inicial, pin_correcto
from utils.mensajes import mostrar_bienvenida, mostrar_cierre


def main():
    mostrar_bienvenida()

    # Autenticación del usuario
    acceso, historial = validar_pin(pin_correcto)

    if acceso:
        historial = ejecutar_menu(saldo_inicial, historial)

    mostrar_cierre(historial)


if __name__ == "__main__":
    main()
