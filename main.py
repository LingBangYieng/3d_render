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
# pd1 = (n ^ vec(0, 0, 1)).normalize()
pd1 = (n.z/abs(n.z) * (n ^ vec(n.x, n.y, 0))).normalize()
# pd1 = vec(1, -n.x/n.y, 0).normalize()
pd2 = (n ^ pd1).normalize()

def points_new(points:list[vec]) -> list[tuple]:
    res = []
    for point in points:
        # scale = 15
        # c = vec(10, 10, 10) * 10
        # N = 90
        # n = (vec(-10, -10, -10)).normalize()
        p = c + n * N
        # pd1 = vec(1, -n.x/n.y, 0).normalize()
        # pd1 = (n ^ vec(0, 0, 1)).normalize()
        pd1 = (n.z/abs(n.z) * (n ^ vec(n.x, n.y, 0))).normalize()
        pd2 = (n ^ pd1).normalize()
        a = point
        ld = (c - a).normalize()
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
    return points_new([point])[0]
    # # scale = 15
    # # c = vec(10, 10, 10) * 10
    # # N = 90
    # # n = (vec(-10, -10, -10)).normalize()
    # p = c + n * N
    # pd1 = vec(1, -n.x/n.y, 0).normalize()
    # pd2 = (n ^ pd1).normalize()
    # a = point
    # ld = (c - a).normalize()
    # interMat = mat([
    #     [ld.x, -pd1.x, -pd2.x],
    #     [ld.y, -pd1.y, -pd2.y],
    #     [ld.z, -pd1.z, -pd2.z]
    # ])
    # varVec = interMat.inv * (p - a)
    # s, t = varVec.list[-2:]
    # s *= scale
    # t *= -scale
    # return tuple(e + ss/2 for e in(s,t))


# tetra_points = [
#     vec(1, 1, 1),
#     vec(1, -1, -1),
#     vec(-1, 1, -1),
#     vec(-1, -1, 1)
# ]

# points = points_new([v * tetra_s + vec(100, 0, 0) for v in tetra_points])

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

# # camera pos
# c = vec(10, 10, 10) * 10

# # fov
# N = 5

# # plane
# n = (vec(-10, -10, -10)).normalize()
# p = c + n * N
# # pd1 = vec(-1, 0, -((n * p) -n.x)/n.z).normalize()
# pd1 = vec(1, n.x/n.y, 0).normalize()
# pd2 = (pd1 ^ n).normalize()

# # line
# a = vec(0, 50, -50)
# ld = c - a

# interMat = mat([
#     [ld.x, -pd1.x, -pd2.x],
#     [ld.y, -pd1.y, -pd2.y],
#     [ld.z, -pd1.z, -pd2.z]
# ])

# varVec = interMat.inv * (p - a)

# s, t = varVec.list[-2:]

# print(f"pd1: {pd1}")
# print(f"pd2: {pd2}")
# print(f"ld: {ld}")
# print(f"interMat: \n{interMat}")
# print(f"interMat.inv: \n{interMat.inv}")
# print(f"varVec = {varVec}")
# print(f"s  t: {s,t}")

# s *= 40
# t *= -40

# print(f"s' t': {s,t}")

c_c = vec(100, 100, 100.001)
n_c = vec(-10, -10, -10).normalize() * 5
p_c = (c_c + n_c * 90/15)  
pd1_c = vec(1, -n_c.x/n_c.y, 0).normalize() * 5
pd2_c = (n_c ^ pd1_c).normalize() * 5

a_c = vec(-sq_s,sq_s,sq_s)

ld_c = (c_c - a_c).normalize()

