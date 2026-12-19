# Taller Práctico - Semana 2: Mi primer modelo orientado a objetos en Python
# Objeto del mundo real: Cuenta Bancaria

class CuentaBancaria:
    """Representa una cuenta bancaria básica con operaciones de depósito y retiro."""

    def __init__(self, titular, numero_cuenta, saldo_inicial=0.0):
        # Atributos de la clase (mínimo 3 requeridos)
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial

    # Método 1: Depositar dinero
    def depositar(self, monto):
        if monto > 0:
            self.saldo += monto
            print(f"[+] Depósito exitoso de ${monto:.2f} en la cuenta de {self.titular}.")
        else:
            print("[-] El monto a depositar debe ser mayor a cero.")

    # Método 2: Retirar dinero
    def retirar(self, monto):
        if monto <= 0:
            print("[-] El monto a retirar debe ser mayor a cero.")
        elif monto > self.saldo:
            print(f"[-] Fondos insuficientes en la cuenta de {self.titular}. Saldo actual: ${self.saldo:.2f}")
        else:
            self.saldo -= monto
            print(f"[-] Retiro exitoso de ${monto:.2f} en la cuenta de {self.titular}.")

    # Método 3 (adicional): Mostrar información del objeto
    def mostrar_informacion(self):
        print(f"Titular: {self.titular} | N° Cuenta: {self.numero_cuenta} | Saldo: ${self.saldo:.2f}")


# --- Creación y uso de objetos (mínimo 2 requeridos) ---
if __name__ == "__main__":
    print("=== ESTADO INICIAL DE LAS CUENTAS ===")
    cuenta1 = CuentaBancaria("Ana Torres", "001-45892-1", 150.00)
    cuenta2 = CuentaBancaria("Carlos Méndez", "002-78310-4", 50.00)

    cuenta1.mostrar_informacion()
    cuenta2.mostrar_informacion()

    print("\n=== MOVIMIENTOS BANCARIOS ===")
    # Operaciones en el primer objeto
    cuenta1.depositar(75.50)
    cuenta1.retirar(40.00)

    # Operaciones en el segundo objeto
    cuenta2.retirar(100.00)  # Prueba de fondos insuficientes
    cuenta2.depositar(80.00)
    cuenta2.retirar(30.00)

    print("\n=== ESTADO FINAL DE LAS CUENTAS ===")
    cuenta1.mostrar_informacion()
    cuenta2.mostrar_informacion()