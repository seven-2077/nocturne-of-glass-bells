## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 商业级 ATL 演出动效、粒子氛围与剧场转场 transforms.rpy

## 粒子氛围叠加层 ##############################################################

image snow_light_overlay = SnowBlossom(
    "images/ui/particle_snow.png",
    count=48,
    border=60,
    xspeed=(-34, 18),
    yspeed=(44, 96),
    start=2.5,
    fast=True,
)

image snow_heavy_overlay = SnowBlossom(
    "images/ui/particle_snow.png",
    count=96,
    border=80,
    xspeed=(-95, -28),
    yspeed=(120, 220),
    start=2.5,
    fast=True,
)

image snow_overlay = ConditionSwitch(
    "persistent.snow_density == 'off'", Null(),
    "persistent.snow_density == 'heavy'", "snow_heavy_overlay",
    "True", "snow_light_overlay",
)

image gold_dust_overlay = SnowBlossom(
    "images/ui/particle_gold_dust.png",
    count=28,
    border=48,
    xspeed=(-16, 16),
    yspeed=(-34, -14),
    start=1.5,
    fast=True,
)

image shard_float_overlay = SnowBlossom(
    "images/ui/particle_shard.png",
    count=20,
    border=64,
    xspeed=(-24, 24),
    yspeed=(36, 78),
    start=1.5,
    fast=True,
)

image vignette_overlay = "images/ui/vignette_dark.png"


## 自定义转场 Transitions ######################################################

define flash_glass = Fade(0.06, 0.08, 0.36, color="#C2F3FC")
define flash_crimson = Fade(0.05, 0.06, 0.30, color="#A82840")
define curtain_night = Fade(0.45, 0.22, 0.45, color="#070910")
define dawn_fade = Fade(0.60, 0.25, 0.85, color="#F4ECD8")
define trial_swipe = CropMove(0.40, "wiperight")
define trial_wipe_left = CropMove(0.40, "wipeleft")
define prism_dissolve = Dissolve(0.38)


## 立绘站位基准（1920x1080 适配） ##############################################

transform pos_left:
    xalign 0.06
    yalign 1.0

transform pos_center:
    xalign 0.50
    yalign 1.0

transform pos_right:
    xalign 0.94
    yalign 1.0

transform pos_far_left:
    xalign -0.02
    yalign 1.0

transform pos_far_right:
    xalign 1.02
    yalign 1.0


## 角色入场与退场 ##############################################################

transform enter_left(target_x=0.06):
    alpha 0.0
    xalign (target_x - 0.05)
    yalign 1.0
    parallel:
        easein 0.36 xalign target_x
    parallel:
        linear 0.30 alpha 1.0

transform enter_right(target_x=0.94):
    alpha 0.0
    xalign (target_x + 0.05)
    yalign 1.0
    parallel:
        easein 0.36 xalign target_x
    parallel:
        linear 0.30 alpha 1.0

transform enter_center:
    alpha 0.0
    xalign 0.50
    yalign 1.0
    yoffset 18
    parallel:
        easein 0.38 yoffset 0
    parallel:
        linear 0.32 alpha 1.0

transform exit_left:
    parallel:
        easeout 0.32 xoffset -110
    parallel:
        linear 0.28 alpha 0.0

transform exit_right:
    parallel:
        easeout 0.32 xoffset 110
    parallel:
        linear 0.28 alpha 0.0

transform fade_in_soft:
    alpha 0.0
    linear 0.35 alpha 1.0

transform fade_out_soft:
    linear 0.35 alpha 0.0


## 说话人聚焦 / 非说话人暗化 / 呼吸微动 ########################################

transform speaking_focus:
    easein 0.18 zoom 1.022 yoffset -6 matrixcolor BrightnessMatrix(0.03) * SaturationMatrix(1.04)

transform dimmed_idle:
    easeout 0.22 zoom 1.000 yoffset 0 matrixcolor BrightnessMatrix(-0.20) * SaturationMatrix(0.72)

