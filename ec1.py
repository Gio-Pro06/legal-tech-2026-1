# CALCULADORA DE PENSIÓN ALIMENTICIA
# (#) sirve para describir el programa, no se ejecuta 

# (print) sirve para mostrar texto en la terminal
print("CALCULADORA DE PENSIÓN ALIMENTICIA")

# (input) detiene el programa y espera que la persona escriba algo.
# (float) convierte lo que el usuario escribe en un número decimal.
sueldo = float(input("¿Cuál es el sueldo del obligado? "))
# (int) convierte el texto en numero entero.
hijos = int(input("¿Cuántos hijos tiene? "))

# (if) significa "sí" como una condición.
if hijos == 1:
    porcentaje = 25
# (elif) significa “si no, pero si…”.. 
elif hijos == 2:
    porcentaje = 40
# (else) significa “en cualquier otro caso”.
else:
    porcentaje = 50

pension = (sueldo * porcentaje) / 100

print("La pensión alimenticia es:", pension)

