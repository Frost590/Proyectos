"""
core/menu.py
------------
Módulo del menú principal del ATM.

Responsable: Daniel Cantor Laiseca

Contiene el ciclo while que mantiene el programa activo
y despacha cada opción a su módulo correspondiente.
"""

from config.constantes import (
    OPCION_CONSULTAR_SALDO,
    OPCION_RETIRAR,
    OPCION_CONSIGNAR,
    OPCION_HISTORIAL,
    OPCION_SALIR,
)
from core.operaciones import consultar_saldo, retirar, consignar
from utils.mensajes import mostrar_menu, mostrar_opcion_invalida
from utils.historial import mostrar_historial


def ejecutar_menu(saldo: float, historial: list) -> list:
    """
    Despliega el menú principal y mantiene la sesión activa.

    Estructura repetitiva (while): el menú se repite hasta que
    el usuario elige la opción 5 (Salir).

    Parámetros:
        saldo (float): Saldo inicial de la sesión.
        historial (list): Historial de la autenticación.

    Retorna:
        list: Historial completo de la sesión al salir.
    """
    sesion_activa: bool = True

    # Estructura repetitiva: ciclo del menú principal
    while sesion_activa:
        mostrar_menu()
        opcion: str = input("👉 Seleccione una opción (1-5): ").strip()

        # Estructura selectiva: despacho por opción elegida
        if opcion == OPCION_CONSULTAR_SALDO:
            saldo, historial = consultar_saldo(saldo, historial)

        elif opcion == OPCION_RETIRAR:
            saldo, historial = retirar(saldo, historial)

        elif opcion == OPCION_CONSIGNAR:
            saldo, historial = consignar(saldo, historial)

        elif opcion == OPCION_HISTORIAL:
            mostrar_historial(historial)

        elif opcion == OPCION_SALIR:
            sesion_activa = False

        else:
            mostrar_opcion_invalida()

    return historial