transform breath_idle:
    block:
        easein 2.2 yoffset -3
        easeout 2.2 yoffset 0
        repeat


## 戏剧张力：震惊震动、心跳脉冲、镜头推拉 ######################################

transform shake_hit:
    linear 0.04 xoffset -18 yoffset 6
    linear 0.04 xoffset 16 yoffset -6
    linear 0.04 xoffset -13 yoffset 4
    linear 0.04 xoffset 11 yoffset -4
    linear 0.04 xoffset -7 yoffset 2
    linear 0.05 xoffset 4 yoffset -1
    linear 0.05 xoffset 0 yoffset 0

transform tremor_anxious:
    block:
        linear 0.04 xoffset -2
        linear 0.04 xoffset 2
        repeat

transform heartbeat_zoom:
    easein 0.12 zoom 1.028
    easeout 0.18 zoom 1.006
    easein 0.10 zoom 1.022
    easeout 0.45 zoom 1.000

transform cam_zoom_in(target=1.12, dur=1.2):
    subpixel True
    xalign 0.5
    yalign 0.5
    easein_cubic dur zoom target

transform cam_zoom_out(dur=1.0):
    subpixel True
    xalign 0.5
    yalign 0.5
    easeout_cubic dur zoom 1.0

transform cam_dramatic_close(ax=0.5, ay=0.35, target=1.22, dur=0.75):
    subpixel True
    anchor (ax, ay)
    pos (ax, ay)
    easein_quad dur zoom target

transform cam_pan_slow(start_x=0.48, end_x=0.52, dur=14.0):
    subpixel True
    zoom 1.06
    yalign 0.5
    xalign start_x
    ease dur xalign end_x
    ease dur xalign start_x
    repeat


## UI 界面与核心玩法小游戏 ATL 动效 ############################################

transform main_menu_bg_drift:
    subpixel True
    xalign 0.5
    yalign 0.5
    zoom 1.03
    block:
        ease 12.0 zoom 1.07 xoffset -14 yoffset -6
        ease 12.0 zoom 1.03 xoffset 10 yoffset 4
        repeat

transform crest_pulse:
    subpixel True
    alpha 0.92
    block:
        ease 2.8 alpha 1.0 zoom 1.02
        ease 2.8 alpha 0.88 zoom 1.00
        repeat

transform ui_panel_appear:
    subpixel True
    alpha 0.0
    zoom 0.96
    parallel:
        easeout_cubic 0.24 zoom 1.0
    parallel:
        linear 0.20 alpha 1.0

transform choice_appear(delay_sec=0.0):
    subpixel True
    alpha 0.0
    yoffset 16
    pause delay_sec
    parallel:
        easeout_cubic 0.24 yoffset 0
    parallel:
        linear 0.20 alpha 1.0

transform hotspot_pulse:
    subpixel True
    xanchor 0.5
    yanchor 0.5
    block:
        ease 1.1 zoom 1.08 alpha 1.0
        ease 1.1 zoom 0.94 alpha 0.72
        repeat

transform bell_sway(phase=0.0):
    subpixel True
    anchor (0.5, 0.0)
    pause phase
    block:
        ease 2.4 rotate 2.2
        ease 2.4 rotate -2.2
        repeat

transform bell_strike_shake:
    subpixel True
    anchor (0.5, 0.0)
    linear 0.05 rotate 6.0
    linear 0.07 rotate -5.5
    linear 0.09 rotate 4.0
    linear 0.11 rotate -2.5
    linear 0.13 rotate 1.2
    linear 0.14 rotate 0.0

transform scale_beam_tilt(deg=0.0):
    subpixel True
    anchor (0.5, 0.5)
    easeout_back 0.55 rotate deg

transform prism_scan_pulse:
    block:
        linear 1.6 alpha 0.98
        linear 1.6 alpha 0.72
        repeat

