## ==============================================================================
## 全局魔女星芒点击涟漪特效系统 (Witch Click Ripple Overlay)
## ==============================================================================
## 零空闲 CPU 占用：无点击时不调用 renpy.redraw；点击左键/触屏时在 0.42s 内
## 绘制扩张银青金双色魔法环 + 旋转四芒星 + 4 枚绯红/冰青星尘微粒（最大半径 ~52px）。
## 受 persistent.click_fx 开关实时控制（在调律控制台设置页可随时切换）。

init python:
    import math
    import pygame

    class WitchClickRippleDisplayable(renpy.Displayable):
        def __init__(self, **properties):
            super(WitchClickRippleDisplayable, self).__init__(**properties)
            self.ring_img = Image("images/ui/witch/ripple_ring.png")
            self.star_img = Image("images/ui/witch/ripple_star.png")
            self.mote_cyan = Solid("#7FD8E8", xysize=(6, 6))
            self.mote_crimson = Solid("#D6405C", xysize=(6, 6))
            self.ripples = []
            self.duration = 0.42

        def visit(self):
            return [self.ring_img, self.star_img, self.mote_cyan, self.mote_crimson]

        def render(self, width, height, st, at):
            rv = renpy.Render(width, height)
            if not getattr(persistent, "click_fx", True):
                self.ripples = []
                return rv

            alive = []
            for rip in self.ripples:
                age = st - rip["start"]
                if age < 0.0:
                    age = 0.0
                if age <= self.duration:
                    alive.append(rip)
                    t = age / self.duration
                    # 平滑缓出曲线 1 - (1 - t)^3
                    ease_t = 1.0 - (1.0 - t) ** 3
                    fade = (1.0 - t) ** 1.45

                    rx = rip["x"]
                    ry = rip["y"]

                    # 1. 外扩魔导光环（160x160 图像中环半径约 60px，最高 zoom=0.86 -> 最大半径 ~52px）
                    ring_zoom = 0.20 + 0.66 * ease_t
                    ring_disp = Transform(self.ring_img, zoom=ring_zoom, alpha=min(1.0, fade * 0.95), rotate=t * 36.0)
                    r_ring = renpy.render(ring_disp, width, height, st, at)
                    rv.blit(r_ring, (int(rx - r_ring.width * 0.5), int(ry - r_ring.height * 0.5)))

                    # 2. 中心旋转四芒星（先微绽后收束）
                    star_scale = 0.24 + 0.56 * math.sin(min(1.0, t * 1.15) * math.pi * 0.5)
                    star_alpha = fade * (1.0 if t < 0.7 else (1.0 - t) / 0.3)
                    star_disp = Transform(self.star_img, zoom=star_scale, rotate=t * 115.0, alpha=max(0.0, min(1.0, star_alpha)))
                    r_star = renpy.render(star_disp, width, height, st, at)
                    rv.blit(r_star, (int(rx - r_star.width * 0.5), int(ry - r_star.height * 0.5)))

                    # 3. 四枚飞散菱形星尘（2 冰青 + 2 绯红）
                    mote_dist = 10.0 + 38.0 * ease_t
                    mote_alpha = max(0.0, (1.0 - t) ** 1.2)
                    for idx, ang_deg in enumerate((38.0, 142.0, 218.0, 322.0)):
                        ang = math.radians(ang_deg + t * 22.0)
                        mx = rx + math.cos(ang) * mote_dist
                        my = ry + math.sin(ang) * mote_dist
                        base_mote = self.mote_cyan if (idx % 2 == 0) else self.mote_crimson
                        mote_disp = Transform(base_mote, rotate=45.0 + t * 90.0, zoom=max(0.35, 1.1 - t * 0.65), alpha=mote_alpha)
                        r_mote = renpy.render(mote_disp, width, height, st, at)
                        rv.blit(r_mote, (int(mx - r_mote.width * 0.5), int(my - r_mote.height * 0.5)))

            self.ripples = alive
            if self.ripples:
                renpy.redraw(self, 0)
            return rv

        def event(self, ev, x, y, st):
            if not getattr(persistent, "click_fx", True):
                return None
            if ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", 1) == 1:
                self.ripples.append({"x": float(x), "y": float(y), "start": float(st)})
                if len(self.ripples) > 8:
                    self.ripples = self.ripples[-8:]
                renpy.redraw(self, 0)
            return None

    _witch_click_ripple_displayable = WitchClickRippleDisplayable()

    if "witch_click_fx_overlay" not in config.always_shown_screens:
        config.always_shown_screens.append("witch_click_fx_overlay")

screen witch_click_fx_overlay():
    layer config.interface_layer
    zorder 900
    if getattr(persistent, "click_fx", True):
        add _witch_click_ripple_displayable
