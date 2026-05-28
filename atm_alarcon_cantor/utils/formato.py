"""
utils/formato.py
----------------
Utilidades de formato para presentación de datos al usuario.

Responsable: Daniel Cantor Laiseca
"""


def formatear_moneda(valor: float) -> str:
    """
    Convierte un número flotante a formato de moneda colombiana.

    Ejemplo:
        500000.0  →  "$500,000.00"
        1234567.5 →  "$1,234,567.50"

    Parámetros:
        valor (float): Cantidad a formatear.

    Retorna:
        str: Cadena formateada con símbolo de peso y separadores de miles.
    """
    return f"${valor:,.2f}"
