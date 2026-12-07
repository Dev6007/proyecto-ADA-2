import json
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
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
from optimizador import resolver_escenario
from funciones_auxiliares import formatear_resultado
from validacion import validar
from pathlib import Path
from tkinter import filedialog, messagebox

class Interfaz(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.title("Distribucion de ayudas humanitarias")
        self.geometry("1560x850")
        self.minsize(800,500)
        self.centros = {}
        self.tipos_ayuda = {}
        self.prioridades = {}
        self.zonas = {}
        #Composicion: (id_centro,id_zona) -> ruta info
        self.rutas = {}
        self.resultado = {}
        #---Prueba---
        #-Ayudas
        
        #-Prioridad
        
        #-Rutas
        
        #--Cargar datos en interfaz--#
        
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        #Tablas
        self.centros_de_almacenamiento()
        self.tabla_tipos_ayuda()
        self.panel_prioridades()
        self.panel_zonas()
        self.panel_rutas()
        self.panel_resultado()

        #Cargar datos en interfaz
        cargar_archivo_json = ctk.CTkButton(self,text="Cargar archivo JSON",width=250,height=30,
                                                 command=self.cargar_json,corner_radius=15,font=ctk.CTkFont(size=14, weight="bold"))
        cargar_archivo_json.place(x=425,y=20)
        self.refrescar_lista()
        self.refrescar_lista_ta()
        self.refrescar_lista_p()
        self.refrescar_lista_ru()
        #Resolver escenario
        resolver = ctk.CTkButton(self,text="Ejecutar programa",width=250,height=50,
                                 command=self.resolver,corner_radius=15,font=ctk.CTkFont(size=14, weight="bold"))
        resolver.place(x=425,y=785)


    
    def centros_de_almacenamiento(self):
        self.marco1 = ctk.CTkFrame(self,width=250, height=450, corner_radius=15)
        self.marco1.place(x=150,y=60)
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
        self.centros[nuevo_centro.nombre_ca] = nuevo_centro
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
        centro = self.centros[x] 
        ventana_info = ctk.CTkToplevel()
        ventana_info.title("Nuevo centro de almacenamiento")
        ventana_info.geometry("400x400")
        ventana_info.resizable(False, False)
        ventana_info.transient(self)
        #Informacion
        ventana_info.after(100, ventana_info.grab_set)
        ctk.CTkLabel(ventana_info, text=centro.nombre_ca,
                    font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(20, 10))

        estado = "Activo" if centro.disponibilidad_ca else "Inactivo"
        ctk.CTkLabel(ventana_info, text=f"Estado: {estado}", anchor="w").pack(fill="x", padx=20)
        ctk.CTkLabel(ventana_info, text=f"Capacidad de despacho: {centro.capacidad_ca}",
                    anchor="w").pack(fill="x", padx=20, pady=(0, 10))

        ctk.CTkLabel(ventana_info, text="Inventario",
                    font=ctk.CTkFont(size=13, weight="bold"), anchor="w").pack(fill="x", padx=20)

        lista = ctk.CTkScrollableFrame(ventana_info, height=180)
        lista.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        for tipo, cantidad in centro.inventario.items():
            fila = ctk.CTkFrame(lista, border_width=1, border_color="#1f538d", corner_radius=8)
            fila.pack(fill="x", pady=3)
            ctk.CTkLabel(fila, text=tipo, anchor="w").pack(side="left", padx=10, pady=5)
            ctk.CTkLabel(fila, text=str(cantidad)).pack(side="right", padx=10, pady=5)
        


    def editar_centro(self,x):
        Interfaz_centros_almacenamiento(self,x)

    #Tipos de ayuda

    def tabla_tipos_ayuda(self):
        self.marco_tipos = ctk.CTkFrame(self, width=250, height=225, corner_radius=15)
        self.marco_tipos.place(x=700, y=60)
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
        self.tipos_ayuda[nuevo_tipo.nombre] = nuevo_tipo
        self.refrescar_lista_ta()

    #Lista de prioridades

    def panel_prioridades(self):
        self.marco_prioridades = ctk.CTkFrame(self, width=250, height=225, corner_radius=15)
        self.marco_prioridades.place(x=700, y=286)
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
        self.prioridades[x.nombre] = x
        self.refrescar_lista_p()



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
        self.marco_zonas.place(x=425, y=60)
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
        zona = self.zonas[x]              # x es la llave (el nombre de la zona)
        prioridad = self.prioridades[zona.prioridad_z]

        ventana_info = ctk.CTkToplevel(self)
        ventana_info.title("Información de la zona")
        ventana_info.geometry("400x400")
        ventana_info.resizable(False, False)
        ventana_info.transient(self)
        ventana_info.after(100, ventana_info.grab_set)

        ctk.CTkLabel(ventana_info, text=zona.nombre_z,
                    font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(20, 10))

        ctk.CTkLabel(ventana_info, text=f"Población afectada: {zona.poblacion}",
                    anchor="w").pack(fill="x", padx=20)
        ctk.CTkLabel(ventana_info, text=f"Prioridad: {prioridad.nombre} (peso {prioridad.peso})",
                    anchor="w").pack(fill="x", padx=20, pady=(0, 10))

        ctk.CTkLabel(ventana_info, text=f"Cobertura mínima: {zona.min_cobertura_z * 100:g}%",
             anchor="w").pack(fill="x", padx=20)

        ctk.CTkLabel(ventana_info, text="Demanda",
                    font=ctk.CTkFont(size=13, weight="bold"), anchor="w").pack(fill="x", padx=20)

        lista = ctk.CTkScrollableFrame(ventana_info, height=180)
        lista.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        for tipo, cantidad in zona.demanda.items():
            fila = ctk.CTkFrame(lista, border_width=1, border_color="#238d1f", corner_radius=8)
            fila.pack(fill="x", pady=3)
            ctk.CTkLabel(fila, text=tipo, anchor="w").pack(side="left", padx=10, pady=5)
            ctk.CTkLabel(fila, text=str(cantidad)).pack(side="right", padx=10, pady=5)


    #Rutas

    def panel_rutas(self):
        self.marco_rutas = ctk.CTkFrame(self,width=800, height=250,corner_radius=15)
        self.marco_rutas.place(x=150, y=530)
        self.marco_rutas.propagate(False)
        titulos = ["Disponibilidad","Centro de Almacenamiento","Zona afectada","Costo","Capacidad","Editar"]
        anchos = [100, 180, 110, 70, 90, 60] 
        barra = ctk.CTkFrame(self.marco_rutas, fg_color="transparent")
        barra.pack(fill="x", padx=10, pady=(10, 0))
        ctk.CTkLabel(barra, text="Rutas",
                    font=ctk.CTkFont(size=14, weight="bold")).pack(side="left")
        ctk.CTkButton(barra, text="+", width=36,
                    command=self.crear_ruta).pack(side="right")
        cabecera = ctk.CTkFrame(self.marco_rutas, fg_color="transparent")
        cabecera.pack(fill="x", padx=10, pady=(5, 5))
        for c, titulo in enumerate(titulos):
            cabecera.grid_columnconfigure(c, weight=anchos[c])
            ctk.CTkLabel(cabecera, text=titulo,
                        font=ctk.CTkFont(size=11, weight="bold")).grid(row=0, column=c, pady=2)

        self.lista_rutas = ctk.CTkScrollableFrame(self.marco_rutas)
        self.lista_rutas.pack(fill="both", expand=True, padx=10,pady=(0,10))
        for c in range(len(titulos)):
            self.lista_rutas.grid_columnconfigure(c, weight=anchos[c])



    def refrescar_lista_ru(self):
        for widget in self.lista_rutas.winfo_children():
            widget.destroy()

        for fila, (clave, r) in enumerate(self.rutas.items()):
            id_c, id_z = clave
            ctk.CTkLabel(self.lista_rutas, text="●" if r.activa else "○",
             text_color="#2fa53f" if r.activa else "gray"
             ).grid(row=fila, column=0, pady=3)
            ctk.CTkLabel(self.lista_rutas, text=self.centros.get(id_c).nombre_ca).grid(row=fila, column=1, pady=3)
            ctk.CTkLabel(self.lista_rutas, text=self.zonas.get(id_z).nombre_z).grid(row=fila, column=2, pady=3)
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

    #Resolucion del problema

    def construir_escenario(self):
        ayudas = [{"nombre": t.nombre, "indivisible": not t.divisible}
                for t in self.tipos_ayuda.values()]

        prioridades = {p.nombre: p.peso for p in self.prioridades.values()}

        centros = []
        for c in self.centros.values():
            centros.append({
                "nombre": c.nombre_ca,
                "activo": c.disponibilidad_ca,
                "capacidad": c.capacidad_ca,
                "inventario": {self.tipos_ayuda[i].nombre: q
                            for i, q in c.inventario.items()},
            })

        zonas = []
        for z in self.zonas.values():
            zonas.append({
                "nombre": z.nombre_z,
                "poblacion": z.poblacion,
                "min_cobertura": z.min_cobertura_z,
                "prioridad": self.prioridades[z.prioridad_z].nombre,
                "demanda": {self.tipos_ayuda[i].nombre: q
                            for i, q in z.demanda.items()},
            })

        rutas = []
        for (id_c, id_z), r in self.rutas.items():
            rutas.append({
                "centro": self.centros[id_c].nombre_ca,
                "zona": self.zonas[id_z].nombre_z,
                "costo": r.costo,
                "capacidad": r.capacidad,
                "disponible": not r.activa,
            })

        return {"ayudas": ayudas, "prioridades": prioridades,
                "centros": centros, "zonas": zonas, "rutas": rutas}



    def resolver(self):
        # 1 Nada que resolver
        if not self.centros or not self.zonas or not self.tipos_ayuda:
            messagebox.showwarning("Faltan datos",
                "Necesitas al menos un tipo de ayuda, un centro y una zona.")
            return

        # 2 Escenario invalido o el solver no arranco
        try:
            resultado = resolver_escenario(self.construir_escenario())
        except ValueError as e:
            messagebox.showerror("Datos inválidos", str(e))
            return
        except RuntimeError as e:
            messagebox.showerror("Error del solver", str(e))
            return

        # 3 El solver corrio pero no encontró solucio
        estado = resultado["estado_solucion"]
        if estado not in ("Optimal", "Feasible"):
            messagebox.showerror("Sin solución",
                f"El solver no encontró una solución (estado: {estado}).\n"
                "Revisa la cobertura mínima de las zonas, el presupuesto y las rutas bloqueadas.")
            return

        self.mostrar_resultado(resultado)
    


    def panel_resultado(self):
        self.marco_resultado = ctk.CTkFrame(self,width=450,height=780,corner_radius=15)
        self.marco_resultado.place(x=960,y=60)
        self.marco_resultado.grid_propagate(False)
        titulo = ctk.CTkLabel(self.marco_resultado,text="Resultado",font=ctk.CTkFont(size=20, weight="bold")).grid(padx=(180,200),pady=15)
        self.resultado_mostrar = ctk.CTkTextbox(self.marco_resultado,wrap="word",
                      font=ctk.CTkFont(size=13, weight="bold"),width=400,height=700)
        self.resultado_mostrar.grid(padx=(0,25))
        self.resultado_mostrar.configure(state="disabled")
        


    def mostrar_resultado(self,resultado):
        self.resultado_mostrar.configure(state="normal")   # habilitarla, porque deshabilitada no deja borrar
        self.resultado_mostrar.delete("1.0", "end")        # desde el inicio hasta el final
        self.resultado_mostrar.insert("end",formatear_resultado(resultado))
        self.resultado_mostrar.configure(state="disabled")



    #------CARGAR ARCHIVO JSON-----------
    def cargar_json(self):
        carpeta = Path(__file__).resolve().parent.parent / "archivos_json"
        ruta = filedialog.askopenfilename(
            initialdir=carpeta,
            title="Selecciona el escenario",
            filetypes=[("Archivos JSON", "*.json")])
        if not ruta:
            return
        try:
            with open(ruta, encoding="utf-8") as f:
                datos = json.load(f)
            errores = validar(datos)
        except (OSError, json.JSONDecodeError, KeyError, TypeError) as e:
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{e}")
            return
        if errores:
            messagebox.showerror("Datos inválidos", "\n".join(errores))
            return
        self.aplicar_escenario(datos)



    def revisar_estructura(d):
        errores = []
        for seccion in ("ayudas", "prioridades", "centros", "zonas", "rutas"):
            if seccion not in d:
                errores.append(f"Falta la sección '{seccion}'.")
        return errores



    def aplicar_escenario(self, d):
        tipos = {a["nombre"]: Tipo_Ayuda(a["nombre"], not a.get("indivisible", True))
                for a in d["ayudas"]}

        prioridades = {nombre: Prioridad(nombre, int(peso))
                    for nombre, peso in d["prioridades"].items()}

        centros = {}
        for c in d["centros"]:
            centro = Centros_Almacenamiento(c["nombre"], c["capacidad"], c.get("activo", True))
            centro.inventario = dict(c["inventario"])           # ya viene por nombre de ayuda
            centros[c["nombre"]] = centro

        zonas = {}
        for z in d["zonas"]:
            zona = Zonas(z["nombre"], z["poblacion"], z["prioridad"], z.get("min_cobertura", 0.0))  # prioridad por nombre
            zona.demanda = dict(z["demanda"])
            zonas[z["nombre"]] = zona

        rutas = {(r["centro"], r["zona"]): Ruta(r["costo"], r["capacidad"],
                                                not r.get("disponible", True))
                for r in d["rutas"]}

        self.tipos_ayuda = tipos
        self.prioridades = prioridades
        self.centros = centros
        self.zonas = zonas
        self.rutas = rutas

        self.refrescar_lista()
        self.refrescar_lista_ta()
        self.refrescar_lista_p()
        self.refrescar_lista_z()
        self.refrescar_lista_ru()


    

if __name__ == "__main__":
    app = Interfaz()
    app.mainloop()
    print()
        




