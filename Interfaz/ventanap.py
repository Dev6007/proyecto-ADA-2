import json
import customtkinter as ctk
from gui_ca import Interfaz_centros_almacenamiento
from gui_p import Crear_prioridad
from gui_ta import Crear_tipo_ayuda
from gui_z import Crear_zona
from gui_ru import Crear_ruta
from Tipo_de_ayuda import Tipo_Ayuda
from Prioridades import Prioridad
from Centros_de_Almacenamiento import Centros_Almacenamiento
from Zonas_Afectadas import Zonas
from Rutas import Ruta



class Interfaz(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("Distribucion de ayudas humanitarias")
        self.geometry("1500x800")
        self.minsize(800,500)
        self.centros = {}
        self.siguiente_id_centro = 1
        self.tipos_ayuda = {}
        self.siguiente_id_tipo = 1
        self.prioridades = {}
        self.siguiente_id_prioridad = 1
        self.zonas = {}
        self.siguiente_id_zona = 1
        #Composicion: (id_centro,id_zona) -> ruta info
        self.rutas = {}
        #---Prueba---
        #-Ayudas
        self.tipos_ayuda = {
            1: Tipo_Ayuda("Agua", True),
            2: Tipo_Ayuda("Kit de mercado", False),
            3: Tipo_Ayuda("Kit de aseo", False),
            4: Tipo_Ayuda("Kit de cocina", False),
            5: Tipo_Ayuda("Kit de descanso", False),
        }
        self.siguiente_id_tipo = 6
        #-Prioridad
        self.prioridades = {
            1: Prioridad("Crítica", 4),
            2: Prioridad("Alta", 3),
            3: Prioridad("Media", 2),
            4: Prioridad("Baja", 1),
        }
        self.siguiente_id_prioridad = 5
        #-Rutas
        self.rutas = {
        # Centro Norte (1)
        (1, 1): Ruta(2, 150),
        (1, 2): Ruta(4, 120),
        (1, 3): Ruta(6, 100),
        (1, 4): Ruta(5, 80),
        # (1, 5) no existe: no hay ruta del Norte a la Zona E

        # Centro Sur (2)
        (2, 1): Ruta(5, 100),
        (2, 2): Ruta(3, 150, True),    # bloqueada
        (2, 3): Ruta(2, 200),
        (2, 4): Ruta(6, 90),
        (2, 5): Ruta(4, 60),

        # Centro Este (3)
        (3, 1): Ruta(7, 80),
        (3, 2): Ruta(6, 70),
        (3, 3): Ruta(3, 120),
        (3, 4): Ruta(2, 150),
        (3, 5): Ruta(3, 100, True),    # bloqueada
        }
        #--Cargar datos en interfaz--#
        



        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        #Tablas
        self.centros_de_almacenamiento()
        self.tabla_tipos_ayuda()
        self.panel_prioridades()
        self.panel_zonas()
        self.cargar_datos_prueba()
        self.panel_rutas()

        #Cargar datos en interfaz
        self.refrescar_lista()
        self.refrescar_lista_ta()
        self.refrescar_lista_p()
        self.refrescar_lista_ru()


    #Funcion de test eliminar despues xD
    def cargar_datos_prueba(self):
        # Centros (nombre, capacidad de despacho, activo)
        norte = Centros_Almacenamiento("Centro Norte", 600, True)
        norte.inventario = {1: 300, 2: 100, 3: 80, 4: 60, 5: 50}

        sur = Centros_Almacenamiento("Centro Sur", 400, True)
        sur.inventario = {1: 200, 2: 80, 3: 100, 4: 40, 5: 30}

        este = Centros_Almacenamiento("Centro Este", 300, True)
        este.inventario = {1: 200, 2: 60, 3: 50, 4: 30, 5: 20}

        for centro in (norte, sur, este):
            self.centros[self.siguiente_id_centro] = centro
            self.siguiente_id_centro += 1

        # Zonas (nombre, población, id de prioridad)
        datos_zonas = [
            ("Zona A", 1200, 1, {1: 250, 2: 60, 3: 50, 4: 30, 5: 40}),
            ("Zona B",  800, 2, {1: 200, 2: 50, 3: 40, 4: 30, 5: 30}),
            ("Zona C", 1500, 1, {1: 300, 2: 80, 3: 60, 4: 40, 5: 50}),
            ("Zona D",  500, 3, {1: 150, 2: 40, 3: 30, 4: 20, 5: 20}),
            ("Zona E",  300, 4, {1: 100, 2: 30, 3: 20, 4: 10, 5: 10}),
        ]
        for nombre, poblacion, id_prioridad, demanda in datos_zonas:
            zona = Zonas(nombre, poblacion, id_prioridad)
            zona.demanda = demanda
            self.zonas[self.siguiente_id_zona] = zona
            self.siguiente_id_zona += 1

        self.refrescar_lista()
        self.refrescar_lista_z()



    def centros_de_almacenamiento(self):
        self.marco1 = ctk.CTkFrame(self,width=250, height=450, corner_radius=15)
        self.marco1.place(x=30,y=60)
        self.marco1.grid_propagate(False)
        self.marco1.grid_rowconfigure(1,weight=1)

        ctk.CTkLabel(self.marco1, text="Centros de almacenamiento",
                 font=ctk.CTkFont(size=14, weight="bold")).grid(row=0, column=0, padx=10, pady=(10, 5))
        self.lista_centros = ctk.CTkScrollableFrame(self.marco1, width=210)
        self.lista_centros.grid(row=1, column=0, sticky="ns", padx=10, pady=5)

        #Botones de agregar y eliminar centros de almacenamiento
        ctk.CTkButton(self.marco1 , text="+", width=80,
              command=self.agregar_centro).grid(row=2, column=0, pady=10)

    



    def agregar_centro(self):
        Interfaz_centros_almacenamiento(self)



    def guardar_centro(self, nuevo_centro):
        self.centros[self.siguiente_id_centro] = nuevo_centro
        self.siguiente_id_centro += 1
        self.refrescar_lista()



    def actualizar_datos(self,id,datos_nuevos):
        self.centros[id] = datos_nuevos



    def refrescar_lista(self):
        for widget in self.lista_centros.winfo_children():
            widget.destroy()
        
        for id_ca,c in self.centros.items():
            marca = "●" if c.disponibilidad_ca  else "○"

            marco_ca = ctk.CTkFrame(self.lista_centros, border_width=2,
                        border_color="#1f538d", corner_radius=10)
            marco_ca.pack(fill="x", padx=4, pady=4)
            marco_ca.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(marco_ca, text=f"{marca} {c.nombre_ca}", anchor="w",
                        font=ctk.CTkFont(size=13, weight="bold")).grid(
                row=0, column=0, sticky="ew", padx=12, pady=8)

            ctk.CTkButton(marco_ca, text="👁", width=30,
              command=lambda i=id_ca: self.ver_info(i)
              ).grid(row=0, column=1, padx=8, pady=8)

            ctk.CTkButton(marco_ca, text="✏", width=30,
                        command=lambda i=id_ca: self.editar_centro(i)
                        ).grid(row=0, column=2, padx=8, pady=8)



    def ver_info(self,x):
        ventana_info = ctk.CTkToplevel()
        ventana_info.title("Nuevo centro de almacenamiento")
        ventana_info.geometry("400x400")
        ventana_info.resizable(False, False)
        ventana_info.transient(self)
        #Informacion
        


    def editar_centro(self,x):
        Interfaz_centros_almacenamiento(self,x)

    #Tipos de ayuda

    def tabla_tipos_ayuda(self):
        self.marco_tipos = ctk.CTkFrame(self, width=250, height=225, corner_radius=15)
        self.marco_tipos.place(x=310, y=60)
        self.marco_tipos.grid_propagate(False)
        self.marco_tipos.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self.marco_tipos, text="Tipos de ayuda",
                    font=ctk.CTkFont(size=14, weight="bold")).grid(row=0, column=0, padx=10, pady=(10, 5))

        self.lista_tipos = ctk.CTkScrollableFrame(self.marco_tipos, width=210)
        self.lista_tipos.grid(row=1, column=0, sticky="ns", padx=10, pady=5)

        ctk.CTkButton(self.marco_tipos, text="+", width=80,
                      command=self.agregar_tipo).grid(row=2, column=0, pady=10)



    def refrescar_lista_ta(self):
            for widget in self.lista_tipos.winfo_children():
                widget.destroy()
    
            for i,t in self.tipos_ayuda.items():
                tarjeta = ctk.CTkFrame(self.lista_tipos, border_width=2,
                               border_color="#4f1f8d", corner_radius=10)
                tarjeta.pack(fill="x", padx=4, pady=4)
                ctk.CTkLabel(tarjeta, text=t.nombre, anchor="w",
                    font=ctk.CTkFont(size=13, weight="bold")).pack(fill="x", padx=12, pady=(8, 0))

                dv = "Divisible" if t.divisible else "Indivisible"
                ctk.CTkLabel(tarjeta, text=dv, anchor="w", text_color="gray",
                     font=ctk.CTkFont(size=11)).pack(fill="x", padx=12, pady=(0, 8))



    def agregar_tipo(self):
        Crear_tipo_ayuda(self)



    def guardar_tipo(self,nuevo_tipo):
        self.tipos_ayuda[self.siguiente_id_tipo] = nuevo_tipo
        self.siguiente_id_tipo += 1
        self.refrescar_lista_ta()

    #Lista de prioridades

    def panel_prioridades(self):
        self.marco_prioridades = ctk.CTkFrame(self, width=250, height=225, corner_radius=15)
        self.marco_prioridades.place(x=310, y=286)
        self.marco_prioridades.grid_propagate(False)
        self.marco_prioridades.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self.marco_prioridades, text="Prioridades",
                    font=ctk.CTkFont(size=14, weight="bold")).grid(row=0, column=0, padx=10, pady=(10, 5))

        self.lista_prioridades = ctk.CTkScrollableFrame(self.marco_prioridades, width=210)
        self.lista_prioridades.grid(row=1, column=0, sticky="ns", padx=10, pady=5)

        ctk.CTkButton(self.marco_prioridades, text="+", width=80,
                    command=self.agregar_prioridad).grid(row=2, column=0, pady=10)



    def agregar_prioridad(self):
        Crear_prioridad(self)

    def guardar_prioridad(self,x):
        self.prioridades[self.siguiente_id_prioridad] = x
        self.refrescar_lista_p()
        self.siguiente_id_prioridad += 1



    def refrescar_lista_p(self):
        for widget in self.lista_prioridades.winfo_children():
            widget.destroy()
        for id_p, p in self.prioridades.items():
            tarjeta = ctk.CTkFrame(self.lista_prioridades, border_width=2,
                                border_color="#1f538d", corner_radius=10)
            tarjeta.pack(fill="x", padx=4, pady=4)
            ctk.CTkLabel(tarjeta, text=p.nombre, anchor="w",
                        font=ctk.CTkFont(size=13, weight="bold")).pack(fill="x", padx=12, pady=(8, 0))
            ctk.CTkLabel(tarjeta, text=f"Peso: {p.peso}", anchor="w", text_color="gray",
                        font=ctk.CTkFont(size=11)).pack(fill="x", padx=12, pady=(0, 8))

    #Zonas afectadas

    def panel_zonas(self):
        self.marco_zonas = ctk.CTkFrame(self, width=250, height=450, corner_radius=15)
        self.marco_zonas.place(x=580, y=60)
        self.marco_zonas.grid_propagate(False)
        self.marco_zonas.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self.marco_zonas, text="Zonas afectadas",
                    font=ctk.CTkFont(size=14, weight="bold")).grid(row=0, column=0, padx=10, pady=(10, 5))

        self.lista_zonas = ctk.CTkScrollableFrame(self.marco_zonas, width=210)
        self.lista_zonas.grid(row=1, column=0, sticky="ns", padx=10, pady=5)

        ctk.CTkButton(self.marco_zonas, text="+", width=80,
                    command=self.agregar_zona).grid(row=2, column=0, pady=10)



    def agregar_zona(self):
        Crear_zona(self)
        



    def refrescar_lista_z(self):
        for widget in self.lista_zonas.winfo_children():
            widget.destroy()

        for id_z, z in self.zonas.items():
            prioridad = self.prioridades[z.prioridad_z].nombre

            marco_z = ctk.CTkFrame(self.lista_zonas, border_width=2,
                                border_color="#238d1f", corner_radius=10)
            marco_z.pack(fill="x", padx=4, pady=4)
            marco_z.grid_columnconfigure(0, weight=1)

            ctk.CTkLabel(marco_z, text=z.nombre_z, anchor="w",
                        font=ctk.CTkFont(size=13, weight="bold")).grid(
                row=0, column=0, sticky="ew", padx=12, pady=(8, 0))

            ctk.CTkLabel(marco_z, text=f"Prioridad: {prioridad}", anchor="w", text_color="gray",
                        font=ctk.CTkFont(size=11)).grid(
                row=1, column=0, sticky="ew", padx=12, pady=(0, 8))

            ctk.CTkButton(marco_z, text="👁", width=30,
                        command=lambda i=id_z: self.ver_info_z(i)
                        ).grid(row=0, column=1, rowspan=2, padx=(8, 0), pady=8)

            ctk.CTkButton(marco_z, text="✏", width=30,
                        command=lambda i=id_z: self.editar_zona(i)
                        ).grid(row=0, column=2, rowspan=2, padx=8, pady=8)



    def guardar_zona(self,x):
            self.zonas[self.siguiente_id_zona] = x
            self.refrescar_lista_p()
            self.siguiente_id_prioridad += 1
            self.refrescar_lista_z()



    def editar_zona(self,x):
        Crear_zona(self,x)



    def ver_info_z(self,x):
        pass


    #Rutas

    def panel_rutas(self):
        self.marco_rutas = ctk.CTkFrame(self,width=800, height=250,corner_radius=15)
        self.marco_rutas.place(x=30, y=530)
        titulos = ["Disponibilidad","Centro de Almacenamiento","Zona afectada","Costo","Capacidad","Editar"]
        barra = ctk.CTkFrame(self.marco_rutas, fg_color="transparent")
        barra.pack(fill="x", padx=10, pady=(10, 0))
        ctk.CTkLabel(barra, text="Rutas",
                    font=ctk.CTkFont(size=14, weight="bold")).pack(side="left")
        ctk.CTkButton(barra, text="+", width=36,
                    command=self.crear_ruta).pack(side="right")
        cabecera = ctk.CTkFrame(self.marco_rutas, fg_color="transparent")
        cabecera.pack(fill="x", padx=10, pady=(5, 5))
        for c, titulo in enumerate(titulos):
            cabecera.grid_columnconfigure(c, weight=1, uniform="rutas")
            ctk.CTkLabel(cabecera, text=titulo,
                        font=ctk.CTkFont(size=11, weight="bold")).grid(row=0, column=c,padx=(20,0), pady=2)

        self.lista_rutas = ctk.CTkScrollableFrame(self.marco_rutas)
        self.lista_rutas.pack(fill="both", expand=True, padx=10,pady=(0,10))
        for c in range(len(titulos)):
            self.lista_rutas.grid_columnconfigure(c, weight=1, uniform="rutas")



    def refrescar_lista_ru(self):
        for widget in self.lista_rutas.winfo_children():
            widget.destroy()

        for fila, (clave, r) in enumerate(self.rutas.items()):
            id_c, id_z = clave
            ctk.CTkLabel(self.lista_rutas, text="○" if r.bloqueada else "●",
             text_color="gray" if r.bloqueada else "#2fa53f"
             ).grid(row=fila, column=0, pady=3)
            ctk.CTkLabel(self.lista_rutas, text=self.centros[id_c].nombre_ca).grid(row=fila, column=1, pady=3)
            ctk.CTkLabel(self.lista_rutas, text=self.zonas[id_z].nombre_z).grid(row=fila, column=2, pady=3)
            ctk.CTkLabel(self.lista_rutas, text=str(r.costo)).grid(row=fila, column=3, pady=3)
            ctk.CTkLabel(self.lista_rutas, text=str(r.capacidad)).grid(row=fila, column=4, pady=3)

            ctk.CTkButton(self.lista_rutas, text="✏", width=30,
                        command=lambda k=clave: self.editar_ruta(k)
                        ).grid(row=fila, column=5, pady=3)



    def guardar_ruta(self,nueva_ruta,clave):
        self.rutas[clave] = nueva_ruta
        self.refrescar_lista_ru()



    def crear_ruta(self):
        Crear_ruta(self)



    def editar_ruta(self, x):
        Crear_ruta(self, x)



if __name__ == "__main__":
    app = Interfaz()
    app.mainloop()
        




