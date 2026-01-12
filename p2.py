import math
class C:
    def __init__(self, x,y):
        self.x_co = x
        self.y_co = y
        self.kwadrat = 0
        self.kwadrat_ab = 0

    def quadrant(self, x,y):
        if x > 0 and y > 0:
            self.kwadrat = 1
            return self.kwadrat
        elif x < 0 and y < 0:
            self.kwadrat = 2
            return self.kwadrat
        elif x < 0 and y < 0:
            self.kwadrat = 3
            return self.kwadrat
        elif x > 0 and y < 0:
            self.kwadrat = 4
            return self.kwadrat
        elif x == 0 or y == 0:
            self.kwadrat= 0
            return self.kwadrat


    def m1(self):
        return C.quadrant(self, self.x_co, self.y_co)
    
    def m2(self, a ,b):
        quadrant_ab = C.quadrant(self,a,b)
        if quadrant_ab == self.m1():
            return True 
        else:
            return False
               
    def  m3(self, a, b):
        lenght = abs(a-self.x_co)
        height = abs(self.y_co-b)
        distance = math.sqrt(math.pow(lenght, 2) + math.pow(height,2 ))
        if distance > 5:
            return True
        else:
            return False        
p = C(2,3)
print(p.m1())
print(p.m2(7,4))
print(p.m2(-3,-1))
print(p.m3(8,5))
print(p.m3(4,7))
p1 = C(0,5)
print(p.m1())
print(p1.m2(4,7))
print(p1.m2(-7,0))
    
        