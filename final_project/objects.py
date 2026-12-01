import numpy as np
from ray import Ray

class Sphere:
    #how a sphere is defined
    def __init__(self, center, radius, color, material, emission=None):
        self.center = np.array(center, dtype=float)
        self.radius = radius
        self.color = np.array(color, dtype=float)
        self.material = material

        if emission is None:
            emission = [0.0, 0.0, 0.0]

        self.emission = np.array(emission, dtype=float)


    #how many rays actually hit the sphere
    def intersect(self, ray):
        #caluclation of C 
        C = self.center - ray.origin

        #calculate A
        theta = ray.direction
        theta = ray.direction / np.linalg.norm(ray.direction)
        A = np.dot(theta, C)
        B_square = np.dot(C,C) - A**2

        if B_square > self.radius ** 2:
            return None

        t_offset = np.sqrt(self.radius**2 - B_square)

        t1 = A - t_offset
        t2 = A + t_offset

        if t1 > 0:
            return t1
        elif t2 > 0:
            return t2
        else:
            return None

        
    #find normal is needed for materials later
    def normal_at(self, point):
        P = point
        C = self.center
        N = P - C
        N = N/np.linalg.norm(N)

        return N


class Triangle:
    def __init__(self, v0, v1, v2, color, material, emission=None):
        self.v0 = np.array(v0, dtype=float)
        self.v1 = np.array(v1, dtype=float)
        self.v2 = np.array(v2, dtype=float)

        self.color = np.array(color, dtype=float)
        self.material = material

        if emission is None:
            emission = [0.0, 0.0, 0.0]
        self.emission = np.array(emission, dtype=float)


    def intersect(self, ray):
        C1 = self.v1 - self.v0
        C2 = self.v2 - self.v0
        C3 = ray.origin - self.v0

        R1 = np.cross(ray.direction, C2)
        R2 = np.cross(C3, C1)

        Cs = np.dot(C1, R1)
        
        if abs(Cs) < 1e-8:
            return None

        t = np.dot(C2, R2) / Cs
        u = np.dot(C3, R1) / Cs
        v = np.dot(ray.direction, R2) / Cs

        if u < 0 or v < 0 or u + v > 1 or t <= 1e-4:
            return None

        return t

    def normal_at(self, point):
        N = np.cross(self.v1 - self.v0, self.v2 - self.v0)
        N = N / np.linalg.norm(N)
        return N