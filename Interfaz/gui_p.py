import customtkinter as ctk
from tkinter import messagebox
from Prioridades import Prioridad

class Crear_prioridad(ctk.CTkToplevel):


    def __init__(self,master):
        super().__init__(master)
        self.title("Nueva prioridad")
        self.geometry("350x250")
        self.resizable(False, False)
        self.transient(master)
        self.after(100, self.grab_set)

        self.nombre_prioridad = ctk.StringVar()
        ctk.CTkLabel(self, text="Nombre").pack(anchor="w", padx=20, pady=(20, 0))
        ctk.CTkEntry(self, textvariable=self.nombre_prioridad,
                     placeholder_text="Ej: Crítica").pack(fill="x", padx=20, pady=5)

        ctk.CTkLabel(self, text="Peso (entero mayor que 0)").pack(anchor="w", padx=20, pady=(10, 0))
        self.entrada_peso = ctk.CTkEntry(
            self, validate="key",
            validatecommand=(self.register(self.solo_numeros), "%P"))
        self.entrada_peso.pack(fill="x", padx=20, pady=5)

        ctk.CTkButton(self, text="Guardar", command=self.guardar_datos).pack(pady=15)



    def solo_numeros(self, texto):
        return texto == "" or (texto.isascii() and texto.isdigit())



    def guardar_datos(self):
        if self.nombre_prioridad.get() != "" and self.entrada_peso.get() != "":
            nueva_prioridad = Prioridad(self.nombre_prioridad.get(),self.entrada_peso.get())
            self.master.guardar_prioridad(nueva_prioridad)
            self.destroy()
        else:
            if self.nombre_centro.get() == "":
                messagebox.showerror("Error", "El nombre no puede estar vacío.", parent=self)
                return
            if self.entrada_capacidad.get()  == "":
                messagebox.showerror("Error", "Ingresa la capacidad de despacho.", parent=self)
                return

