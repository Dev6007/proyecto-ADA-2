

class Zonas:

    def __init__(self,n,p,id_p,min):
        self.nombre_z = n
        self.poblacion = p
        self.prioridad_z = id_p
        self.min_cobertura_z = min
        self.demanda = {}


    def editar_demandas(self,x,y):
        self.demanda[x] = y




    