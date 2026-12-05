import json
import customtkinter as ctk
from Centros_de_Almacenamiento import Centros_Almacenamiento
from tkinter import messagebox
from funciones_auxiliares import solo_numeros, solo_decimales


class Interfaz_centros_almacenamiento(ctk.CTkToplevel):
    
   def __init__(self,master,id=None):
      super().__init__(master)
      self.id_centro = id
      #---Configuracion de la interfaz---
      self.title("Nuevo centro de almacenamiento")
      self.geometry("400x600")
      self.resizable(False, False)
      self.transient(master)
      self.after(100, self.grab_set)
      

      #Agregar nombre del centro
      self.nombre_centro = ctk.StringVar()
      ctk.CTkLabel(self, text="Nombre del centro").pack(anchor="w", padx=20, pady=(20, 0))
      self.entrada_nombre = ctk.CTkEntry(self, textvariable=self.nombre_centro,
                                          placeholder_text="Ej: Centro Norte")
      self.entrada_nombre.pack(fill="x", padx=20, pady=5)

      #Ingresar capacidad de despacho
      ctk.CTkLabel(self, text="Capacidad maxima de despacho").pack(anchor="w", padx=20, pady=(10, 0))
      self.entrada_capacidad = ctk.CTkEntry(
         self,
         validate="key",
         validatecommand=(self.register(solo_numeros), "%P"),
      )
      self.entrada_capacidad.pack(fill="x", padx=20, pady=5)
      self.entrada_capacidad.insert(0,"0")

      #centro activo o inactivo

      self.estado = ctk.BooleanVar(value=False)
      self.switch = ctk.CTkSwitch(self,text="Centro activo",variable=self.estado)
      self.switch.pack(anchor="w", padx=20, pady=15)

      #Inventario
      ctk.CTkLabel(self, text="Inventario").pack(anchor="w", padx=20, pady=(10, 0))
      marco = ctk.CTkScrollableFrame(self, height=30)
      marco.pack(fill="x", padx=20, pady=5)

      self.entradas_inventario = {}   # id_tipo -> campo
      for id_tipo, tipo in self.master.tipos_ayuda.items():
         fila = ctk.CTkFrame(marco, border_width=2, border_color="#1f8d68", corner_radius=10)
         fila.pack(fill="x", padx=4, pady=4)
         ctk.CTkLabel(fila, text=tipo.nombre, width=110, anchor="w").pack(side="left",padx=5)
         if tipo.divisible:
            entrada = ctk.CTkEntry(fila, width=80, validate="key",
                                          validatecommand=(self.register(solo_decimales), "%P"))
         else:
            entrada = ctk.CTkEntry(fila, width=80, validate="key",
                              validatecommand=(self.register(solo_numeros), "%P"))
      
         if self.id_centro is not None:
            entrada.insert(0,str(self.master.centros.get(self.id_centro).inventario.get(id_tipo, 0)))
         else:
            entrada.insert(0, "0")
         entrada.pack(side="right",padx=10,pady=6)
         self.entradas_inventario[id_tipo] = entrada

   
      #Boton de guardado
      if id is None:
         self.guardado = ctk.CTkButton(self,text="Guardado",width=80,command=self.guardar_datos)
      else:
         self.guardado = ctk.CTkButton(self,text="Guardado",width=80,command=self.editar_datos)
         self.nombre_centro.set(self.master.centros.get(self.id_centro).nombre_ca)
         self.entrada_nombre.configure(state="disabled")
         self.entrada_capacidad.set(self.master.centros.get(self.id_centro).capacidad_ca)
         self.estado.set(self.master.centros.get(self.id_centro).disponibilidad_ca)
      self.guardado.pack(anchor="w", padx=20, pady=(10, 0))
   
           

   def guardar_datos(self):
      if self.nombre_centro.get() != "" and self.entrada_capacidad.get() != "" and self.nombre_centro.get() not in self.master.centros: 
         nuevo_centro = Centros_Almacenamiento(self.nombre_centro.get(),int(self.entrada_capacidad.get()),self.estado.get())
         for id_tipo, entrada in self.entradas_inventario.items():
            cantidad = int(entrada.get() or 0) or float(entrada.get() or 0.0)
            nuevo_centro.editar_inventario(id_tipo, cantidad)
         self.master.guardar_centro(nuevo_centro)
         self.destroy()
      else:
         if self.nombre_centro.get() == "":
            messagebox.showerror("Error", "El nombre no puede estar vacío.", parent=self)
            return
         if self.entrada_capacidad.get()  == "":
            messagebox.showerror("Error", "Ingresa la capacidad de despacho.", parent=self)
            return
         if self.nombre_centro.get() in self.master.centros:
            messagebox.showerror("Error","El nombre ya existe, ingrese uno diferente")
         



   def editar_datos(self):
      if self.nombre_centro.get() != "" and self.entrada_capacidad.get() != "": 
         self.master.centros.get(self.id_centro).nombre_ca = self.nombre_centro.get()
         self.master.centros.get(self.id_centro).capacidad_ca = int(self.entrada_capacidad.get())
         self.master.centros.get(self.id_centro).disponibilidad_ca = self.estado.get()
         for id_tipo, entrada in self.entradas_inventario.items():
               if self.master.tipos_ayuda.get(id_tipo).divisible:
                  cantidad = float(entrada.get() or 0.0)
               else:
                  cantidad = int(entrada.get() or 0)
               self.master.centros.get(self.id_centro).editar_inventario(id_tipo, cantidad)
         self.master.refrescar_lista()
         self.destroy()
      else:
         if self.nombre_centro.get() == "":
            messagebox.showerror("Error", "El nombre no puede estar vacío.", parent=self)
            return
         if self.entrada_capacidad.get()  == "":
            messagebox.showerror("Error", "Ingresa la capacidad de despacho.", parent=self)
            return

    
        



        



