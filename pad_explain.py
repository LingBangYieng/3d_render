from pad import pad
from vec import vec
import pygame as pg

ss = screenSize = 750 * 1.25

pg.display.init()
pg.font.init()
screen = pg.display.set_mode((ss, ss))
clock = pg.time.Clock()
running = True
pg.event.set_grab(True)
pg.mouse.set_visible(False)
font = pg.font.SysFont("monospace", 18)

p = pad(pg_screen=screen)

controling_sim = False

origin_scale = 15
v000 = vec(0,0,0)
v100 = vec(origin_scale,0,0)
v010 = vec(0,origin_scale,0)
v001 = vec(0,0,origin_scale)

norm_scale = 5

c_main = (255,255,255)

camera = vec(100,100,100)
plane_normal = vec(-10,-10,-10).normalize()
fov_ish = 50

plane_point = camera + plane_normal * fov_ish
plane_dir_x = (plane_normal.z/abs(plane_normal.z) * (plane_normal ^ vec(plane_normal.x, plane_normal.y, 0))).normalize()
plane_dir_y = (plane_normal ^ plane_dir_x).normalize()

plane_size = 4
plane_top_right = (plane_dir_x + plane_dir_y) * plane_size
plane_top_left = (-1 * plane_dir_x + plane_dir_y) * plane_size
plane_bottom_right = (plane_dir_x - plane_dir_y) * plane_size
plane_bottom_left = (-1 * plane_dir_x - plane_dir_y) * plane_size

current_cube_vertex_index = 0

cube_scale = 20
cube_points = [vec(0,0,0), vec(-cube_scale,0,0), vec(-cube_scale,cube_scale,0), vec(0,cube_scale,0),
            vec(0,0,cube_scale), vec(-cube_scale,0,cube_scale), 
            vec(-cube_scale,cube_scale,cube_scale), vec(0,cube_scale,cube_scale)]

edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7)
    ]


while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        if event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                running = False

            if event.key == pg.K_r:
                if controling_sim:
                    camera = vec(10, 10, 10) * 10
                    plane_normal = (vec(-10, -10, -10)).normalize()
                else:
                    p.c = vec(10, 10, 10) * 10
                    p.n = (vec(-10, -10, -10)).normalize()

            if event.key == pg.K_p:
                p.n = plane_normal
                p.c = camera

            if event.key == pg.K_c:
                current_cube_vertex_index = (current_cube_vertex_index + 1) % len(cube_points)

            if event.key == pg.K_b:
                controling_sim = not controling_sim

    if controling_sim:
        camera, plane_normal, plane_dir_x, plane_dir_y = pad.default_controls_static(camera, plane_normal, plane_dir_x, plane_dir_y)
    else:
        p.default_controls()

    screen.fill("black")

    p.draw_pps(cube_points, (255,255,0), 2)
    cube_points_projected = p.pps(cube_points)
    for a, b in edges:
        if a < len(cube_points_projected) and b < len(cube_points_projected):
            if cube_points_projected[a] is not None and cube_points_projected[b] is not None:
                pg.draw.line(screen, "white", cube_points_projected[a], cube_points_projected[b], 1)

    cube_points_projected_sim = []
    plane_st = p.pps_static(cube_points, camera, plane_normal, fov_ish, 1)
    if plane_st:
        for st_tuple in plane_st:
            if st_tuple:
                plane_s, plane_t = st_tuple
                actual_point = -plane_t * plane_dir_y + plane_s * plane_dir_x + plane_point 
                cube_points_projected_sim.append(p.pp(actual_point))
                p.draw_pp(actual_point, (0,255,255), 2)

    for a, b in edges:
        if a < len(cube_points_projected_sim) and b < len(cube_points_projected_sim):
            if cube_points_projected_sim[a] is not None and cube_points_projected_sim[b] is not None:
                pg.draw.line(screen, "white", cube_points_projected_sim[a], cube_points_projected_sim[b], 1)




    p.draw_pv(v100, (255,0,0))
    p.draw_pv(v010, (0,255,0))
    p.draw_pv(v001, (0,0,255))

    plane_point = camera + plane_normal * fov_ish

    # p.draw_pv(camera, c_main)
    p.draw_pv(plane_normal * norm_scale, (255,0,255), camera)
    # p.draw_pv(plane_point, c_main)
    p.draw_pv(plane_dir_x * norm_scale, (255,0,0), plane_point)
    p.draw_pv(plane_dir_y * norm_scale, (0,255,0), plane_point)
    # p.draw_pv(plane_dir_x * norm_scale + plane_dir_y * norm_scale, c_main, plane_point)

    plane_size = 4
    plane_top_right = (plane_dir_x + plane_dir_y) * plane_size
    plane_top_left = (-1 * plane_dir_x + plane_dir_y) * plane_size
    plane_bottom_right = (plane_dir_x - plane_dir_y) * plane_size
    plane_bottom_left = (-1 * plane_dir_x - plane_dir_y) * plane_size

    p.draw_pp(plane_top_right * norm_scale + plane_point, c_main, 2)
    p.draw_pp(plane_top_left * norm_scale + plane_point, c_main, 2)
    p.draw_pp(plane_bottom_right * norm_scale + plane_point, c_main, 2)
    p.draw_pp(plane_bottom_left * norm_scale + plane_point, c_main, 2)
    p.draw_pv(plane_normal * norm_scale, (255,0,255), plane_point)


    p.draw_pv(cube_points[current_cube_vertex_index], (255,255,0))

    p.draw_pv((cube_points[current_cube_vertex_index] - camera), (255,128,0), camera)

    current_st = p.pp_static(cube_points[current_cube_vertex_index], camera, plane_normal, fov_ish, 1)
    if current_st:
        s, t = current_st
        p.draw_pv(((s * plane_dir_x  + -t * plane_dir_y) ), (255,128,0), plane_point)

        st = font.render(f"s: {s:.3f} t: {t:.3f}", True, (255, 255, 255))
        screen.blit(st, (50, ss-100))

    fps = clock.get_fps()
    fps_text = font.render(f"FPS: {fps:.1f}", True, (255, 255, 255))
    screen.blit(fps_text, (50, ss-50))

    pg.display.update()
    clock.tick(60)

pg.quit()