transform gear_slow_spin:
    subpixel True
    anchor (0.5, 0.5)
    rotate 0.0
    linear 26.0 rotate 360.0
    repeat

transform clock_dial_spin:
    subpixel True
    anchor (0.5, 0.5)
    alpha 0.65
    rotate 0.0
    linear 90.0 rotate 360.0
    repeat

transform ornament_breathe:
    subpixel True
    alpha 0.52
    block:
        ease 2.4 alpha 0.96
        ease 2.4 alpha 0.48
        repeat

transform ctc_float:
    subpixel True
    anchor (0.5, 0.5)
    alpha 0.90
    block:
        parallel:
            ease 0.70 yoffset -7 zoom 1.06
        parallel:
            ease 0.70 alpha 1.0
        ease 0.70 yoffset 0 zoom 0.96
        repeat

transform emblem_appear:
    subpixel True
    alpha 0.0
    zoom 0.88
    parallel:
        easeout_cubic 0.22 zoom 1.0
    parallel:
        linear 0.18 alpha 1.0


################################################################################
## 哥特魔女异形按钮、五图轮播与挂坠微动效 (Witch Artistic ATL Transforms)
################################################################################

transform witch_carousel_under:
    subpixel True
    align (0.5, 0.5)
    zoom 1.06
    alpha 1.0

transform witch_carousel_drift:
    subpixel True
    align (0.5, 0.5)
    zoom 1.01
    alpha 0.0
    parallel:
        easeout_cubic 1.45 alpha 1.0
    parallel:
        ease 7.5 zoom 1.06

transform witch_carousel_out:
    subpixel True
    align (0.5, 0.5)
    zoom 1.06
    alpha 1.0

transform witch_carousel_initial:
    subpixel True
    align (0.5, 0.5)
    zoom 1.01
    alpha 1.0
    ease 7.5 zoom 1.06

transform witch_carousel_in:
    subpixel True
    align (0.5, 0.5)
    zoom 1.01
    alpha 0.0
    parallel:
        easeout_cubic 1.45 alpha 1.0
    parallel:
        ease 7.5 zoom 1.06

transform witch_caption_fade:
    subpixel True
    alpha 0.0
    yoffset 8
    parallel:
        easeout_cubic 0.55 alpha 1.0
    parallel:
        easeout_cubic 0.55 yoffset 0

transform witch_bell_sway:
    subpixel True
    anchor (0.5, 0.0)
    rotate -3.2
    ease 2.6 rotate 3.4
    ease 2.6 rotate -3.2
    repeat

transform witch_halo_rotate_slow:
    subpixel True
    anchor (0.5, 0.5)
    rotate 0.0
    linear 54.0 rotate 360.0
    repeat

transform witch_btn_item(delay_t=0.0):
    subpixel True
    anchor (0.0, 0.5)
    xoffset -28
    alpha 0.0
    zoom 1.0
    pause delay_t
    parallel:
        easeout_cubic 0.42 xoffset 0
    parallel:
        easeout_cubic 0.38 alpha 1.0
    on hover:
        parallel:
            easeout_cubic 0.16 xoffset 14
        parallel:
            easeout_cubic 0.16 zoom 1.03
    on selected_hover:
        parallel:
            easeout_cubic 0.16 xoffset 14
        parallel:
            easeout_cubic 0.16 zoom 1.03
    on idle:
        parallel:
            easeout_cubic 0.22 xoffset 0
        parallel:
            easeout_cubic 0.22 zoom 1.0
    on selected_idle:
        parallel:
            easeout_cubic 0.22 xoffset 0
        parallel:
            easeout_cubic 0.22 zoom 1.0

transform witch_wax_seal_pulse:
    subpixel True
    anchor (0.5, 0.5)
    alpha 0.78 zoom 0.96
    ease 1.6 alpha 1.0 zoom 1.04
    ease 1.6 alpha 0.78 zoom 0.96
    repeat
