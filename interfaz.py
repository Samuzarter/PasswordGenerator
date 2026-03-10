import tkinter as tk
from generador import generar_credenciales
from exportador import exportar_csv, exportar_txt

def generar():
    cantidad = int(entry.get())
    formato = formato_var.get()

    credenciales = generar_credenciales(cantidad)

    if formato == "CSV":
        exportar_csv(credenciales)
        resultado.config(text="Archivo CSV generado")
    else:
        exportar_txt(credenciales)
        resultado.config(text="Archivo TXT generado")


def iniciar_interfaz():
    global entry, resultado, formato_var

    ventana = tk.Tk()
    ventana.title("Generador de Credenciales")

    tk.Label(ventana, text="Cantidad de usuarios").pack()

    entry = tk.Entry(ventana)
    entry.pack()

    formato_var = tk.StringVar(value="CSV")

    tk.Radiobutton(ventana, text="CSV", variable=formato_var, value="CSV").pack()
    tk.Radiobutton(ventana, text="TXT", variable=formato_var, value="TXT").pack()

    tk.Button(ventana, text="Generar credenciales", command=generar).pack()

    resultado = tk.Label(ventana, text="")
    resultado.pack()

    ventana.mainloop()