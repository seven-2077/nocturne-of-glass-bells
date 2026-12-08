## ==============================================================================
## 魔女多层次氛围粒子引擎 & 透明琉璃对话框专属环绕微粒子系统
## ==============================================================================
## 1. WitchAmbientParticleField:
##    混合雪晶 / 暗绯红蔷薇花瓣 / 折射三色琉璃棱晶 / 上升发光音符 / 魔光火花，
##    受 persistent.snow_density ("light" / "heavy" / "off") 实时驱动。
## 2. TextboxParticleRibbonDisplayable:
##    精准分布于透明对话框 (1920x290) 顶部与底部宝石撞色棱边及左右翼缘，
##    沿边框缓缓飘移与微升，绝不侵入中央对白文本阅读区。
## 3. 采用 time.monotonic() 连续相位时钟：翻页/切换界面粒子零卡顿、零重置。

init python:
    import math
    import random
    import time

    class WitchAmbientParticleField(renpy.Displayable):
        def __init__(self, intensity_mult=1.0, seed=1313, **properties):
            super(WitchAmbientParticleField, self).__init__(**properties)
            self.intensity_mult = intensity_mult
            self._t0 = time.monotonic()
            self.imgs = {
                "snow": Image("images/ui/particle_snow.png"),
                "petal": Image("images/ui/particle_rose_petal.png"),
                "prism": Image("images/ui/particle_prism_shard.png"),
                "note": Image("images/ui/particle_music_note.png"),
                "spark": Image("images/ui/particle_witch_spark.png"),
            }
            rng = random.Random(seed)
            self.pool = []
            # 50 颗预设粒子池：约 38% 雪晶 / 20% 蔷薇花瓣 / 16% 棱晶碎片 / 14% 上升音符 / 12% 魔光火花
            kinds = (
                ["snow"] * 19
                + ["petal"] * 10
                + ["prism"] * 8
                + ["note"] * 7
                + ["spark"] * 6
            )
            rng.shuffle(kinds)
            for k in kinds:
                upward = (k == "note")
                self.pool.append({
                    "kind": k,
                    "x0": rng.uniform(0.0, 1920.0),
                    "y0": rng.uniform(0.0, 1080.0),
                    "vx": rng.uniform(-18.0, 22.0) if k != "petal" else rng.uniform(14.0, 36.0),
                    "vy": rng.uniform(-34.0, -18.0) if upward else rng.uniform(28.0, 74.0),
                    "sway_amp": rng.uniform(12.0, 46.0),
                    "sway_freq": rng.uniform(0.55, 1.45),
                    "phase": rng.uniform(0.0, math.tau),
                    "zoom": (
                        rng.uniform(0.28, 0.56) if k == "snow" else
                        rng.uniform(0.36, 0.64) if k == "petal" else
                        rng.uniform(0.34, 0.58) if k == "prism" else
                        rng.uniform(0.38, 0.60) if k == "note" else
                        rng.uniform(0.30, 0.54)
                    ),
                    "rot0": rng.uniform(0.0, 360.0),
                    "vrot": rng.uniform(-38.0, 38.0) if k in ("petal", "prism", "spark") else rng.uniform(-14.0, 14.0),
                    "alpha_max": rng.uniform(0.52, 0.90) if k != "snow" else rng.uniform(0.45, 0.82),
                    "twinkle_freq": rng.uniform(0.9, 2.2),
                })

        def visit(self):
            return list(self.imgs.values())

        def render(self, width, height, st, at):
            rv = renpy.Render(width, height)
            density = getattr(persistent, "snow_density", "light")
            if density == "off":
                return rv

            is_mobile = renpy.variant("touch") or renpy.variant("mobile")
            if density == "heavy":
                cap = 34 if is_mobile else 50
            else:
                cap = 16 if is_mobile else 24

            count = max(4, min(len(self.pool), int(round(cap * self.intensity_mult))))
            t = time.monotonic() - self._t0

            for i in range(count):
                p = self.pool[i]
                px = (p["x0"] + p["vx"] * t + math.sin(t * p["sway_freq"] + p["phase"]) * p["sway_amp"]) % 1980.0 - 30.0
                py = (p["y0"] + p["vy"] * t) % 1160.0 - 40.0
                rot = (p["rot0"] + p["vrot"] * t) % 360.0
                twinkle = 0.62 + 0.38 * math.sin(t * p["twinkle_freq"] + p["phase"])
                alpha = max(0.08, min(1.0, p["alpha_max"] * twinkle))
                disp = Transform(self.imgs[p["kind"]], zoom=p["zoom"], rotate=rot, alpha=alpha)
                cr = renpy.render(disp, width, height, st, at)
                rv.blit(cr, (int(px - cr.width * 0.5), int(py - cr.height * 0.5)))

            renpy.redraw(self, 0)
            return rv


    class TextboxParticleRibbonDisplayable(renpy.Displayable):
        def __init__(self, **properties):
            super(TextboxParticleRibbonDisplayable, self).__init__(**properties)
            self._t0 = time.monotonic()
            self.imgs = {
                "spark": Image("images/ui/particle_witch_spark.png"),
                "note": Image("images/ui/particle_music_note.png"),
                "petal": Image("images/ui/particle_rose_petal.png"),
                "prism": Image("images/ui/particle_prism_shard.png"),
                "dust": Image("images/ui/particle_gold_dust.png"),
            }
            rng = random.Random(2026)
            self.nodes = []
            # 26 颗对话框边框环绕粒子：严格贴附顶边 [10..42]、底边 [256..282] 或左右翼外缘
            zones = ["top"] * 12 + ["bottom"] * 8 + ["left_wing"] * 3 + ["right_wing"] * 3
            kinds = ["spark", "dust", "note", "prism", "petal"]
            for idx, z in enumerate(zones):
                k = kinds[idx % len(kinds)]
                if z == "top":
                    x0 = rng.uniform(110.0, 1810.0)
                    y0 = rng.uniform(10.0, 40.0)
                    vx = rng.uniform(14.0, 34.0) * (1.0 if idx % 2 == 0 else -1.0)
                    vy = rng.uniform(-6.0, 4.0)
                elif z == "bottom":
                    x0 = rng.uniform(120.0, 1800.0)
                    y0 = rng.uniform(12.0, 32.0)  # distance from bottom border
                    vx = rng.uniform(12.0, 28.0) * (1.0 if idx % 2 == 0 else -1.0)
                    vy = rng.uniform(-5.0, 3.0)
                elif z == "left_wing":
                    x0 = rng.uniform(68.0, 148.0)
                    y0 = rng.uniform(46.0, 250.0)
                    vx = rng.uniform(-6.0, 8.0)
                    vy = rng.uniform(-16.0, -6.0)
                else:
                    x0 = rng.uniform(1772.0, 1852.0)
                    y0 = rng.uniform(46.0, 250.0)
                    vx = rng.uniform(-8.0, 6.0)
                    vy = rng.uniform(-16.0, -6.0)

                self.nodes.append({
                    "zone": z,
                    "kind": k,
                    "x0": x0,
                    "y0": y0,
                    "vx": vx,
                    "vy": vy,
                    "amp": rng.uniform(3.0, 9.0),
                    "freq": rng.uniform(0.9, 2.3),
                    "phase": rng.uniform(0.0, math.tau),
                    "zoom": rng.uniform(0.24, 0.44),
                    "rot0": rng.uniform(0.0, 360.0),
                    "vrot": rng.uniform(-34.0, 34.0),
                    "alpha_max": rng.uniform(0.55, 0.94),
                })

        def visit(self):
            return list(self.imgs.values())

        def render(self, width, height, st, at):
            rv = renpy.Render(width, height)
            if not getattr(persistent, "textbox_ornaments", True):
                return rv

            density = getattr(persistent, "snow_density", "light")
            is_mobile = renpy.variant("touch") or renpy.variant("mobile")
            if density == "off":
                count = 10
            elif density == "heavy":
                count = 20 if is_mobile else 26
            else:
                count = 14 if is_mobile else 18

            tb_h = float(max(240, min(height, 420)))
            t = time.monotonic() - self._t0
            for i in range(count):
                n = self.nodes[i]
                z = n["zone"]
                if z == "top":
                    px = 96.0 + (n["x0"] - 96.0 + n["vx"] * t) % 1728.0
                    py = n["y0"] + math.sin(t * n["freq"] + n["phase"]) * n["amp"]
                elif z == "bottom":
                    px = 96.0 + (n["x0"] - 96.0 + n["vx"] * t) % 1728.0
                    py = (tb_h - n["y0"]) + math.sin(t * n["freq"] + n["phase"]) * n["amp"]
                else:
                    span_h = max(120.0, tb_h - 84.0)
                    px = n["x0"] + math.sin(t * n["freq"] + n["phase"]) * n["amp"]
                    py = 42.0 + ((n["y0"] - 42.0 + n["vy"] * t) % span_h)

                rot = (n["rot0"] + n["vrot"] * t) % 360.0
                pulse = 0.46 + 0.54 * math.sin(t * (n["freq"] * 1.15) + n["phase"])
                alpha = max(0.10, min(1.0, n["alpha_max"] * pulse))
                disp = Transform(self.imgs[n["kind"]], zoom=n["zoom"], rotate=rot, alpha=alpha)
                cr = renpy.render(disp, width, height, st, at)
                rv.blit(cr, (int(px - cr.width * 0.5), int(py - cr.height * 0.5)))

            renpy.redraw(self, 0)
            return rv


    _witch_ambient_menu_fx = WitchAmbientParticleField(intensity_mult=1.0, seed=1313)
    _witch_ambient_story_fx = WitchAmbientParticleField(intensity_mult=0.68, seed=2027)
    _textbox_particle_ribbon = TextboxParticleRibbonDisplayable()

    if "witch_story_particles_overlay" not in config.overlay_screens:
        config.overlay_screens.append("witch_story_particles_overlay")


screen witch_story_particles_overlay():
    zorder -20
    if getattr(persistent, "snow_density", "light") != "off":
        add _witch_ambient_story_fx
