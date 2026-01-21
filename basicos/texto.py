print('Hola "Mundo"')  #imprime texto con comillas dobles

ingles = "I'm learning Python" #comillas simples dentro de comillas dobles
multiples = ''' Hola
mundo
desde
las comillas
triples'''
print(ingles)
print(multiples)

palabra = "Python"
print(len(palabra)) #len() cuenta la cantidad de caracteres en una cadena de texto

texto = "este curso es de Fundamentos de python"
estaIncluida = "python" in texto #operador in devuelve True si la subcadena esta incluida en la cadena (es case sensitive)
noEstaIncluida = "JavaScript" not in texto #operador not in devuelve True si la subcadena no esta incluida en la cadena
print(estaIncluida)
print(noEstaIncluida)

mayusculas = texto.upper() #convierte a mayusculas
minusculas = texto.lower() #convierte a minusculas
print(mayusculas)
print(minusculas)

textoCapitalizado = texto.capitalize() #convierte la primera letra en mayuscula
print(textoCapitalizado)
textoTitulo = texto.title() #convierte la primera letra de cada palabra en mayuscula
print(textoTitulo)

espacios = "   texto con espacios   "
print(espacios)
print(espacios.strip()) #elimina espacios en blanco al inicio y al final
