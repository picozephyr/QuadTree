import numpy as np
import matplotlib.pyplot as plt
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
class Rectangle:
    def __init__(self, x, y, w, h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
    def contains(self, point):
        return (self.x - self.w <= point.x <= self.x + self.w) and (self.y - self.h <= point.y <= self.y + self.h)
class QuadTree:
    def __init__(self, boundary, capacity):
        self.boundary = boundary
        self.capacity = capacity
        self.is_divided = False
        self.points = []
    def insert(self, point):
        if self.boundary.contains(point) == False:
            return False
        if self.is_divided == False:
            self.points.append(point)
            if len(self.points) >= self.capacity:
                self.subdivide()
            return True
        if self.is_divided:
            if self.NW.insert(point) == True:
                return True
            if self.NE.insert(point) == True:
                return True
            if self.SE.insert(point) == True:
                return True
            if self.SW.insert(point) == True:
                return True
        return False
    def subdivide(self):
        self.is_divided = True
        half_w = self.boundary.w/2
        half_h = self.boundary.h/2
        x = self.boundary.x
        y = self.boundary.y
        nw = Rectangle(x - half_w, y + half_h, half_w, half_h)
        ne = Rectangle(x + half_w, y + half_h, half_w, half_h)
        se = Rectangle(x + half_w, y - half_h, half_w, half_h)
        sw = Rectangle(x - half_w, y - half_h, half_w, half_h)
        self.NW = QuadTree(nw, self.capacity)
        self.NE = QuadTree(ne, self.capacity)
        self.SE = QuadTree(se, self.capacity)
        self.SW = QuadTree(sw, self.capacity)
        for i in self.points:
            self.NW.insert(i) or self.NE.insert(i) or self.SE.insert(i) or self.SW.insert(i)
        self.points = []
    

def draw_quadtree(qt):
    rect = qt.boundary
    x = rect.x - rect.w
    y = rect.y - rect.h
    w = rect.w * 2
    h = rect.h * 2
    
    xs = [x, x + w, x + w, x, x]
    ys = [y, y, y + h, y + h, y]
    plt.plot(xs, ys, 'k-')  

    
    if qt.is_divided:
        draw_quadtree(qt.NW)
        draw_quadtree(qt.NE)
        draw_quadtree(qt.SE)
        draw_quadtree(qt.SW)


boundary = Rectangle(0, 0, 100, 100)
qt = QuadTree(boundary, 5)
points = []

for i in range(100):
    x, y = np.random.uniform(-100,100), np.random.uniform(-100,100)
    for j in range(50):
        points.append(Point(x + np.random.uniform(-5,5), y + np.random.uniform(-5,5)))
for p in points:
    qt.insert(p)

plt.figure(figsize=(8, 8))
draw_quadtree(qt)
plt.xlim(-120, 120)
plt.ylim(-120, 120)
plt.gca().set_aspect('equal')
plt.show()