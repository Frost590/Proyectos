"""
core/operaciones.py
-------------------
Módulo con las operaciones bancarias del ATM:
  - Consultar saldo
  - Retirar dinero
  - Consignar dinero

Responsable: Daniel Cantor Laiseca

Cada función recibe el saldo actual y el historial, y retorna
el saldo actualizado junto al historial con el nuevo registro.
"""

from utils.mensajes import (
    mostrar_saldo,
    mostrar_retiro_exitoso,
    mostrar_saldo_insuficiente,
    mostrar_consignacion_exitosa,
    mostrar_monto_invalido,
)
from utils.historial import registrar_evento
from utils.formato import formatear_moneda


def consultar_saldo(saldo: float, historial: list) -> tuple[float, list]:
    """
    Muestra el saldo actual de la cuenta.

    Parámetros:
        saldo (float): Saldo actual.
        historial (list): Lista de transacciones de la sesión.

    Retorna:
        tuple[float, list]: Saldo sin cambios y historial actualizado.
    """
    mostrar_saldo(saldo)
    registrar_evento(historial, f"Consulta de saldo: {formatear_moneda(saldo)}")
    return saldo, historial


def retirar(saldo: float, historial: list) -> tuple[float, list]:
    """
    Procesa un retiro de dinero validando que el monto sea positivo
    y que el saldo disponible sea suficiente.

    Parámetros:
        saldo (float): Saldo actual.
        historial (list): Lista de transacciones de la sesión.

    Retorna:
        tuple[float, list]: Nuevo saldo y historial actualizado.
    """
    try:
        monto: float = float(input("💸 Ingrese el monto a retirar: $").strip())
    except ValueError:
        mostrar_monto_invalido()
        return saldo, historial

    # Estructura selectiva: validación del monto y del saldo
    if monto <= 0:
        mostrar_monto_invalido()
        registrar_evento(historial, f"Retiro rechazado – monto inválido: {formatear_moneda(monto)}")

    elif monto > saldo:
        mostrar_saldo_insuficiente(saldo, monto)
        registrar_evento(historial, f"Retiro rechazado – saldo insuficiente (solicitado: {formatear_moneda(monto)})")

    else:
        saldo -= monto
        mostrar_retiro_exitoso(monto, saldo)
        registrar_evento(historial, f"Retiro exitoso: -{formatear_moneda(monto)} | Saldo: {formatear_moneda(saldo)}")

    return saldo, historial


def consignar(saldo: float, historial: list) -> tuple[float, list]:
    """
    Procesa una consignación (depósito) validando que el monto sea positivo.

    Parámetros:
        saldo (float): Saldo actual.
        historial (list): Lista de transacciones de la sesión.

    Retorna:
        tuple[float, list]: Nuevo saldo y historial actualizado.
    """
    try:
        monto: float = float(input("💰 Ingrese el monto a consignar: $").strip())
    except ValueError:
        mostrar_monto_invalido()
        return saldo, historial

    # Estructura selectiva: validación del monto
    if monto <= 0:
        mostrar_monto_invalido()
        registrar_evento(historial, f"Consignación rechazada – monto inválido: {formatear_moneda(monto)}")
    else:
        saldo += monto
        mostrar_consignacion_exitosa(monto, saldo)
        registrar_evento(historial, f"Consignación exitosa: +{formatear_moneda(monto)} | Saldo: {formatear_moneda(saldo)}")

    return saldo, historial
