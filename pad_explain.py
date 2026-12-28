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

norm_scale = 15
v000 = vec(0,0,0)
v100 = vec(norm_scale,0,0)
v010 = vec(0,norm_scale,0)
v001 = vec(0,0,norm_scale)


while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        if event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                running = False

    p.default_controls()

    screen.fill("black")

    p.draw_pv(v100, (255,0,0))
    p.draw_pv(v010, (0,255,0))
    p.draw_pv(v001, (0,0,255))

    # p.draw_pv(vec(100,100,100), (255,255,255))
    p.draw_pv(vec(-10,-10,-10).normalize() * norm_scale, (255,0,255), vec(100,100,100))
    # p.draw_pv(vec(100,100,100) + vec(-10,-10,-10).normalize() * 90, (255,255,255))
    p.draw_pv((vec(-10,-10,-10).normalize().z/abs(vec(-10,-10,-10).normalize().z) * (vec(-10,-10,-10).normalize() ^ vec(vec(-10,-10,-10).normalize().x, vec(-10,-10,-10).normalize().y, 0))) * norm_scale, (255,255,255), (vec(100,100,100) + vec(-10,-10,-10).normalize() * 90))
    p.draw_pv((vec(-10,-10,-10).normalize() ^ (vec(-10,-10,-10).normalize().z/abs(vec(-10,-10,-10).normalize().z) * (vec(-10,-10,-10).normalize() ^ vec(vec(-10,-10,-10).normalize().x, vec(-10,-10,-10).normalize().y, 0))).normalize()).normalize() * norm_scale, (255,255,255), (vec(100,100,100) + vec(-10,-10,-10).normalize() * 90))


    fps = clock.get_fps()
    fps_text = font.render(f"FPS: {fps:.1f}", True, (255, 255, 255))
    screen.blit(fps_text, (50, ss-50))
    pg.display.update()
    clock.tick(60)

pg.quit()