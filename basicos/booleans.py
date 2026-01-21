v = True
f = False

print(v) # Imprime: True
print(f) # Imprime: False

print(5 > 3)  # Imprime: True
print(5 < 3) # Imprime: False

print(bool("Hola mundo"))  # Imprime: True
print(bool(""))  # Imprime: False

print(bool(10))  # Imprime: True
print(bool(["Pera", "Manzana"]))  # Imprime: True

print(bool(0))  # Imprime: False
print(bool([]))  # Imprime: False
prtin(bool(None))  # Imprime: False

x = 123
print(isinstance(x, int))  # Imprime: True
print(isinstance(x, str))  # Imprime: False
