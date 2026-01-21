x = 1   #entero
y = 2.5 #decimal
z = 1j  #numero complejo

print(type(x))
print(type(y))
print(type(z))

positivo = 5
negativo = -5

imaginario = -5 + 3j

xf = float(x) #convierte a decimal
print(type(xf))
print(xf)

yi = int(y) #convierte a entero
print(type(yi))
print(yi)

#int y float pueden castearse a complejos
xc = complex(z) #convierte a complejo
print(type(xc))
print(xc)

yc = complex(y) #convierte a complejo
print(type(yc))
print(yc)

import random
print(random.randrange(1,10)) #numero aleatorio entre 1 y 10, no incluendo el 10
