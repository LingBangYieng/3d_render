from vec import *
import pygame as pg

# projection along direction

class pad:
    def __init__(self, pg_screen: pg.Surface, scale:float = 15, start_pos: vec = vec(100, 100, 100),
                start_dir: vec = (vec(-100, -100, -100)).normalize(), dist_plane: float = 90,
                vec_point_size: float = 4, vec_legnth_width: int = 1):

        self.pg_screen = pg_screen
        self.scale = scale
        self.vec_point_size = vec_point_size
        self.vec_legnth_width = vec_legnth_width

        self.c = start_pos
        self.N = dist_plane
        self.n = start_dir
        self.p = self.c + self.n * self.N
        self.pd1 = (self.n.z/abs(self.n.z) * (self.n ^ vec(self.n.x, self.n.y, 0))).normalize()
        self.pd2 = (self.n ^ self.pd1).normalize()

    def default_controls(self) -> None:
        speed_mult = 1
        keys = pg.key.get_pressed()
        dx, dy = pg.mouse.get_rel()
    
        self.n += dx/1500 * self.pd1
        self.n -= dy/1500 * self.pd2
    
        self.n.normalize()
    
        self.pd1 = (self.n.z/abs(self.n.z) * (self.n ^ vec(self.n.x, self.n.y, 0))).normalize()
        self.pd2 = (self.n ^ self.pd1).normalize()
    
        if keys[pg.K_ESCAPE]:
            running = False

        if keys[pg.K_LSHIFT]:
            speed_mult = 2
    
        if keys[pg.K_w]:
            self.c += self.n * speed_mult
        if keys[pg.K_s]:
            self.c -= self.n * speed_mult
        if keys[pg.K_a]:
            self.c -= self.pd1 * speed_mult
        if keys[pg.K_d]:
            self.c += self.pd1 * speed_mult
        if keys[pg.K_SPACE]:
            self.c += self.pd2 * speed_mult
        if keys[pg.K_LCTRL]:
            self.c -= self.pd2 * speed_mult

        speed_mult = 1

    def pps(self, points:list[vec]) -> list[tuple]:
        res = []
        for point in points:
            p = self.c + self.n * self.N
            self.pd1 = (self.n.z/abs(self.n.z) * (self.n ^ vec(self.n.x, self.n.y, 0))).normalize()
            self.pd2 = (self.n ^ self.pd1).normalize()
            a = point
            ld = (self.c-a).normalize()
            s = ((p+self.pd1)-self.c).normalize()
            if   ((a-self.c) * self.n) < (s * self.n):
                # skip point
                res.append(None)
                continue
            interMat = mat([
                [ld.x, -self.pd1.x, -self.pd2.x],
                [ld.y, -self.pd1.y, -self.pd2.y],
                [ld.z, -self.pd1.z, -self.pd2.z]
            ])
            varVec = interMat.inv * (p - a)
            s, t = varVec.list[-2:]
            s *= self.scale
            t *= -self.scale
            w, h = self.pg_screen.get_size()
            res.append((s + w/2, t + h/2))
        return res

    def pp(self, point:vec) -> tuple:
        res = self.pps([point])
        if res:
            return res[0]

    def draw_pp(self, point: vec, color: tuple = (255,0,0), radius: float = 4) -> None:
        pdp = self.pp(point)   
        if pdp: 
            pg.draw.circle(self.pg_screen, color, pdp, radius)

    # def draw_pv(self, vec: vec, color: tuple = (0,255,0), offset: vec = vec(0,0,0)):
    #     x = self.n ^ vec
    #     a, b, c = self.pp(x.normalize()), self.pp(-1 * x.normalize()), self.pp(vec - vec.normalize())
    #     if a and b and c:
    #         pg.draw.polygon(self.pg_screen, color, [a, b, c])
    #     a, b = self.pp(vec), self.pp(offset)
    #     if a and b:
    #         pg.draw.line(self.pg_screen, color, a, b, self.vec_legnth_width)

    def draw_pv(self, vec: vec, color: tuple = (0,255,0), offset: vec = vec(0,0,0)):
        x = self.n ^ vec
        no_tip = vec - vec.normalize()
        a, b, c = self.pp(x.normalize() / 6 + no_tip + offset), self.pp(-1 * x.normalize() / 6 + no_tip + offset), self.pp(vec + offset)
        if a and b and c:
            pg.draw.polygon(self.pg_screen, color, [a, b, c], 0)
        a, b = self.pp(vec + offset), self.pp(offset)
        if a and b:
            pg.draw.line(self.pg_screen, color, a, b, self.vec_legnth_width)

    def draw_pps(self, points: list[vec], color: tuple = (255,0,0), radius: float = 4) -> None:
        for point in points:
            pdp = self.pp(point)   
            if pdp: 
                pg.draw.circle(self.pg_screen, color, pdp, radius)

    def get_points_obj(self, filename: str = "monke.obj", position: vec = vec(0,0,0)) -> list[vec]:
        res = []
        with open(f"objs/{filename}", "r") as f:
            for line in f:
                if line.startswith("v "):
                    vertex = line.replace("v ", "")
                    vertex = tuple(map(float, vertex.split()))
                    vertex = vec(vertex[0], vertex[1], vertex[2]) * self.scale + position
                    res.append(vertex)
        return res

    def get_faces_obj(self, filename: str = "monke.obj") -> list[tuple[int, ...]]:
        res = []
        with open(f"objs/{filename}", "r") as f:
            for line in f:
                if line.startswith("f "):
                    face = line.replace("f ", "").split()
                    ress = []
                    for vertex in face:
                        ress.append(int(vertex.split("/")[0]) - 1)
                    res.append(ress)
        return res

    def draw_p_obj(self, filename: str = "monke.obj", position: vec = vec(0,0,0), color: tuple = (255, 255, 255), width: int = 1):
        points = self.get_points_obj(filename, position)
        faces = self.get_faces_obj(filename)

        ppoints = self.pps(points)

        for point in ppoints:
            if point:
                pg.draw.circle(self.pg_screen, "light blue", point, 2)

        for face in faces:
            for i in range(len(face)):
                a = ppoints[face[i]]
                b = ppoints[face[(i + 1) % len(face)]]
                if a and b:
                    pg.draw.line(self.pg_screen, color, a, b, width)

    @staticmethod
    def pps_static( points:list[vec], c:vec, n:vec, N:float, scale:float) -> list[tuple]:
        res = []
        for point in points:
            p = c + n * N
            pd1 = (n.z/abs(n.z) * (n ^ vec(n.x, n.y, 0))).normalize()
            pd2 = (n ^ pd1).normalize()
            a = point
            ld = (c-a).normalize()
            s = ((p+pd1)-c).normalize()
            if   ((a-c) * n) < (s * n):
                # skip point
                res.append(None)
                continue
            interMat = mat([
                [ld.x, -pd1.x, -pd2.x],
                [ld.y, -pd1.y, -pd2.y],
                [ld.z, -pd1.z, -pd2.z]
            ])
            varVec = interMat.inv * (p - a)
            s, t = varVec.list[-2:]
            s *= scale
            t *= -scale
            res.append((s, t))
        return res

    @staticmethod
    def pp_static(point:vec, c:vec, n:vec, N:float, scale:float) -> tuple:
        res = pad.pps_static([point],c,n,N,scale)
        if res:
            return res[0]

    @staticmethod
    def default_controls_static(c:vec, n:vec, pd1:vec, pd2:vec) -> tuple:
        speed_mult = 1
        keys = pg.key.get_pressed()
        dx, dy = pg.mouse.get_rel()
    
        n += dx/1500 * pd1
        n -= dy/1500 * pd2
    
        n.normalize()
    
        pd1 = (n.z/abs(n.z) * (n ^ vec(n.x, n.y, 0))).normalize()
        pd2 = (n ^ pd1).normalize()
    
        if keys[pg.K_ESCAPE]:
            running = False

        if keys[pg.K_LSHIFT]:
            speed_mult = 2
    
        if keys[pg.K_w]:
            c += n * speed_mult
        if keys[pg.K_s]:
            c -= n * speed_mult
        if keys[pg.K_a]:
            c -= pd1 * speed_mult
        if keys[pg.K_d]:
            c += pd1 * speed_mult
        if keys[pg.K_SPACE]:
            c += pd2 * speed_mult
        if keys[pg.K_LCTRL]:
            c -= pd2 * speed_mult

        speed_mult = 1

        return (c, n, pd1, pd2)
            
        

        