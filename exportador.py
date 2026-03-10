import csv

def exportar_csv(credenciales):
    with open("credenciales.csv", "w", newline="") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(["Usuario", "Contraseña"])
        writer.writerows(credenciales)

def exportar_txt(credenciales):
    with open("credenciales.txt", "w") as archivo:
        for usuario, contrasena in credenciales:
            archivo.write(f"{usuario}: {contrasena}\n")