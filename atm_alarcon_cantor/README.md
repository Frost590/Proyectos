# 🏦 ATM en Consola – Universidad de Cundinamarca

**Proyecto de Programación en Python – Pensamiento Algorítmico**  
Sede Facatativá · Primer Semestre 2025

**Autores:** Alex Alarcón Olarte · Daniel Cantor Laiseca

---

## 📁 Estructura del Proyecto

```
atm_alarcon_cantor/
│
├── main.py                   ← Punto de entrada del programa
│
├── config/
│   └── constantes.py         ← Valores fijos: máx. intentos, opciones de menú
│
├── core/
│   ├── autenticacion.py      ← Validación de PIN y bloqueo de cuenta
│   ├── menu.py               ← Ciclo principal del menú (while)
│   └── operaciones.py        ← Retirar, consignar y consultar saldo
│
├── data/
│   └── cuenta.py             ← Datos iniciales (PIN y saldo)
│
├── utils/
│   ├── formato.py            ← Formato de moneda colombiana
│   ├── historial.py          ← Registro y visualización del historial
│   └── mensajes.py           ← Todos los textos del programa
│
└── tests/
    └── pruebas_escritorio.py ← Casos de prueba (Sección 6 del informe)
```

---

## ▶️ Cómo ejecutar

```bash
python main.py
```

**Requisito:** Python 3.10 o superior (no requiere librerías externas).

---

## 🧪 Cómo correr las pruebas

```bash
python tests/pruebas_escritorio.py
```

---

## 🔐 Credenciales de prueba

| Campo | Valor   |
|-------|---------|
| PIN   | `1234`  |
| Saldo | $500,000|

---

## ⚙️ Estructuras de control implementadas

| Estructura   | Dónde se usa                                           |
|--------------|--------------------------------------------------------|
| Secuencial   | Inicialización de variables en `main.py` y `cuenta.py` |
| `if/elif/else` | Validación de PIN, opciones del menú, montos         |
| `while`      | Ciclo de PIN (`autenticacion.py`) y menú (`menu.py`)  |
