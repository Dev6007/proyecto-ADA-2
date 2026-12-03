import customtkinter as ctk
from Tipo_de_ayuda import Tipo_Ayuda
from tkinter import messagebox

class Crear_tipo_ayuda(ctk.CTkToplevel):

    def __init__(self,master):
        super().__init__(master)
        self.title("Nuevo tipo de ayuda")
        self.geometry("400x350")
        self.resizable(False, False)
        self.transient(master)
        self.after(100, self.grab_set)

        self.nombre_tipo = ctk.StringVar()
        ctk.CTkLabel(self, text="Tipo de ayuda").pack(anchor="w", padx=20, pady=(20, 0))
        self.entrada_nombre = ctk.CTkEntry(self, textvariable=self.nombre_tipo)
        self.entrada_nombre.pack(fill="x", padx=20, pady=5)

        self.divisible = ctk.BooleanVar(value=False)
        self.switch = ctk.CTkSwitch(self,text="Divisible",variable=self.divisible)
        self.switch.pack(anchor="w", padx=20, pady=15)
        self.guardado = ctk.CTkButton(self,text="Guardar",width=80,
                                      command=lambda:self.guardar_datos(self.entrada_nombre,self.divisible))
        self.guardado.pack(anchor="w",pady=(15, 0))




    def guardar_datos(self,x,y):
            if x != "": 
               nuevo_tipo = Tipo_Ayuda(x.get(),y.get())
               self.master.guardar_tipo(nuevo_tipo)
               self.destroy()
            else:
                messagebox.showerror("Error", "El nombre no puede estar vacío.", parent=self)
                return

