from vec import *
import pygame as pg

ss = screenSize = 750 * 1.75


pg.display.init()
pg.font.init()
screen = pg.display.set_mode((ss, ss))
clock = pg.time.Clock()
running = True
pg.event.set_grab(True)
pg.mouse.set_visible(False)
font = pg.font.SysFont("monospace", 18)

speed = 1
sq_s = 50
tetra_s = 30

scale = 15
c = vec(10, 10, 10) * 10
N = 90
n = (vec(-10, -10, -10)).normalize()
p = c + n * N
pd1 = (n.z/abs(n.z) * (n ^ vec(n.x, n.y, 0))).normalize()
pd2 = (n ^ pd1).normalize()

print(pd1)

def points_new(points:list[vec]) -> list[tuple]:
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
        res.append(tuple(e + ss/2 for e in(s,t)))
    return res

def point_new(point:vec) -> tuple:
    res = points_new([point])
    if res:
        return res[0]




v_scale = 15

n_p = point_new(vec(-10, -10, -10))

v100 = vec(1,0,0) * v_scale
v010 = vec(0,1,0) * v_scale
v001 = vec(0,0,1) * v_scale
v000 = vec(0,0,0) * v_scale


v100_p = point_new(v100)
v010_p = point_new(v010)
v001_p = point_new(v001)
v000_p = point_new(v000)


text = font.render(f"pos: {c}\ndir: {n}", True, (255, 255, 255))

c_c = vec(100, 100, 100.001)
n_c = vec(-10, -10, -10).normalize() * 5
p_c = (c_c + n_c * 90/15)  
pd1_c = vec(1, -n_c.x/n_c.y, 0).normalize() * 5
pd2_c = (n_c ^ pd1_c).normalize() * 5

a_c = vec(0,sq_s,0)

ld_cc = (c_c - a_c).normalize()
sv_cc = ((p_c+pd2_c*2)-c_c).normalize()

interMat_c = mat([
    [ld_cc.x, -pd1_c.x, -pd2_c.x],
    [ld_cc.y, -pd1_c.y, -pd2_c.y],
    [ld_cc.z, -pd1_c.z, -pd2_c.z]
])

varVec_c = interMat_c.inv * (p_c - a_c)

s_c, t_c = varVec_c.list[-2:]

show_st = False
show_pos = False

points_c = [vec(0,0,0), vec(-sq_s,0,0), vec(-sq_s,sq_s,0), vec(0,sq_s,0),
                    vec(0,0,sq_s), vec(-sq_s,0,sq_s), vec(-sq_s,sq_s,sq_s), vec(0,sq_s,sq_s)]

points_p = points_new(points_c)

points_st_p = []
for point in points_c:
    ld_c = (c_c - point).normalize()
    sv_c = ((p_c+pd1_c)-c_c).normalize()
    if   ((a_c-c_c) * n_c) < (sv_c * n_c):
        # skip point
        continue
    interMat_c = mat([
        [ld_c.x, -pd1_c.x, -pd2_c.x],
        [ld_c.y, -pd1_c.y, -pd2_c.y],
        [ld_c.z, -pd1_c.z, -pd2_c.z]
    ])
    varVecpoint_c = interMat_c.inv * (p_c - point)
    points_st_p.append(varVecpoint_c.list[-2:])

