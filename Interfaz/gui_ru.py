import customtkinter as ctk
from Rutas import Ruta
from tkinter import messagebox
from funciones_auxiliares import solo_numeros

class Crear_ruta(ctk.CTkToplevel):

    def __init__(self,master,id=None):
        super().__init__(master)
        self.id_ruta = id
        if id is not None:
            ruta = master.rutas[id]
            id_c, id_z = id

        self.title("Editar ruta")
        self.geometry("350x360")
        self.resizable(False, False)
        self.transient(master)
        self.after(100, self.grab_set)
        if self.id_ruta is not None:
            ctk.CTkLabel(self, text=f"{master.centros[id_c].nombre_ca}  →  {master.zonas[id_z].nombre_z}",
                     font=ctk.CTkFont(size=14, weight="bold")).pack(pady=(20, 10))
        else:
            centros_lista = [c.nombre_ca for c in self.master.centros.values()]
            self.var_centros = ctk.StringVar(value=centros_lista[0])
            ctk.CTkOptionMenu(self, values=centros_lista, variable=self.var_centros).pack(fill="x", padx=20, pady=5)

            zonas_lista = [z.nombre_z for z in self.master.zonas.values()]
            self.var_zonas = ctk.StringVar(value=zonas_lista[0])
            ctk.CTkOptionMenu(self, values=zonas_lista, variable=self.var_zonas).pack(fill="x", padx=20, pady=5)

        ctk.CTkLabel(self, text="Costo de transporte").pack(anchor="w", padx=20)
        self.entrada_costo = ctk.CTkEntry(self, validate="key",
                                          validatecommand=(self.register(solo_numeros), "%P"))
        self.entrada_costo.pack(fill="x", padx=20, pady=5)

        ctk.CTkLabel(self, text="Capacidad máxima de transporte").pack(anchor="w", padx=20, pady=(10, 0))
        self.entrada_capacidad = ctk.CTkEntry(self, validate="key",
                                              validatecommand=(self.register(solo_numeros), "%P"))
        self.entrada_capacidad.pack(fill="x", padx=20, pady=5)

        self.var_disponible = ctk.BooleanVar(value=False)
        ctk.CTkSwitch(self, text="Ruta disponible",
                    variable=self.var_disponible).pack(anchor="w", padx=20, pady=15)


        if id is not None:
            self.entrada_costo.insert(0, str(ruta.costo))
            self.entrada_capacidad.insert(0, str(ruta.capacidad))
            self.var_disponible.set(ruta.activa)
            ctk.CTkButton(self, text="Guardar", command=self.editar_datos).pack(pady=20)
        else:
            ctk.CTkButton(self, text="Guardar", command=self.guardar_datos).pack(pady=20)



    def guardar_datos(self):
        if self.entrada_costo.get() != "" and self.entrada_capacidad.get() != "":
            nueva_ruta = Ruta(self.entrada_costo.get(),self.entrada_capacidad.get(),self.var_disponible.get())
            id_centro = None
            id_zona = None

            for id_c, c in self.master.centros.items():
                if c.nombre_ca == self.var_centros.get():
                    id_centro = id_c
                    break

            for id_z, z in self.master.zonas.items():
                if z.nombre_z == self.var_zonas.get():
                    id_zona = id_z
                    break
            clave = (id_centro, id_zona)
            self.master.guardar_ruta(nueva_ruta,clave)
            self.destroy()




    def editar_datos(self):
        costo = self.entrada_costo.get()
        capacidad = self.entrada_capacidad.get()
        if costo == "" or capacidad == "":
            messagebox.showerror("Error", "Completa el costo y la capacidad.", parent=self)
            return

        ruta = self.master.rutas[self.id_ruta]
        ruta.costo = int(costo)
        ruta.capacidad = int(capacidad)
        self.master.refrescar_lista_ru()
        self.destroy()