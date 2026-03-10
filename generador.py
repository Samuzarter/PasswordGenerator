import random
import string

def generar_contrasena():
    letras = string.ascii_uppercase
    numeros = string.digits
    simbolos = "!@#$%"

    parte_letras = ''.join(random.sample(letras, 3))
    parte_numeros = ''.join(random.sample(numeros, 3))
    parte_simbolos = ''.join(random.sample(simbolos, 2))

    return parte_letras + parte_numeros + parte_simbolos


def generar_credenciales(cantidad):
    credenciales = []

    for i in range(1, cantidad + 1):
        usuario = f"Usuario{i}"
        contrasena = generar_contrasena()
        credenciales.append((usuario, contrasena))

    return credenciales