interMat_c = mat([
    [ld_c.x, -pd1_c.x, -pd2_c.x],
    [ld_c.y, -pd1_c.y, -pd2_c.y],
    [ld_c.z, -pd1_c.z, -pd2_c.z]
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

    # if keys[pg.K_SPACE]:
    #     c += vec(0, 0, speed)
    # if keys[pg.K_LCTRL]:
    #     c -= vec(0, 0, speed)

    # if keys[pg.K_w]:
    #     c += vec(speed, 0, 0)
    # if keys[pg.K_s]:
    #     c -= vec(speed, 0, 0)

    # if keys[pg.K_a]:
    #     c += vec(0, speed, 0)
    # if keys[pg.K_d]:
    #     c -= vec(0, speed, 0)

    dx, dy = pg.mouse.get_rel()

    n += dx/1500 * pd1
    n -= dy/1500 * pd2

    n.normalize()

    # pd1 = vec(1, -n.x/n.y, 0).normalize()
    pd1 = (n.z/abs(n.z) * (n ^ vec(n.x, n.y, 0))).normalize()
    # pd1 = (n ^ vec(0, 0, 1)).normalize()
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



    # old_point = None
    # for point in points:
    #     if old_point is None:
    #         old_point = point
    #         pg.draw.circle(screen, "white", point, 1)
    #     else:
    #         pg.draw.circle(screen, "white", point, 1)
    #         # pg.draw.line(screen, "red", point, old_point, 1)
    #         old_point = point
    # pg.draw.line(screen, "red", points[0], old_point, 1)


    # points = points_new([vec(0,0,0), vec(-sq_s,0,0), vec(-sq_s,sq_s,0), vec(0,sq_s,0),
    #                     vec(0,0,sq_s), vec(-sq_s,0,sq_s), vec(-sq_s,sq_s,sq_s), vec(0,sq_s,sq_s)])


    edges = [
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 5), (2, 6), (3, 7)
    ]

    for a, b in edges:
        pg.draw.line(screen, "white", points_p[a], points_p[b], 1)



    # points = points_new([v * tetra_s + vec(100, 0, 0) for v in tetra_points])

    # edges = [
    #     (0, 1), (0, 2), (0, 3),
    #     (1, 2), (1, 3),
    #     (2, 3)
    # ]

    # for a, b in edges:
    #     pg.draw.line(screen, "white", points[a], points[b], 1)




    c_p = point_new(c_c)
    pg.draw.circle(screen, "blue", c_p, 4)
    # pg.draw.line(screen, "blue", c_p, v000_p, 2)

    n_p = point_new((n_c  + c_c))
    pg.draw.circle(screen, "white", n_p, 4)
    pg.draw.line(screen, "white", c_p, n_p, 2)

    p_p = point_new(p_c)
    pg.draw.circle(screen, color_plane, p_p, 4)

    pd1_p = point_new(pd1_c + p_c)
    pg.draw.circle(screen, color_plane, pd1_p, 4)
    pg.draw.line(screen, color_plane, pd1_p, p_p, 2)

    pd2_p = point_new(pd2_c + p_c)
    pg.draw.circle(screen, color_plane, pd2_p, 4)
    pg.draw.line(screen, color_plane, pd2_p, p_p, 2)


    pe1_p = point_new((-3 * pd1_c + 2 * pd2_c) + p_c)
    pg.draw.circle(screen, color_plane, pe1_p, 4)

    pe2_p = point_new((3 * pd1_c + 2 * pd2_c) + p_c)
    pg.draw.circle(screen, color_plane, pe2_p, 4)

    pe3_p = point_new((3 * pd1_c + -2 * pd2_c) + p_c)
    pg.draw.circle(screen, color_plane, pe3_p, 4)

    pe4_p = point_new((-3 * pd1_c + -2 * pd2_c) + p_c)
    pg.draw.circle(screen, color_plane, pe4_p, 4)

    pg.draw.line(screen, color_plane, pe1_p, pe2_p, 2)
    pg.draw.line(screen, color_plane, pe2_p, pe3_p, 2)
    pg.draw.line(screen, color_plane, pe3_p, pe4_p, 2)
    pg.draw.line(screen, color_plane, pe4_p, pe1_p, 2)

    a_p = point_new(a_c)
    pg.draw.circle(screen, "yellow", a_p, 4)
    pg.draw.line(screen, "yellow", a_p, v000_p, 2)

    pg.draw.line(screen, "red", a_p, c_p, 2)

    ld_p = point_new(-1 * ld_c + c_c)
    pg.draw.circle(screen, "dark red", ld_p, 4)
    pg.draw.line(screen, "dark red", ld_p, c_p, 2)


    varVec_p = point_new(varVec_c)
    pg.draw.circle(screen, "olive", varVec_p, 4)
    pg.draw.line(screen, "olive", varVec_p, v000_p, 2)

    i_p = point_new((s_c * pd1_c + t_c * pd2_c) + p_c)
    pg.draw.circle(screen, "goldenrod", i_p, 4)
    pg.draw.line(screen, "goldenrod", i_p, p_p, 2)

    ix_p = point_new((s_c * pd1_c) + p_c)
    pg.draw.circle(screen, "goldenrod", ix_p, 4)
    pg.draw.line(screen, "goldenrod", ix_p, p_p, 2)

    iy_p = point_new((t_c * pd2_c) + p_c)
    pg.draw.circle(screen, "goldenrod", iy_p, 4)
    pg.draw.line(screen, "goldenrod", iy_p, p_p, 2)


    points_p = points_new([vec(0,0,0), vec(-sq_s,0,0), vec(-sq_s,sq_s,0), vec(0,sq_s,0),
                     vec(0,0,sq_s), vec(-sq_s,0,sq_s), vec(-sq_s,sq_s,sq_s), vec(0,sq_s,sq_s)])

    
    for point in points_p:
        pg.draw.circle(screen, "yellow", point, 4)


    points_st_p = []
    for point in points_c:
        ld_c = (c_c - point).normalize()

        interMat_c = mat([
            [ld_c.x, -pd1_c.x, -pd2_c.x],
            [ld_c.y, -pd1_c.y, -pd2_c.y],
            [ld_c.z, -pd1_c.z, -pd2_c.z]
        ])
        varVecpoint_c = interMat_c.inv * (p_c - point)
        points_st_p.append(varVecpoint_c.list[-2:])

    points_cube_p = []
    for point in points_st_p:
            pg.draw.circle(screen, "goldenrod", point_new((point[0] * pd1_c + point[1] * pd2_c) + p_c), 4)
            points_cube_p.append(point_new((point[0] * pd1_c + point[1] * pd2_c) + p_c))

    edges = [
    (0, 1), (1, 2), (2, 3), (3, 0),
    (4, 5), (5, 6), (6, 7), (7, 4),
    (0, 4), (1, 5), (2, 6), (3, 7)
    ]

    for a, b in edges:
        pg.draw.line(screen, "white", points_cube_p[a], points_cube_p[b], 1)

    v100_p = point_new(v100)
    v010_p = point_new(v010)
    v001_p = point_new(v001)
    v000_p = point_new(v000)

    pg.draw.circle(screen, "purple", v100_p, 4)
    pg.draw.line(screen, "purple", v000_p, v100_p, 2)

    pg.draw.circle(screen, "orange", v010_p, 4)
    pg.draw.line(screen, "orange", v000_p, v010_p, 2)

    pg.draw.circle(screen, "green", v001_p, 4)
    pg.draw.line(screen, "green", v000_p, v001_p, 2)

    pg.draw.circle(screen, "brown", v000_p, 4)

    posDir = font.render(f"pos: {c} dir: {n}", True, (255, 255, 255))
    st = font.render(f"s: {s_c:.3f} t: {t_c:.3f}", True, (255, 255, 255))

    s = font.render(f"s: {s_c:.3f}", True, (255, 255, 255))
    t = font.render(f"t: {t_c:.3f}", True, (255, 255, 255))

    if show_pos:
        screen.blit(posDir, (50, ss-50))
    if show_st:
        screen.blit(st, (50, ss-100))
        screen.blit(t, (ix_p[0] - t.get_width()/2, ix_p[1]))
        screen.blit(s, (iy_p[0] - s.get_width()/2, iy_p[1]))


    

    pg.display.update()


    clock.tick(60)

pg.quit()