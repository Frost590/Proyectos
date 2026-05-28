"""
utils/mensajes.py
-----------------
Módulo centralizado de mensajes al usuario.
Mantiene todos los textos en un solo lugar para facilitar
cambios de idioma o estilo sin tocar la lógica del programa.

Responsable: Alex Alarcón Olarte / Daniel Cantor Laiseca
"""

from utils.formato import formatear_moneda

# ──────────────────────────────────────────
# Separadores visuales
# ──────────────────────────────────────────
LINEA = "=" * 50
LINEA_CORTA = "-" * 50


def mostrar_bienvenida() -> None:
    print(LINEA)
    print("   🏦  CAJERO AUTOMÁTICO – UniCundinamarca")
    print("        Sede Facatativá · Python ATM")
    print(LINEA)


def mostrar_menu() -> None:
    print(f"\n{LINEA_CORTA}")
    print("         MENÚ PRINCIPAL")
    print(LINEA_CORTA)
    print("  1. 💳  Consultar saldo")
    print("  2. 💸  Retirar dinero")
    print("  3. 💰  Consignar dinero")
    print("  4. 📋  Ver historial de transacciones")
    print("  5. 🚪  Salir")
    print(LINEA_CORTA)


# ──────────────────────────────────────────
# Autenticación
# ──────────────────────────────────────────

def mostrar_acceso_concedido() -> None:
    print("\n✅ Acceso concedido. ¡Bienvenido!")


def mostrar_pin_incorrecto(intento: int, maximo: int, restantes: int) -> None:
    print(f"\n❌ PIN incorrecto. Intento {intento}/{maximo}.", end=" ")
    if restantes > 0:
        print(f"Le quedan {restantes} intento(s).")
    else:
        print()


def mostrar_cuenta_bloqueada() -> None:
    print("\n🔒 Cuenta bloqueada por demasiados intentos fallidos.")
    print("   Comuníquese con su banco. El programa ha finalizado.")


# ──────────────────────────────────────────
# Operaciones
# ──────────────────────────────────────────

def mostrar_saldo(saldo: float) -> None:
    print(f"\n💳 Saldo disponible: {formatear_moneda(saldo)}")


def mostrar_retiro_exitoso(monto: float, nuevo_saldo: float) -> None:
    print(f"\n✅ Retiro exitoso de {formatear_moneda(monto)}.")
    print(f"   Nuevo saldo: {formatear_moneda(nuevo_saldo)}")


def mostrar_saldo_insuficiente(saldo: float, monto: float) -> None:
    print(f"\n⚠️  Saldo insuficiente.")
    print(f"   Saldo disponible: {formatear_moneda(saldo)}")
    print(f"   Monto solicitado: {formatear_moneda(monto)}")
    print("   Operación cancelada.")


def mostrar_consignacion_exitosa(monto: float, nuevo_saldo: float) -> None:
    print(f"\n✅ Consignación exitosa de {formatear_moneda(monto)}.")
    print(f"   Nuevo saldo: {formatear_moneda(nuevo_saldo)}")


def mostrar_monto_invalido() -> None:
    print("\n⚠️  El monto debe ser un número mayor a cero. Operación cancelada.")


def mostrar_opcion_invalida() -> None:
    print("\n⚠️  Opción no válida. Seleccione entre 1 y 5.")


# ──────────────────────────────────────────
# Cierre de sesión
# ──────────────────────────────────────────

def mostrar_cierre(historial: list) -> None:
    print(f"\n{LINEA}")
    print("   Gracias por usar el ATM UniCundinamarca.")
    print("   ¡Hasta luego y que tenga un excelente día!")
    print(LINEA)
