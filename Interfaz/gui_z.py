import customtkinter as ctk
from Zonas_Afectadas import Zonas
from funciones_auxiliares import solo_numeros, solo_decimales
from tkinter import messagebox

class Crear_zona(ctk.CTkToplevel):

    def __init__(self,master,id=None):
        super().__init__(master)
        self.id_zona = id
        #---Configuracion de la interfaz---
        self.title("Nuevo centro de almacenamiento")
        self.geometry("400x600")
        self.resizable(False, False)
        self.transient(master)
        self.after(100, self.grab_set)
        

        #Agregar nombre del centro
        self.nombre_zona = ctk.StringVar()
        ctk.CTkLabel(self, text="Nombre de la zona").pack(anchor="w", padx=20, pady=(20, 0))
        self.entrada_nombre = ctk.CTkEntry(self, textvariable=self.nombre_zona)
        self.entrada_nombre.pack(fill="x", padx=20, pady=5)

        #Ingresar capacidad de despacho
        ctk.CTkLabel(self, text="Poblacion").pack(anchor="w", padx=20, pady=(10, 0))
        self.numero_poblacion = ctk.CTkEntry(
            self,
            validate="key",
            validatecommand=(self.register(solo_numeros), "%P"),
        )
        self.numero_poblacion.pack(fill="x", padx=20, pady=5)
        self.numero_poblacion.insert(0,"0")

        #centro activo o inactivo

        nombres = [p.nombre for p in self.master.prioridades.values()]
        self.var_prioridad = ctk.StringVar(value=nombres[0])
        ctk.CTkOptionMenu(self, values=nombres, variable=self.var_prioridad).pack(fill="x", padx=20, pady=5)

        #Cobertura minima
        ctk.CTkLabel(self, text="Cobertura mínima (%)").pack(anchor="w", padx=20, pady=(10, 0))
        self.entrada_min = ctk.CTkEntry(self, placeholder_text="0",
                                        validate="key",
                                        validatecommand=(self.register(solo_decimales), "%P"))
        self.entrada_min.pack(fill="x", padx=20, pady=5)

        #Inventario

        ctk.CTkLabel(self, text="Inventario").pack(anchor="w", padx=20, pady=(10, 0))
        marco = ctk.CTkScrollableFrame(self, height=30)
        marco.pack(fill="x", padx=20, pady=5)

        self.entradas_demanda = {}   # id_tipo -> campo
        for id_tipo, tipo in self.master.tipos_ayuda.items():
            fila = ctk.CTkFrame(marco, border_width=2, border_color="#8d261f", corner_radius=10)
            fila.pack(fill="x", padx=4, pady=4)
            ctk.CTkLabel(fila, text=tipo.nombre, width=110, anchor="w").pack(side="left",padx=5)
            if tipo.divisible:
                entrada = ctk.CTkEntry(fila, width=80, validate="key",
                                                    validatecommand=(self.register(solo_decimales), "%P"))
            else:
                entrada = ctk.CTkEntry(fila, width=80, validate="key",
                                    validatecommand=(self.register(solo_numeros), "%P"))
            if self.id_zona is not None:
                entrada.insert(0,str(self.master.zonas.get(self.id_zona).demanda.get(id_tipo,0)))
            else:
                entrada.insert(0, "0")
            entrada.pack(side="right",padx=10,pady=6)
            self.entradas_demanda[id_tipo] = entrada



        #Boton de guardado y edicion
        if self.id_zona is None:
            self.guardado = ctk.CTkButton(self,text="Guardado",width=80,command=self.guardar_datos)
        else:
            self.guardado = ctk.CTkButton(self,text="Guardado",width=80,command=lambda: self.editar_datos(self.id_zona))
            self.nombre_zona.set(self.master.zonas.get(self.id_zona).nombre_z)
            self.entrada_nombre.configure(state="disabled")
            self.numero_poblacion.set(self.master.zonas.get(self.id_zona).poblacion)
            self.entrada_min.insert(0, str(self.master.zonas.get(self.id_zona).min_cobertura_z * 100))
            self.var_prioridad.set(self.master.zonas.get(self.id_zona).prioridad_z)
        self.guardado.pack(anchor="w", padx=20, pady=(10, 0))

        
            
    def guardar_datos(self):
        if self.nombre_zona.get() != "" and self.numero_poblacion != "" and float(self.entrada_min.get() < 100) and self.nombre_zona.get() not in self.master.zonas:
            nombre = self.var_prioridad.get()
            id_prioridad = None
            texto = self.entrada_min.get()
            porcentaje = float(texto) if texto != "" else 0.0
            min_cobertura = porcentaje / 100
            for id_p, p in self.master.prioridades.items():
                if p.nombre == nombre:
                    id_prioridad = id_p
                    break
            nueva_zona = Zonas(self.nombre_zona.get(),int(self.numero_poblacion.get()),id_prioridad,min_cobertura)
            for id_tipo, entrada in self.entradas_demanda.items():
                        cantidad = int(entrada.get() or 0)
                        nueva_zona.editar_demandas(id_tipo, cantidad)
            self.master.guardar_zona(nueva_zona)
            self.destroy()
        else:
            if self.nombre_zona.get() == "":
                messagebox.showerror("Error", "El nombre no puede estar vacio", parent=self)
                return
            elif self.numero_poblacion.get()  == "":
                messagebox.showerror("Error", "Ingresa el numero de poblacion", parent=self)
                return
            elif self.nombre_zona.get() in self.master.zonas:
                messagebox.showerror("Error","El nombre ya existe, ingrese uno diferente")
                return
            elif float(self.entrada_min.get()) > 100:
                messagebox.showerror("Error", "La cobertura mínima debe estar entre 0 y 100.", parent=self)
                return




    def editar_datos(self,x):
        if self.nombre_zona.get() != "" and self.numero_poblacion.get() != "" and float(self.entrada_min.get()) < 100:
            self.master.zonas.get(x).nombre_z = self.nombre_zona.get()
            self.master.zonas.get(x).poblacion = int(self.numero_poblacion.get())
            texto = self.entrada_min.get()
            porcentaje = float(texto) if texto != "" else 0.0
            min_cobertura = porcentaje / 100
            self.master.zonas.get(x).min_cobertura_z = min_cobertura
            nombre = self.var_prioridad.get()
            id_prioridad = None
            for id_p, p in self.master.prioridades.items():
                if p.nombre == nombre:
                    id_prioridad = id_p
                    break
            self.master.zonas.get(x).prioridad_z = id_prioridad
            for id_tipo, entrada in self.entradas_demanda.items():
                cantidad = int(entrada.get() or 0)
                self.master.zonas.get(x).editar_demandas(id_tipo, cantidad)
            self.master.refrescar_lista_z()
            self.destroy()
        else:
            if self.nombre_zona.get() == "":
                messagebox.showerror("Error", "El nombre no puede estar vacio", parent=self)
                return
            elif self.numero_poblacion.get()  == "":
                messagebox.showerror("Error", "Ingresa el numero de poblacion", parent=self)
                return
            elif float(self.entrada_min.get()) > 100:
                            messagebox.showerror("Error", "La cobertura mínima debe estar entre 0 y 100.", parent=self)
                            return




    
