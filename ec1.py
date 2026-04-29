# CALCULADORA DE PENSIÓN ALIMENTICIA
# (#) sirve para describir el programa, no se ejecuta 

print(" CALCULADORA DE PENSIÓN ALIMENTICIA ")
# (print) sirve para mostrar texto en la terminal

# (input) detiene el programa y espera que la persona escriba algo.
# (float) convierte lo que el usuario escribe en un número decimal.
sueldo = float(input("¿Cuál es el sueldo mensual del obligado? S/ "))
hijos = int(input("¿Cuántos hijos tiene? "))
porcentaje = float(input("¿Qué porcentaje solicita como pensión? % "))

# (if) significa "sí" como una condición.
if porcentaje > 60:
    print("El porcentaje supera el límite legal del 60%")
    print("Se aplicará el máximo permitido: 60%")
    porcentaje = 60

pension = (sueldo * porcentaje) / 100
restante = sueldo - pension


print("RESULTADO")


print("Sueldo del obligado:           S/", sueldo)
print("Número de hijos:              ", hijos)
print("Porcentaje aplicado:          ", porcentaje, "%")
print("Pensión mensual:              S/", pension)
print("Lo que le queda al obligado:  S/", restante)

