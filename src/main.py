import tkinter as tk 
from tkinter import messagebox 
from directorio import inicializar_csv, guardar_persona


ventana = None
entrda_nombre = None
entrda_numero = None
etiqueta_estado = None 

def limpiar_campos():
    entrda_nombre.delete(0, tk.END)
    entrda_numero.delete(0, tk.END)
    etiqueta_estado.config(text="")
    entrda_nombre.focus()

def agregar_persona():
    print("Entrar a la funcion agregar personas")
    nombre=entrda_nombre.get()
    numero=entrda_numero.get()
    print(nombre, numero)

    if not nombre or not numero:
        messagebox.showwarning("Eror", "debes llenar ambos campos")
    
    if guardar_persona(nombre, numero):
        etiqueta_estado.config(text=f"agregado: {nombre}")
        entrda_nombre.delete(0, tk.END)
        entrda_numero.delete(0, tk.END)
        ventana.after(5000, lambda:etiqueta_estado.config(text=""))

    else:
        messagebox.showerror("Error", "No se pudo guardar")



def construir_interfaz():
    global ventana, entrda_nombre, entrda_numero, etiqueta_estado
    ventana = tk.Tk()
    ventana.title("directorio")

    etiqueta_estado = tk.Label(ventana,  text="")
    etiqueta_estado.pack()

    etiqueta_nombre = tk.Label(ventana, text="nombre:")
    etiqueta_nombre.pack()
    entrda_nombre = tk.Entry(ventana)
    entrda_nombre.pack()


    etiqueta_numero = tk.Label(ventana, text="numero:")
    etiqueta_numero.pack()
    entrda_numero = tk.Entry(ventana)
    entrda_numero.pack()

    boton_agregar = tk.Button(ventana, text="agregar persona", command=agregar_persona)
    boton_agregar.pack()

    boton_limpiar = tk.Button(ventana, text="limpiar", command=limpiar_campos)
    boton_limpiar.pack()


def main(): 
    inicializar_csv()
    construir_interfaz()
    ventana.mainloop()




if __name__ == "__main__":
    main()