color_back = "dark grey"
color_plane = "black"

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        if event.type == pg.KEYDOWN:
            if event.key == pg.K_t:
                show_st = not show_st

            if event.key == pg.K_p:
                show_pos = not show_pos

            if event.key == pg.K_r:
                c = vec(10, 10, 10) * 10
                n = (vec(-10, -10, -10)).normalize()

    screen.fill(color_back)

    keys = pg.key.get_pressed()
    dx, dy = pg.mouse.get_rel()

    n += dx/1500 * pd1
    n -= dy/1500 * pd2

    n.normalize()

    pd1 = (n.z/abs(n.z) * (n ^ vec(n.x, n.y, 0))).normalize()
    pd2 = (n ^ pd1).normalize()

    if keys[pg.K_ESCAPE]:
        running = False



    if keys[pg.K_w]:
        c += n
    if keys[pg.K_s]:
        c -= n
    if keys[pg.K_a]:
        c -= pd1
    if keys[pg.K_d]:
        c += pd1
    if keys[pg.K_SPACE]:
        c += pd2
    if keys[pg.K_LCTRL]:
        c -= pd2


    # Calculate points every frame
    c_p = point_new(c_c)
    n_p = point_new(n_c + c_c)
    p_p = point_new(p_c)

    pd1_p = point_new(pd1_c + p_c)
    pd2_p = point_new(pd2_c + p_c)

    pe1_p = point_new((-3 * pd1_c + 2 * pd2_c) + p_c)
    pe2_p = point_new((3 * pd1_c + 2 * pd2_c) + p_c)
    pe3_p = point_new((3 * pd1_c - 2 * pd2_c) + p_c)
    pe4_p = point_new((-3 * pd1_c - 2 * pd2_c) + p_c)

    a_p = point_new(a_c)
    ld_p = point_new(-1 * ld_cc + c_c)

    sv_p = point_new(sv_cc + c_c)

    i_p = point_new((s_c * pd1_c + t_c * pd2_c) + p_c)
    ix_p = point_new(s_c * pd1_c + p_c)
    iy_p = point_new(t_c * pd2_c + p_c)

    v100_p = point_new(v100)
    v010_p = point_new(v010)
    v001_p = point_new(v001)
    v000_p = point_new(v000)


    # Draw points and lines only if their variables are not None

    if c_p is not None:
        pg.draw.circle(screen, "blue", c_p, 4)

    if n_p is not None:
        pg.draw.circle(screen, "white", n_p, 4)

    if c_p is not None and n_p is not None:
        pg.draw.line(screen, "white", c_p, n_p, 2)

    if p_p is not None:
        pg.draw.circle(screen, color_plane, p_p, 4)

    if pd1_p is not None:
        pg.draw.circle(screen, color_plane, pd1_p, 4)

    if pd1_p is not None and p_p is not None:
        pg.draw.line(screen, color_plane, pd1_p, p_p, 2)

    if pd2_p is not None:
        pg.draw.circle(screen, color_plane, pd2_p, 4)

    if pd2_p is not None and p_p is not None:
        pg.draw.line(screen, color_plane, pd2_p, p_p, 2)

    if pe1_p is not None:
        pg.draw.circle(screen, color_plane, pe1_p, 4)

    if pe2_p is not None:
        pg.draw.circle(screen, color_plane, pe2_p, 4)

    if pe3_p is not None:
        pg.draw.circle(screen, color_plane, pe3_p, 4)

    if pe4_p is not None:
        pg.draw.circle(screen, color_plane, pe4_p, 4)

    if pe1_p is not None and pe2_p is not None:
        pg.draw.line(screen, color_plane, pe1_p, pe2_p, 2)

    if pe2_p is not None and pe3_p is not None:
        pg.draw.line(screen, color_plane, pe2_p, pe3_p, 2)

    if pe3_p is not None and pe4_p is not None:
        pg.draw.line(screen, color_plane, pe3_p, pe4_p, 2)

    if pe4_p is not None and pe1_p is not None:
        pg.draw.line(screen, color_plane, pe4_p, pe1_p, 2)

    if a_p is not None:
        pg.draw.circle(screen, "yellow", a_p, 4)

    if a_p is not None and v000_p is not None:
        pg.draw.line(screen, "yellow", a_p, v000_p, 2)

    if a_p is not None and c_p is not None:
        pg.draw.line(screen, "red", a_p, c_p, 2)

    if ld_p is not None:
        pg.draw.circle(screen, "dark red", ld_p, 4)

    if ld_p is not None and c_p is not None:
        pg.draw.line(screen, "dark red", ld_p, c_p, 2)

    if sv_p is not None and c_p is not None:
        pg.draw.line(screen, "black", sv_p, c_p, 2)

    if sv_p is not None:
        pg.draw.circle(screen, "black", sv_p, 4)

    if i_p is not None:
        pg.draw.circle(screen, "goldenrod", i_p, 4)

    if i_p is not None and p_p is not None:
        pg.draw.line(screen, "goldenrod", i_p, p_p, 2)

    if ix_p is not None:
        pg.draw.circle(screen, "goldenrod", ix_p, 4)

    if ix_p is not None and p_p is not None:
        pg.draw.line(screen, "goldenrod", ix_p, p_p, 2)

    if iy_p is not None:
        pg.draw.circle(screen, "goldenrod", iy_p, 4)

    if iy_p is not None and p_p is not None:
        pg.draw.line(screen, "goldenrod", iy_p, p_p, 2)


    # Cube points
    points_p = points_new([
        vec(0,0,0), vec(-sq_s,0,0),
        vec(-sq_s,sq_s,0), vec(0,sq_s,0),
        vec(0,0,sq_s), vec(-sq_s,0,sq_s),
        vec(-sq_s,sq_s,sq_s), vec(0,sq_s,sq_s)
    ])

    if points_p is not None:
        for point in points_p:
            if point is not None:
                pg.draw.circle(screen, "yellow", point, 4)


    # Cube projection
    points_st_p = []

    for point in points_c:
        if point is None:
            continue

        ld_c = (c_c - point).normalize()

        interMat_c = mat([
            [ld_c.x, -pd1_c.x, -pd2_c.x],
            [ld_c.y, -pd1_c.y, -pd2_c.y],
            [ld_c.z, -pd1_c.z, -pd2_c.z]
        ])

        varVecpoint_c = interMat_c.inv * (p_c - point)

        if   ((a_c-c_c) * n_c) < (sv_c * n_c):
            # skip point
            continue

        if varVecpoint_c is not None:
            points_st_p.append(varVecpoint_c.list[-2:])


    points_cube_p = []

    for point in points_st_p:
        if point is not None:
            cube_point = point_new(
                (point[0] * pd1_c + point[1] * pd2_c) + p_c
            )

            points_cube_p.append(cube_point)

            if cube_point is not None:
                pg.draw.circle(screen, "goldenrod", cube_point, 4)


    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7)
    ]

    for a, b in edges:
        if a < len(points_cube_p) and b < len(points_cube_p):
            if points_cube_p[a] is not None and points_cube_p[b] is not None:
                pg.draw.line(screen, "white", points_cube_p[a], points_cube_p[b], 1)


    # Basis vectors
    if v100_p is not None:
        pg.draw.circle(screen, "purple", v100_p, 4)

    if v000_p is not None and v100_p is not None:
        pg.draw.line(screen, "purple", v000_p, v100_p, 2)

    if v010_p is not None:
        pg.draw.circle(screen, "orange", v010_p, 4)

    if v000_p is not None and v010_p is not None:
        pg.draw.line(screen, "orange", v000_p, v010_p, 2)

    if v001_p is not None:
        pg.draw.circle(screen, "green", v001_p, 4)

    if v000_p is not None and v001_p is not None:
        pg.draw.line(screen, "green", v000_p, v001_p, 2)

    if v000_p is not None:
        pg.draw.circle(screen, "brown", v000_p, 4)

    posDir = font.render(f"pos: {c} dir: {n}", True, (255, 255, 255))
    st = font.render(f"s: {s_c:.3f} t: {t_c:.3f}", True, (255, 255, 255))

    s = font.render(f"s: {s_c:.3f}", True, (255, 255, 255))
    t = font.render(f"t: {t_c:.3f}", True, (255, 255, 255))

    if show_pos:
        screen.blit(posDir, (50, ss-50))
    if show_st:
        screen.blit(st, (50, ss-100))
        if ix_p and iy_p:
            screen.blit(t, (ix_p[0] - t.get_width()/2, ix_p[1]))
            screen.blit(s, (iy_p[0] - s.get_width()/2, iy_p[1]))


    

    pg.display.update()


    clock.tick(60)

pg.quit()