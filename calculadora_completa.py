import math

def mostrar_menu():
    print("\n🧮 Calculadora con Menú Avanzado")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Potencia")
    print("6. Raíz cuadrada")
    print("7. Salir")

def guardar_en_historial(texto):
    with open("historial_calculadora.txt", "a", encoding="utf-8") as archivo:
        archivo.write(texto + "\n")

while True:
    mostrar_menu()
    opcion = input("Elige una opción (1-7): ")

    if opcion == "7":
        print("¡Hasta luego, Ebaldo!")
        break

    if opcion in ["1", "2", "3", "4", "5"]:
        num1 = float(input("Escribe el primer número: "))
        num2 = float(input("Escribe el segundo número: "))

        if opcion == "1":
            resultado = num1 + num2
            texto = f"{num1} + {num2} = {resultado}"
        elif opcion == "2":
            resultado = num1 - num2
            texto = f"{num1} - {num2} = {resultado}"
        elif opcion == "3":
            resultado = num1 * num2
            texto = f"{num1} * {num2} = {resultado}"
        elif opcion == "4":
            if num2 != 0:
                resultado = num1 / num2
                texto = f"{num1} / {num2} = {resultado}"
            else:
                texto = "❌ Error: No se puede dividir por cero"
        elif opcion == "5":
            resultado = num1 ** num2
            texto = f"{num1} ^ {num2} = {resultado}"

    elif opcion == "6":
        num = float(input("Escribe el número: "))
        if num >= 0:
            resultado = math.sqrt(num)
            texto = f"√{num} = {resultado}"
        else:
            texto = "❌ Error: No se puede sacar raíz de un número negativo"
    else:
        texto = "❌ Opción no válida. Intenta de nuevo."

    print("\nResultado:")
    print(texto)
    guardar_en_historial(texto)
