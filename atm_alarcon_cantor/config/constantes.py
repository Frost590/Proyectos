"""
config/constantes.py
--------------------
Constantes globales del sistema ATM.
Centraliza todos los valores fijos para facilitar cambios futuros.
"""

# Número máximo de intentos de PIN permitidos antes del bloqueo
MAX_INTENTOS_PIN = 3

# Opciones del menú principal
OPCION_CONSULTAR_SALDO  = "1"
OPCION_RETIRAR          = "2"
OPCION_CONSIGNAR        = "3"
OPCION_HISTORIAL        = "4"
OPCION_SALIR            = "5"

# Formato de moneda para los mensajes al usuario
PREFIJO_MONEDA = "$"
SEPARADOR_MILES = ","
