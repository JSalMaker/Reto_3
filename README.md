# Clase Programacion Orientada a Objetos: Reto_3

El reto 3 consto de dos ejercicios prácticos los cuales constaban de la utilización de clases y el manejo de herencias dentro de las mismas, el primer ejercicio fue, un ejercicios geométrico diseñado para enseñarnos el manejo de clases y herencias dentro del problema,
El profesor quería que nosotros fuéramos capaces de diseñar un programa el cual definiera la clase puntos y líneas para saber su longitud, pendiente y si éramos capaces de crear un rectángulo por medio de la unión de los puntos dados, el código a continuación:

	class Point:
    	def __init__(self, x:float, y:float):
        	self.x = x
        	self.y = y
        
	class Line:
    	def __init__(self, start: Point, end: Point):
        	self.start = start
        	self.end = end
        	self.length = self.compute_length()
        	self.slope = self.compute_slope()
    
    	def compute_length(self):
        	return (((self.end.x - self.start.x)**2 + (self.end.y - self.start.y)**2)**(1/2))
    
    	def compute_slope(self):
        	dx = self.end.x - self.start.x
        	dy = self.end.y - self.start.y
        	if dx == 0:
            	return 90.0
        	m = dy / dx
        	return m
    
    	def compute_horizontal_cross(self):
        	if self.start.y == self.end.y:
            	return self.start.x if self.start.y == 0 else None
        	else:
            	return self.start.x - self.start.y * (self.end.x - self.start.x) / (self.end.y - self.start.y)

    	def compute_vertical_cross(self):
        	if self.start.x == self.end.x:
            	return self.start.y if self.start.x == 0 else None
        	else:
            	return self.start.y - self.start.x * (self.end.y - self.start.y) / (self.end.x - self.start.x)

    	def discretize_line(self, n:int):
        	if n < 2:
            	self.puntos = [self.start] if n == 1 else []
            	return self.puntos
        	self.puntos = []
        	for i in range(n):
            	t = i / (n - 1)
            	x = self.start.x + t * (self.end.x - self.start.x)
            	y = self.start.y + t * (self.end.y - self.start.y)
            	self.puntos.append(Point(x, y))
        	return self.puntos

	class Rectangle:
    	def __init__(self, l1:Line, l2:Line, l3:Line, l4:Line):
        	self.lines = [l1, l2, l3, l4]
        
	punto1 = Point(1,1)
	punto2 = Point(1,5)
	punto3 = Point(5,5)
	punto4 = Point(5,1)

	linea_izquier = Line(punto1, punto2)
	linea_arriba = Line(punto2, punto3)
	linea_derecha = Line(punto3, punto4)
	linea_abajo = Line(punto4, punto1)

	rectangulo = Rectangle(linea_izquier, linea_arriba, linea_derecha, linea_abajo)
 	print(linea_abajo.length)
 	print(rectangulo)
 	print(linea_arriba.slope)
 	print(len(rectangulo.lines))


El segundo ejercicio, fue un ejercicio aun de herencias y de clases que trataba de recrear un menú de restaurante el cual debía tener sus respectivos precios, bebidas, aperitivos y platos fuertes, donde la herencia se vería reflejada en el de una clase padre
La cual seria "menuitem" la cual heredera a las demás nombre y precio, el código a continuación:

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

