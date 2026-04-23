class MenuItem:
    def __init__(self, nombre:str, precio:int):
        self.nombre = nombre
        self.precio = precio 
    def CalcularTotal(self, cantidad = 0):
        return self.precio * cantidad

class Bebida(MenuItem):
    def __init__(self, nombre:str, precio:int, marca:str, tamaño:str):
        super().__init__(nombre, precio)
        self.marca = marca
        self.tamaño = tamaño 
        
class Aperitivo(MenuItem):
    def __init__(self, nombre:str, precio:int, porcion = 1):
        super().__init__(nombre, precio)
        self.porcion = porcion

class PlatoPrincipal(MenuItem):
    def __init__(self, nombre:str, precio:int, Proteina:str, Granos:str, Vegetales:str):
        super().__init__(nombre, precio)
        self.Proteina = Proteina
        self.Granos = Granos
        self.vegetales = Vegetales


class Orden:
    def __init__(self):
        self.items = []
    
    def AgregarOrden(self, item):
        self.items.append(item)
        
    def Calcular_Plata(self):
        total = sum(item.precio for item in self.items)
        
        if total > 50000:
            total *= 0.90
        
        return total 

    def resivo(self):
        print("    Recibo Restaurante    ")
        for item in self.items:
            print(f"{item.nombre} = {item.precio}")
        print(self.Calcular_Plata())

#Bebidas
Coca_cola_s = Bebida("Coca-cola", 2500, "Coca-Cola", "350ml")
Coca_cola_m = Bebida("Coca-cola", 4500, "Coca-Cola", "750ml")
Coca_cola_l = Bebida("Coca-cola", 8000, "Coca-Cola", "1500ml")
Pepsi_s = Bebida("Pepsi", 2000, "Postobon", "350ml")
Pepsi_m = Bebida("Pepsi", 4000, "Postobon", "750ml")  
Pepsi_l = Bebida("Pepsi", 6000, "Postobon", "1500ml")
Colombiana_m = Bebida("Colombiana", 4000, "Postobon", "750ml")
Condor_l = Bebida("Kola condor", 5000, "Gaseosas Condor", "2l")

#Aperitivos
chicha = Aperitivo("Chicharron", 6000, 6)
platanito = Aperitivo("Platanos asados", 5500, 4)
cebolla = Aperitivo("Aros de cebolla", 10000, 8)

#Plato fuerte
Pollo_arroz = PlatoPrincipal("Pollo ahumado con arroz", 16000, "Pollo",
                             "Arroz", "Brocoli")
Pollo_Lente = PlatoPrincipal("Pollo con lentejas", 19000, "Pollo",
                             "Lentejas", "Pepino con tomate")
Pollo_frijo = PlatoPrincipal("Pollo con especialidad de la casa", 25000, "Pollo",
                             "Frijoles con carne", "Coliflor ahumado")
Carne_arroz = PlatoPrincipal("Carne asada con arroz", 16000, "Carne",
                             "Arroz", "Brocoli")
Carne_Lente = PlatoPrincipal("Carnecon lentejas", 19000, "Carne",
                             "Lentejas", "Pepino con tomate")
Carne_frijo = PlatoPrincipal("Carne con especialidad de la casa", 25000, "Carne",
                             "Frijoles picantes", "Coliflor ahumado")
conejo = PlatoPrincipal("Especialidad de la casa", 40000, "Conejo",
                        "Frijoles picantes con carne", "Coliflor y brocoli")

mi_orden = Orden()
mi_orden.AgregarOrden(Carne_arroz)
mi_orden.AgregarOrden(Condor_l)
mi_orden.AgregarOrden(Coca_cola_l)
mi_orden.AgregarOrden(chicha)

mi_orden.resivo()
