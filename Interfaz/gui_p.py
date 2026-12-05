import customtkinter as ctk
from tkinter import messagebox
from Prioridades import Prioridad
from funciones_auxiliares import solo_numeros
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
            validatecommand=(self.register(solo_numeros), "%P"))
        self.entrada_peso.pack(fill="x", padx=20, pady=5)

        ctk.CTkButton(self, text="Guardar", command=self.guardar_datos).pack(pady=15)



    def guardar_datos(self):
        if self.nombre_prioridad.get() != "" and self.entrada_peso.get() != "" and self.nombre_prioridad.get() not in self.master.prioridades:
            nueva_prioridad = Prioridad(self.nombre_prioridad.get(),self.entrada_peso.get())
            self.master.guardar_prioridad(nueva_prioridad)
            self.destroy()
        else:
            if self.nombre_prioridad.get() == "":
                messagebox.showerror("Error", "El nombre no puede estar vacío.", parent=self)
                return
            elif self.entrada_peso.get()  == "":
                messagebox.showerror("Error", "Ingrese el peso de la prioridad", parent=self)
                return
            elif self.nombre_prioridad.get()  in self.master.prioridades:
                messagebox.showerror("Error", "El nombre ya existe, ingrese otro", parent=self)
                return

