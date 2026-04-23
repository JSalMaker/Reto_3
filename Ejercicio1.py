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



    