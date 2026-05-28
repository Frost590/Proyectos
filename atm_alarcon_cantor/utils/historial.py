"""
utils/historial.py
------------------
Módulo para registrar y mostrar el historial de transacciones.

Responsable: Alex Alarcón Olarte

El historial es una lista de strings que se va llenando durante
la sesión y se muestra al final o cuando el usuario lo solicita.
"""

from datetime import datetime


def registrar_evento(historial: list, descripcion: str) -> None:
    """
    Agrega una entrada al historial con marca de tiempo.

    Parámetros:
        historial (list): Lista donde se almacenan los eventos.
        descripcion (str): Texto descriptivo del evento.
    """
    hora = datetime.now().strftime("%H:%M:%S")
    historial.append(f"[{hora}] {descripcion}")


def mostrar_historial(historial: list) -> None:
    """
    Imprime todas las transacciones registradas en la sesión.

    Parámetros:
        historial (list): Lista de eventos de la sesión.
    """
    print("\n📋 HISTORIAL DE TRANSACCIONES DE LA SESIÓN")
    print("-" * 50)

    if not historial:
        print("  (Sin movimientos registrados)")
    else:
        for i, evento in enumerate(historial, start=1):
            print(f"  {i:>2}. {evento}")

    print("-" * 50)
