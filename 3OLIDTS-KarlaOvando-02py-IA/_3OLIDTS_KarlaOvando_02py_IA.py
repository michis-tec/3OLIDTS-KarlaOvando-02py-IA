import tkinter as tk

ventana = tk.Tk()
ventana.title("practica 2 python") 
ventana.geometry("350x200")
ventana.resizable(False, False)  # Ventana no redimensionable
ventana.configure(padx=20, pady=20)  # Espaciado interno

# Configurar fuente
fuente = ("Arial", 10)

# Etiqueta "Nombre:"
lbNombre = tk.Label(ventana, text="Nombre:", font=fuente)
lbNombre.place(x=20, y=20)

# Campo de texto con valor predeterminado
tbNombre = tk.Entry(ventana, font=fuente)
tbNombre.insert(0, "Michelle Ovando")
tbNombre.place(x=100, y=20, width=200)

# Botones con tamaño uniforme
btnAceptar = tk.Button(ventana, text="Aceptar", font=fuente, width=10)
btnCancelar = tk.Button(ventana, text="Cancelar", font=fuente, width=10)

# Posicionar botones centrados horizontalmente
btnAceptar.place(x=70, y=70)
btnCancelar.place(x=180, y=70)

ventana.mainloop()