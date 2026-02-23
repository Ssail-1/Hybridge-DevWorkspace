def juego(inferior=None, superior=None, fase="inicio"):
    # Pedir el rango inicial solo la primera vez
    if fase == "inicio":
        print("Voy a intentar adivinar un número que pienses usando búsqueda binaria.\n")

        a = int(input("Ingresa el primer número (entero): "))
        b = int(input("Ingresa el segundo número (entero y distinto al primero): "))

        if a == b:
            print("Los números deben ser distintos. Intenta de nuevo.")
            return

        # Aseguramos que inferior < superior
        if a > b:
            a, b = b, a

        print(f"\nPiensa en un número ENTERO entre {a} y {b} (incluidos).")
        print("No lo escribas, solo piénsalo. Yo lo intentaré adivinar.\n")

        # Llamamos recursivamente a la MISMA función, ahora en fase de adivinanza
        return juego(a, b, fase="adivinar")

    # Adivinar recursivamente usando búsqueda binaria
    if fase == "adivinar":
        # Caso base de error lógico: el rango ya no tiene sentido
        if inferior > superior:
            print("Parece que hubo una inconsistencia en las respuestas. Ya no hay números posibles.")
            return

        # Punto medio para búsqueda binaria
        medio = (inferior + superior) // 2

        print(f"¿Tu número es {medio}?")
        respuesta = input("Responde 'mayor', 'menor' o 'igual': ").strip().lower()

        if respuesta == "igual":
            print(f"¡Genial! Adiviné tu número: {medio} 🎉")
            return

        elif respuesta == "mayor":
            # El número pensado es mayor que 'medio' → ajustamos el límite inferior
            return juego(medio + 1, superior, fase="adivinar")

        elif respuesta == "menor":
            # El número pensado es menor que 'medio' → ajustamos el límite superior
            return juego(inferior, medio - 1, fase="adivinar")

        else:
            print("No entendí tu respuesta. Intenta de nuevo con 'mayor', 'menor' o 'igual'.\n")
            return juego(inferior, superior, fase="adivinar")


# Llamada inicial al programa
juego()
