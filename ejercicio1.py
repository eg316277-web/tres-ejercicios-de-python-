
#salario y impuesto
salario = float(input("Ingrese su salario mensual: "))

if salario > 30_000_000:
    impuesto = salario * 0.10
elif salario > 20_000_000:
    impuesto = salario * 0.08
elif salario > 15_000_000:
    impuesto = salario * 0.05
elif salario >= 12_000_000:
    impuesto = salario * 0.03
else:
    impuesto = 0

print(f"El impuesto a pagar es: ${impuesto:,.2f}")







