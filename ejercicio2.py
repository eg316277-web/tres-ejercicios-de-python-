#nombre y sexo

nombre = input("Ingrese su nombre: ").strip().capitalize()
sexo = input("Ingrese su sexo (M/H): ").strip().upper()

# Mujeres con nombre anterior a M o Hombres con nombre posterior a N
if (sexo == "M" and nombre < "M") or (sexo == "H" and nombre > "N"):
    grupo = "A"
else:
    grupo = "B"

print(f"Te corresponde el Grupo: {grupo}")