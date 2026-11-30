import tkinter as tk
from tkinter import ttk

ventana = tk.Tk()
ventana. title("Tabla de estudiantes")
columnas = ("nombre","programa") # Identificadores de columnas
tabla = ttk. Treeview(ventana, columns=columnas, show="headings", height=5)
"""
La vista de árbol (o lista jerárquica) es un elemento gráfico 
que presenta información de modo jerárquico
"""
tabla.heading("nombre", text="Nombre") # Encabezado visible le va a colocar "Nombre" en la columna que tenga "nombre"
tabla.heading("programa", text="Programa")
tabla.insert("", "end", values=("Ana", "ADSO")) # Primera fila
#"" va a ubicar al nivel de la raiz del arbol, "end" al final del ultimo elemento agregado
tabla.insert("", "end", values=("Luis", "Programación")) # Segunda fila
tabla.pack(fill="both", expand=True, padx=12, pady=12)
ventana.mainloop()