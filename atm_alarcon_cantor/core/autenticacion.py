"""
core/autenticacion.py
---------------------
Módulo de validación de PIN y control de acceso.

Responsable: Alex Alarcón Olarte

Lógica:
  - Solicita el PIN hasta MAX_INTENTOS_PIN veces (estructura while).
  - Compara el PIN ingresado con el PIN correcto (estructura if/else).
  - Bloquea la cuenta si se superan los intentos permitidos.
  - Retorna una tupla (acceso: bool, historial: list).
"""

from config.constantes import MAX_INTENTOS_PIN
from utils.mensajes import (
    mostrar_acceso_concedido,
    mostrar_pin_incorrecto,
    mostrar_cuenta_bloqueada,
)
from utils.historial import registrar_evento


def validar_pin(pin_correcto: str) -> tuple[bool, list]:
    """
    Solicita el PIN al usuario y valida el acceso.

    Parámetros:
        pin_correcto (str): El PIN válido almacenado en el sistema.

    Retorna:
        tuple[bool, list]:
            - True  si el acceso fue concedido, False si la cuenta quedó bloqueada.
            - Lista de eventos ocurridos durante la autenticación.
    """
    intentos: int = 0
    historial: list = []

    # Estructura repetitiva: ciclo de validación de PIN
    while intentos < MAX_INTENTOS_PIN:
        pin_ingresado: str = input("🔒 Ingrese su PIN de 4 dígitos: ").strip()

        # Estructura selectiva: verificación del PIN
        if pin_ingresado == pin_correcto:
            mostrar_acceso_concedido()
            registrar_evento(historial, "Inicio de sesión exitoso")
            return True, historial
        else:
            intentos += 1
            restantes: int = MAX_INTENTOS_PIN - intentos
            mostrar_pin_incorrecto(intentos, MAX_INTENTOS_PIN, restantes)
            registrar_evento(historial, f"Intento de PIN fallido ({intentos}/{MAX_INTENTOS_PIN})")

    # Se superaron los intentos: bloqueo de cuenta
    mostrar_cuenta_bloqueada()
    registrar_evento(historial, "Cuenta bloqueada por intentos fallidos")
    return False, historial
