#edad del cliente


edad = int(input("Ingrese la edad del cliente: "))

if edad < 5:
    precio = 0
elif 5 <= edad <= 18:
    precio = 5000
else:
    precio = 10000

if precio == 0:
    print("El cliente entra GRATIS.")
else:
    print(f"El precio de la entrada es: ${precio:,} COP")