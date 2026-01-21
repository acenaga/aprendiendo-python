x = 5
y = 3
z = 10
if x > y or x > z:
    print("x es mayor que y o z")
elif x == y:
    print("x es igual a y")
else:
    print("ninguna de las condiciones anteriores se cumple")

a = "Python"
b = "JavaScript"
c = "Python"
if a == c:
    if a == b:
        print("a es igual a c, pero distinto a b")
    else:
        print("saliendo por el ese del if interno")
else:
    print("ninguna de las condiciones anteriores se cumple")

e = 10
f = 10
if e == f:
    #en caso de tener el caso de uso aun
    pass #esto es un placeholder hasta definir que va a pasar aca
