#indice
texto = "Este es un texto"
print(texto[0])  #primera letra
#slicing
print(texto[0:4])  #desde la posicion 0 hasta la 4 (no incluye la 4)
print(texto[0:15])  #desde la posicion 0 hasta la 15 (no incluye la 15)
print(texto[:7])  #desde el inicio hasta la posicion 7 (no incluye la 7)
print(texto[5:7])  #desde la posicion 5 hasta la 7 (no incluye la 7)
print(texto[5:-2])  #desde la posicion 5 hasta la -2 (no incluye la -2)

curso = "Este curso es de JavaScript, es muy JavaScript"
print(curso.replace("JavaScript", "Python"))  #reemplaza una subcadena por otra

#split
textoDividido = texto.split(" ")  #divide el texto en una lista usando el espacio como separador
print(textoDividido)

#Normalizacion de texto
texto2 = "Este texto tiene MAYUSCULAS y minusculas y necestio encontrar ciertas palabras"
print('mayusculas'.lower() in texto2.lower())  #normaliza a minusculas para buscar una subcadena sin importar mayusculas o minusculas
