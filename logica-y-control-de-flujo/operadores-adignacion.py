#operadores de asignacion
x = 5
print("Valor inicial de x:", x)
x += 3  #equivalente a x = x + 3, se pude usar con todos los operadores aritmeticos
print("Despues de x += 3:", x)

#Walrus operator (Python 3.8+) :=
print(z := 10)  #asigna 10 a z y lo imprime inmediatamente
print("Valor de z despues del walrus operator:", z)
