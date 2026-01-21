i = 0
while i <= 10:
    i += 1
    if i == 5:
        # break # Sale del bucle cuando i es igual a 5
        continue # Omite el resto del código en esta iteración cuando i es igual a 5
    print(i)
else:
    print("El bucle ha finalizado correctamente.")
