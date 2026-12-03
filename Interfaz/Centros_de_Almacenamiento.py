



class Centros_Almacenamiento:

    def __init__(self,nombre,capacidad,disponibilidad=False):
        self.nombre_ca = nombre
        self.capacidad_ca = capacidad
        self.disponibilidad_ca = disponibilidad
        self.inventario = {}

    def editar_inventario(self,x,y):
        self.inventario[x] = y




    
