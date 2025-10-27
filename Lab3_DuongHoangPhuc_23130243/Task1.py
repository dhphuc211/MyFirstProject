# Task1
import math
from abc import ABC
class Point:
    def __init__(self,x,y):
        self.__x = x
        self.__y = y

    def __add__(self,other):
        return Point(self.__x + other.getX(),self.__y + other.getY())

    def __sub__(self,other):
        return Point(self.__x - other.getX(),self.__y-other.getY())

    def __mul__(self,other):
        return Point(self.__x * other.getX(), self.__y * other.getY())

    def __truediv__(self,other):
        return Point(self.__x / other.getX(),self.__y / other.getY())

    def getX(self):
        return self.__x

    def getY(self):
        return self.__y
    def __str__(self):
        return f"Point({self.__x,self.__y})"
print('===========Point===========')
p = Point(4,3)
other = Point(2,3)

print('add = ',p.__add__(other))
print("sub = ",p.__sub__(other))
print("sub = ",p.__mul__(other))
print("sub = ",p.__truediv__(other))

class Shape(ABC):
    def __init__(self,p):
        self._p = p

    def p(self):
        pass
    def area(self):
        pass
    def distanceToO(self):
        pass
    def inside(self,p):
        pass

    def __lt__(self, other):
        return self.area()>other.area()

    def __le__(self, other):
        return self.area()>=other.area()

    def __gt__(self, other):
        return self.area()<other.area()

    def __ge__(self, other):
        return self.area()<=other.area()

class Rectangle(Shape): # Kế thừa lớp Shape
    def __init__(self,w,h,p):
        super().__init__(p)
        self.__w = w
        self.__h = h

    def p(self):
        return (self.__w+self.__h)*2

    def area(self):
        return self.__w*self.__h

    def distanceToO(self):
        return math.sqrt(self.__w**2+self.__h**2)

    def inside(self,p):
        x0, y0 = self._p
        x, y = p
        return (x>=x0 and x<=x0+self.__w) and (y>=y0 and y<=y0+self.__h)

print('===========Rectangle===========')
r = Rectangle(20,30,p = (0,0))
r1 = Rectangle(30,40,p=(0,0))

print('p = ', r.p())
print('area = ',r.area())
print('distance = ', r.distanceToO())
print('inside = ',r.inside(p = (3,2)))

print(r.__lt__(r1))
print(r.__le__(r1))
print(r.__gt__(r1))
print(r.__ge__(r1))


class Square(Shape):
    def __init__(self,side,p):
        super().__init__(p)
        self.__side = side

    def p(self):
        return 4*self.__side

    def area(self):
        return self.__side**2

    def distanceToO(self):
        return math.sqrt(self.__side**2+self.__side**2)

    def inside(self,p):
        x0, y0 = self._p
        x, y = p
        return (x>=x0 and x<=x0+self.__side) and (y>=y0 and y<=y0+self.__side)
print('===========Square===========')
s = Square(20,p = (0,0))
s1 = Square(10,p = None)

print('p = ', s.p())
print('area = ',s.area())
print('distance = ', s.distanceToO())
print('inside = ',s.inside(p = (3,4)))

print(s.__lt__(s1))
print(s.__le__(s1))
print(s.__gt__(s1))
print(s.__ge__(s1))

class Circle(Shape):
    def __init__(self,radius,p):
        super().__init__(p)
        self.__radius=radius

    def p(self):
        return 2*math.pi*self.__radius

    def area(self):
        return math.pi*self.__radius**2

    def distanceToO(self):
        return math.sqrt(self.__radius**2 + self.__radius**2)

    def inside(self,p):
        x0, y0 = self._p
        x, y = p
        return (x >= x0 and x <= x0 + self.__radius) and (y >= y0 and y <= y0 + self.__radius)
print('===========Circle===========')
c = Circle(3,p = (0,0))
c1 = Circle(4,p = None)

print("p = ",c.p())
print("area = ",c.area())
print('distance = ',c.distanceToO())
print('inside = ',c.inside(p = (3,4)))

print(c.__lt__(c1))
print(c.__le__(c1))
print(c.__gt__(c1))
print(c.__ge__(c1))


