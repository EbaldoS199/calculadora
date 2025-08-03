print("🧮 Calculadora con Menú")

print("\nElige una operación:")
print("1. Sumar")
print("2. Restar")
print("3. Multiplicar")
print("4. Dividir")

opcion = input("Escribe el número de la opción: ")

num1 = float(input("Escribe el primer número: "))
num2 = float(input("Escribe el segundo número: "))

if opcion == "1":
    resultado = num1 + num2
    operacion = "suma"
elif opcion == "2":
    resultado = num1 - num2
    operacion = "resta"
elif opcion == "3":
    resultado = num1 * num2
    operacion = "multiplicación"
elif opcion == "4":
    if num2 != 0:
        resultado = num1 / num2
        operacion = "división"
    else:
        resultado = "Error: no se puede dividir por cero."
        operacion = "división"
else:
    resultado = "Opción no válida"
    operacion = "ninguna"

print(f"\nResultado de la {operacion}: {resultado}")
