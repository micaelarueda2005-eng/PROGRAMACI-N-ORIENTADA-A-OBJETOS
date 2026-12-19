# Taller Práctico - Semana 2: Mi primer modelo orientado a objetos en Python

**Asignatura:** Programación Orientada a Objetos  
**Archivo principal:** `CUENTA BANCARIA.PY`

## Descripción
Este proyecto implementa un modelo básico de una **Cuenta Bancaria** en Python aplicando los fundamentos de la Programación Orientada a Objetos (POO): abstracción, clases, atributos, métodos y creación de objetos.

## Estructura de la clase `CuentaBancaria`
* **Atributos:**
  * `titular`: Nombre del propietario de la cuenta.
  * `numero_cuenta`: Número identificador de la cuenta.
  * `saldo`: Saldo actual disponible en la cuenta.
* **Métodos:**
  * `depositar(monto)`: Permite sumar un monto válido al saldo.
  * `retirar(monto)`: Permite descontar un monto si existen fondos suficientes.
  * `mostrar_informacion()`: Muestra el estado actual (titular, número de cuenta y saldo).

## Objetos creados y ejecución
En el programa se instancian dos objetos independientes (`cuenta1` y `cuenta2`) sobre los cuales se realizan operaciones de depósito, retiro y validación de fondos insuficientes, mostrando el estado inicial y final en consola.

### Cómo ejecutarlo
```bash
python "CUENTA BANCARIA.PY"
