import customtkinter as ctk
from generador import generar_credenciales
from exportador import exportar_csv, exportar_txt

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def generar():
    cantidad = int(entry.get())
    formato = formato_var.get()

    credenciales = generar_credenciales(cantidad)

    if formato == "CSV":
        exportar_csv(credenciales)
        resultado.configure(text="Archivo CSV generado")
    else:
        exportar_txt(credenciales)
        resultado.configure(text="Archivo TXT generado")


app = ctk.CTk()
app.title("Generador de Credenciales - Samuel Quiroz Rincón")
app.geometry("400x300")

titulo = ctk.CTkLabel(app, text="Generador de Credenciales - Samuel Quiroz Rincón", font=("Arial", 20))
titulo.pack(pady=20)

entry = ctk.CTkEntry(app, placeholder_text="Cantidad de usuarios")
entry.pack(pady=10)

formato_var = ctk.StringVar(value="CSV")

radio_csv = ctk.CTkRadioButton(app, text="Exportar CSV", variable=formato_var, value="CSV")
radio_csv.pack()

radio_txt = ctk.CTkRadioButton(app, text="Exportar TXT", variable=formato_var, value="TXT")
radio_txt.pack()

boton = ctk.CTkButton(app, text="Generar credenciales", command=generar)
boton.pack(pady=20)

resultado = ctk.CTkLabel(app, text="")
resultado.pack()

app.mainloop()