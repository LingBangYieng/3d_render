import numpy as np

class vec:
    ndigits_str = 3
    def __init__(self, x: float, y: float, z: float):
        self.x = x
        self.y = y
        self.z = z
        self.t = (x,y,z)
        self.list = [x, y, z]

    @property  
    def mag(self):
        return np.sqrt(self.x*self.x + self.y*self.y + self.z*self.z)

    def normalize(self):
        if self.mag == 0:
            "wrong !!!!!!!"
            # raise "cant normalize zero vector"
            return vec(0,0,0)
        return self / self.mag

    def angle(self, b) -> float:
        if isinstance(b, vec):
            if self.mag == 0 or b.mag == 0:
                raise "cant calculate angle between zero vector"
            return np.acos((self * b)/(self.mag * b.mag))
        else:
            raise "b must be a vec instance"

    def dot(self, b) -> float:
        if isinstance(b, vec):
            return (self.x * b.x + self.y * b.y + self.z * b.z)
        else:
            raise "b must be a vec instance"

    def cross(self, b):
        if isinstance(b, vec):
            return vec(self.y * b.z - self.z * b.y, self.z * b.x - self.x * b.z, self.x * b.y - self.y * b.x)
        else:
            raise "b must be a vec instance"





    def __xor__(self, other):
        if isinstance(other, vec):
            return vec(self.y * other.z - self.z * other.y, self.z * other.x - self.x * other.z, self.x * other.y - self.y * other.x)
        return "other must be a vec instance"  

    def __mul__(self, other):
        if isinstance(other, float) or isinstance(other, int):
            return vec(self.x * other, self.y * other, self.z * other)
        elif isinstance(other, vec):
            return (self.x * other.x + self.y * other.y + self.z * other.z)
        return "other must be a vec or int or flaot instance"  
        

    def __rmul__(self, other):
        if isinstance(other, float) or isinstance(other, int):
            return vec(self.x * other, self.y * other, self.z * other)
        elif isinstance(other, vec):
            return (self.x * other.x + self.y * other.y + self.z * other.z)
        
    def __add__(self, other):
        if isinstance(other, vec):
            return vec(self.x + other.x, self.y + other.y, self.z + other.z)
        else:
            raise "other must be a vec instance"
    
    def __sub__(self, other):
        if isinstance(other, vec):
            return vec(self.x - other.x, self.y - other.y, self.z - other.z)
        else:
            raise "other must be a vec instance"
    
    def __truediv__(self, other):
        return vec(self.x / other, self.y / other, self.z / other)
    
    def __str__(self):
        n = vec.ndigits_str
        return f"v({self.x:.{n}f}, {self.y:.{n}f}, {self.z:.{n}f})"










class mat:
    ndigits_str = 3
    def __init__(self, entries: list[list[float]]):
        self.entries = entries

        self.a0 = entries[0][0]
        self.a1 = entries[0][1]
        self.a2 = entries[0][2]

        self.b0 = entries[1][0]
        self.b1 = entries[1][1]
        self.b2 = entries[1][2]

        self.c0 = entries[2][0]
        self.c1 = entries[2][1]
        self.c2 = entries[2][2]

    @property
    def det(self):
        return ((self.a0 * (self.b1 * self.c2 - self.b2 * self.c1)) - (self.a1 * (self.b0 * self.c2 - self.b2*self.c0)) + (self.a2 *(self.b0 * self.c1 - self.b1 * self.c0)))

    @property
    def adj(self):
        return mat([
            [self.b1*self.c2 - self.b2*self.c1, self.a2*self.c1 - self.a1*self.c2, self.a1*self.b2 - self.a2*self.b1],
            [self.b2*self.c0 - self.b0*self.c2, self.a0*self.c2 - self.a2*self.c0, self.a2*self.b0 - self.a0*self.b2],
            [self.b0*self.c1 - self.b1*self.c0, self.a1*self.c0 - self.a0*self.c1, self.a0*self.b1 - self.a1*self.b0]
        ])
    
    @property
    def inv(self):
        det = self.det
        if det:
            return self.adj * 1/det
        else:
            raise "determinant is zero, cant build inverse"

    def __mul__(self, other):
        res = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        if isinstance(other, (float, int)):
            for i, row in enumerate(self.entries):
                for j, col in enumerate(row):
                    res[i][j] = col * other
            return mat(res)

        elif isinstance(other, vec):
            res = [0, 0, 0]
            for i, row in enumerate(self.entries):
                for j, col in enumerate(row):
                    res[i] += col * other.t[j]
            return vec(*res)
            
        elif isinstance(other, mat):
            for i in range(len(self.entries)):
                for j in range(len(other.entries[0])):
                    for k in range(len(other.entries)):
                        res[i][j] += self.entries[i][k] * other.entries[k][j]
            return mat(res)

    def __add__(self, other):
        res = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        if isinstance(other, mat):
            for i, row in enumerate(self.entries):
                for j, col in enumerate(row):
                    res[i][j] = self.entries[i][j] + other.entries[i][j]
            return mat(res)
        raise "other must be a mat instance"
        

    def __sub__(self, other):
        res = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        if isinstance(other, mat):
            for i, row in enumerate(self.entries):
                for j, col in enumerate(row):
                    res[i][j] = self.entries[i][j] - other.entries[i][j]
            return mat(res)
        raise "other must be a mat instance"
        

    def __truediv__(self, other):
        res = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        if isinstance(other, (float, int)):
            for i, row in enumerate(self.entries):
                for j, col in enumerate(row):
                    res[i][j] = col / other
            return mat(res)
            
    def __str__(self):
       return (
            f"m ({round(self.a0, self.ndigits_str)}, {round(self.a1, self.ndigits_str)}, {round(self.a2, self.ndigits_str)}\n"
            f"   {round(self.b0, self.ndigits_str)}, {round(self.b1, self.ndigits_str)}, {round(self.b2, self.ndigits_str)}\n"
            f"   {round(self.c0, self.ndigits_str)}, {round(self.c1, self.ndigits_str)}, {round(self.c2, self.ndigits_str)})"
            )