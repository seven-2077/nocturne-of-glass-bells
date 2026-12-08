## ==============================================================================
## 电影级十镜丝滑叠化开屏 OP (Splashscreen) · 加载幕 (Loading) · 七图轮播注册
## ==============================================================================
## 零缺失保底：若 images/intro/*.png 尚未投放，自动无缝回落至已就绪的高精 1920x1080 背景/CG。

init -1 python:
    def _resolve_intro_img(primary, fallback):
        if renpy.loadable(primary):
            return primary
        return fallback

    _LOADING_LORE_TIPS = [
        "「凡未经过十二音审诗而擅鸣者，其回声终将碎于黎明。」",
        "「当第十三声钟响落下，整座修道院的时间便被封入琉璃。」",
        "「音叉只测共振，不问善恶；真正会撒谎的，往往是幸存者的记忆。」",
        "「管风琴的最低音管道里，藏着七年前未能唱完的安魂曲。」",
        "「唯有听见自己的心跳与他人重合之人，才能开启审诗圆桌。」",
    ]

    MENU_CAROUSEL_SLIDES = [
        ("cg_title_main", "♪ 终夜序曲 · 白鹭 栞", "Shiori Shirasagi · The Tuning Fork Maiden"),
        ("cg_17_shiori_moonlight_solo", "♪ 月下琉璃露台 · 白鹭 栞", "Shiori Shirasagi · Moonlight Solo Nocturne"),
        ("menu_slide_00_shiori_verdict", "♪ 听音判罪 · 白鹭 栞", "Shiori Shirasagi · Silent Verdict of Glass"),
        ("menu_slide_01_saya", "♪ 圣堂残咏 · 月咏 纱夜", "Saya Tsukuyomi · Crimson Choir Nocturne"),
        ("menu_slide_02_rin", "♪ 机械钟魄 · 黑曜 凛", "Rin Kokuyo · Clockwork Resonator"),
        ("menu_slide_03_rion", "♪ 炽焰弦音 · 雾岛 璃音", "Rion Kirishima · Ember Requiem"),
        ("menu_slide_04_kanade", "♪ 绯樱孤响 · 绯樱 奏", "Kanade Hizakura · Cello of Ash"),
        ("cg_18_starlight_library_duet", "♪ 星辉古阁 · 栞与纱夜", "Shiori & Saya · Starlight Library Duet"),
        ("cg_19_winter_chapel_sunbeam", "♪ 虹彩晨光 · 凛与奏", "Rin & Kanade · Winter Chapel Sunbeam"),
        ("cg_20_rooftop_aurora_promise", "♪ 极光之约 · 璃音与栞", "Rion & Shiori · Rooftop Aurora Promise"),
        ("cg_21_five_girls_concert_hall", "♪ 五重协奏 · 圣塞西莉亚", "Five Heroines · Golden Chamber Finale"),
        ("cg_22_spring_thaw_courtyard", "♪ 初樱融雪 · 黎明中庭", "Glass Belfry · Spring Thaw Courtyard"),
    ]

    _SPLASH_BG_TAGS = {
        1: "intro_09_moonlit_cathedral",
        2: "intro_09_moonlit_cathedral",
        3: "intro_01_bell_dormant",
        4: "intro_10_shiori_hand_bell",
        5: "intro_02_bell_cracks",
        6: "intro_11_shiori_eye_prism",
        7: "intro_04_tuning_fork_glow",
        8: "intro_12_five_girls_circle",
        9: "intro_13_glass_petals_sky",
        10: "intro_14_dawn_belfry_open",
    }

## 已有开场 & 加载关键帧注册（保留全部原精确文件名）
image intro_01b_snow_tower = _resolve_intro_img("images/intro/intro_01b_snow_tower.png", "images/bg/bg_cliff_dawn.png")
image intro_01_bell_dormant = _resolve_intro_img("images/intro/intro_01_bell_dormant.png", "images/bg/bg_belfry_top.png")
image intro_02_bell_cracks = _resolve_intro_img("images/intro/intro_02_bell_crack.png", "images/bg/bg_corridor_glass.png")
image intro_03_shard_awakening = _resolve_intro_img("images/intro/intro_03_shards_burst.png", "images/cg/cg_09_mirror_duet.png")
image intro_04_tuning_fork_glow = _resolve_intro_img("images/intro/intro_04_tuning_fork_glow.png", "images/cg/cg_01_glass_coffin.png")
image intro_04b_blood_rose = _resolve_intro_img("images/intro/intro_04b_blood_rose.png", "images/cg/cg_02_saya_prayer.png")
image intro_05_witch_verdict_dawn = _resolve_intro_img("images/intro/intro_05_five_silhouettes.png", "images/cg/cg_04_trial_clash.png")

image intro_06_load_astrolabe = _resolve_intro_img("images/intro/intro_06_load_clockwork.png", "images/bg/bg_clockwork_room.png")
image intro_07_load_sheet_music = _resolve_intro_img("images/intro/intro_07_load_rose_glass.png", "images/bg/bg_archive_library.png")
image intro_08_load_music_box = _resolve_intro_img("images/intro/intro_08_load_music_box.png", "images/cg/cg_10_foundry_memory.png")

## v2.2 新增 6 镜电影级 OP 关键帧注册
image intro_09_moonlit_cathedral = _resolve_intro_img("images/intro/intro_09_moonlit_cathedral.png", "images/bg/bg_chapel_night.png")
image intro_10_shiori_hand_bell = _resolve_intro_img("images/intro/intro_10_shiori_hand_bell.png", "images/cg/cg_01_glass_coffin.png")
image intro_11_shiori_eye_prism = _resolve_intro_img("images/intro/intro_11_shiori_eye_prism.png", "images/cg/cg_09_mirror_duet.png")
image intro_12_five_girls_circle = _resolve_intro_img("images/intro/intro_12_five_girls_circle.png", "images/cg/cg_04_trial_clash.png")
image intro_13_glass_petals_sky = _resolve_intro_img("images/intro/intro_13_glass_petals_sky.png", "images/cg/cg_07_true_dawn.png")
image intro_14_dawn_belfry_open = _resolve_intro_img("images/intro/intro_14_dawn_belfry_open.png", "images/bg/bg_cliff_dawn.png")

## 主菜单七图大片轮播注册（第 1 帧 cg_title_main，第 2 帧 cg_17_shiori_moonlight_solo）
image menu_slide_00_shiori_verdict = _resolve_intro_img("images/intro/menu_slide_00_shiori_verdict.png", "images/cg/cg_09_mirror_duet.png")
image menu_slide_01_saya = _resolve_intro_img("images/intro/menu_slide_01_saya.png", "images/cg/cg_02_saya_prayer.png")
image menu_slide_02_rin = _resolve_intro_img("images/intro/menu_slide_02_rin.png", "images/cg/cg_03_rin_clockwork.png")
image menu_slide_03_rion = _resolve_intro_img("images/intro/menu_slide_03_rion.png", "images/cg/cg_05_rion_flames.png")
image menu_slide_04_kanade = _resolve_intro_img("images/intro/menu_slide_04_kanade.png", "images/cg/cg_06_kanade_cello.png")


transform _intro_crest_zoom:
    subpixel True
    pos (960, 445)
    anchor (0.5, 0.5)
    zoom 0.86 alpha 0.0
    parallel:
        easeout_cubic 0.65 alpha 1.0
    parallel:
        ease 2.0 zoom 0.98

transform _splash_bg_under:
    subpixel True
    align (0.5, 0.5)
    zoom 1.055
    alpha 1.0

transform _splash_bg_in(start_z=1.0, end_z=1.06, dur=2.2):
    subpixel True
    align (0.5, 0.5)
    zoom start_z
    alpha 0.0
    parallel:
        easeout_cubic 0.95 alpha 1.0
    parallel:
        ease dur zoom end_z

transform _splash_verse_in:
    subpixel True
    alpha 0.0
    yoffset 14
    pause 0.25
    parallel:
        easeout_cubic 0.70 alpha 1.0
    parallel:
        easeout_cubic 0.70 yoffset 0

transform _splash_cyan_shimmer:
    alpha 0.28
    easeout_cubic 0.65 alpha 0.0

transform _splash_end_veil:
    alpha 0.0
    pause 1.80
    easein 0.70 alpha 1.0

transform _intro_spin_slow(deg_sec=14.0):
    subpixel True
    anchor (0.5, 0.5)
    rotate 0.0
    linear (360.0 / deg_sec) rotate 360.0
    repeat

transform _intro_pulse_hint:
    alpha 0.50
    ease 1.1 alpha 0.95
    ease 1.1 alpha 0.50
    repeat

transform _load_bar_progress(dur=2.5):
    subpixel True
    crop (0, 0, 0, 18)
    easeout_cubic dur crop (0, 0, 480, 18)

transform _load_slide_breath:
    subpixel True
    align (0.5, 0.5)
    zoom 1.02 alpha 0.0
    easein 0.35 alpha 0.78
    linear 0.9 zoom 1.05


screen splash_cinematic_screen(is_preview=False):
    modal True
    zorder 400

    default phase = 1
    default prev_phase = 0
    $ _sm = renpy.variant("small")
    $ _has_op_video = renpy.loadable("videos/op_nocturne.webm")

    if _has_op_video:
        ## 真动态视频 OP（videos/op_nocturne.webm 已内嵌 bgm_intro_overture 混音轨，禁止重复叠放 music 通道）
        if is_preview:
            if main_menu:
                on "show" action Stop("music", fadeout=0.2)
                timer 39.2 action [Stop("movie"), Play("music", config.main_menu_music, fadein=1.1), Hide("splash_cinematic_screen", transition=Dissolve(0.65))]
            else:
                on "show" action Function(renpy.music.set_pause, True, channel="music")
                timer 39.2 action [Stop("movie"), Function(renpy.music.set_pause, False, channel="music"), Hide("splash_cinematic_screen", transition=Dissolve(0.65))]
        else:
            on "show" action Stop("music", fadeout=0.2)
            timer 39.2 action [Stop("movie"), Play("music", config.main_menu_music, fadein=1.2), Return(True)]

        add Solid("#060510")
        add Movie(play="videos/op_nocturne.webm", loop=False, size=(1920, 1080)):
            xalign 0.5
            yalign 0.5

    else:
        ## 无视频文件时的十镜丝滑叠化保底回退
        if is_preview:
            if main_menu:
                on "show" action [
                    SetScreenVariable("phase", 1),
                    SetScreenVariable("prev_phase", 0),
                    Play("music", audio.bgm_intro_overture, fadein=0.6),
                ]
            else:
                on "show" action [
                    SetScreenVariable("phase", 1),
                    SetScreenVariable("prev_phase", 0),
                    Play("sound", audio.sfx_prism_activate),
                ]
        else:
            on "show" action [
                SetScreenVariable("phase", 1),
                SetScreenVariable("prev_phase", 0),
                Play("music", audio.bgm_intro_overture, fadein=0.6),
            ]

        ## 十镜诗意 OP 时序（总长约 18.5 秒，全镜双层交叉叠化，零黑屏硬切，开屏 OP 严格不可跳过）
        timer 1.85 action [SetScreenVariable("prev_phase", 1), SetScreenVariable("phase", 2)]
        timer 3.65 action [SetScreenVariable("prev_phase", 2), SetScreenVariable("phase", 3)]
        timer 5.35 action [SetScreenVariable("prev_phase", 3), SetScreenVariable("phase", 4), Play("sound", audio.sfx_prism_activate)]
        timer 7.15 action [SetScreenVariable("prev_phase", 4), SetScreenVariable("phase", 5)]
        timer 8.85 action [SetScreenVariable("prev_phase", 5), SetScreenVariable("phase", 6), Play("sound", audio.sfx_prism_activate)]
        timer 10.65 action [SetScreenVariable("prev_phase", 6), SetScreenVariable("phase", 7)]
        timer 12.35 action [SetScreenVariable("prev_phase", 7), SetScreenVariable("phase", 8)]
        timer 14.25 action [SetScreenVariable("prev_phase", 8), SetScreenVariable("phase", 9)]
        timer 16.05 action [SetScreenVariable("prev_phase", 9), SetScreenVariable("phase", 10)]

        if is_preview:
            if main_menu:
                timer 18.55 action [Play("music", config.main_menu_music, fadein=1.1), Hide("splash_cinematic_screen", transition=Dissolve(0.65))]
            else:
                timer 18.55 action Hide("splash_cinematic_screen", transition=Dissolve(0.65))
        else:
            timer 18.55 action [Play("music", config.main_menu_music, fadein=1.2), Return(True)]

        ## 底层暗紫夜幕防空帧
        add Solid("#060510")

        ## 上一镜底层持续缓动（彻底消除镜头之间切黑！）
        if prev_phase >= 1:
            $ _prev_bg = _SPLASH_BG_TAGS.get(prev_phase, "intro_09_moonlit_cathedral")
            if prev_phase == 1:
                add _prev_bg at _splash_bg_under alpha 0.38
            else:
                add _prev_bg at _splash_bg_under

        ## 当前镜顶层 0.95s 丝滑叠化浮现
        for _pid in range(1, 11):
            if phase == _pid:
                if _pid == 1:
                    add "intro_09_moonlit_cathedral" at _splash_bg_in(1.02, 1.06, 2.2) alpha 0.36
                    add Solid("#06051099")
                    add "images/ui/witch/witch_crest_halo.png" at _intro_spin_slow(18.0):
                        pos (960, 445)
                        alpha 0.68
                    add "images/ui/logo_crest.png" at _intro_crest_zoom
                    vbox at _splash_verse_in:
                        pos (960, 675)
                        anchor (0.5, 0.0)
                        spacing 12
                        text "ST. CECILIA CHAMBER WORKS":
                            xalign 0.5
                            font gui.witch_castellar_font
                            size (36 if _sm else 32)
                            color gui.gold_bright_color
                            outlines [(2, "#04030A", 0, 1)]
                        hbox:
                            xalign 0.5
                            spacing 12
                            add "images/ui/witch/mini_wax_seal.png":
                                zoom 0.72
                                yalign 0.5
                            text "琉璃钟楼声律审诗制作委员会 · 呈献":
                                yalign 0.5
                                font gui.interface_text_font
                                size (28 if _sm else 24)
                                color gui.cyan_bright_color
                                outlines [(1, "#04030A", 0, 1)]

                elif _pid == 2:
                    add "intro_09_moonlit_cathedral" at _splash_bg_in(1.0, 1.06, 2.2)
                    add Solid("#07051244")
                    text "「雪落圣塞西莉亚之夜」" at _splash_verse_in:
                        xpos 960 ypos 892 anchor (0.5, 0.5)
                        font gui.witch_xinwei_font
                        size (48 if _sm else 42)
                        color gui.gold_bright_color
                        outlines [(3, "#05040CE8", 0, 2)]

                elif _pid == 3:
                    add "intro_01_bell_dormant" at _splash_bg_in(1.06, 1.0, 2.1)
                    add Solid("#07051240")

                elif _pid == 4:
                    add "intro_10_shiori_hand_bell" at _splash_bg_in(1.0, 1.06, 2.2)
                    add Solid("#07051240")
                    text "「十三声停摆的银钟」" at _splash_verse_in:
                        xpos 960 ypos 892 anchor (0.5, 0.5)
                        font gui.witch_xinwei_font
                        size (48 if _sm else 42)
                        color gui.cyan_bright_color
                        outlines [(3, "#05040CE8", 0, 2)]

                elif _pid == 5:
                    add "intro_02_bell_cracks" at _splash_bg_in(1.02, 1.07, 2.0)
                    add Solid("#8CEEFF") at _splash_cyan_shimmer

                elif _pid == 6:
                    add "intro_11_shiori_eye_prism" at _splash_bg_in(1.01, 1.06, 2.2)
                    add Solid("#07051244")
                    text "「以银音叉聆听谎言的回声」" at _splash_verse_in:
                        xpos 960 ypos 892 anchor (0.5, 0.5)
                        font gui.witch_xinwei_font
                        size (48 if _sm else 42)
                        color gui.gold_bright_color
                        outlines [(3, "#05040CE8", 0, 2)]

                elif _pid == 7:
                    add "intro_04_tuning_fork_glow" at _splash_bg_in(1.0, 1.055, 2.1)
                    add Solid("#07051244")

                elif _pid == 8:
                    add "intro_12_five_girls_circle" at _splash_bg_in(1.055, 1.0, 2.3)
                    add Solid("#07051248")
                    text "「五道命运交织的终夜审诗」" at _splash_verse_in:
                        xpos 960 ypos 892 anchor (0.5, 0.5)
                        font gui.witch_xinwei_font
                        size (48 if _sm else 42)
                        color gui.cyan_bright_color
                        outlines [(3, "#05040CE8", 0, 2)]

                elif _pid == 9:
                    add "intro_13_glass_petals_sky" at _splash_bg_in(1.0, 1.06, 2.2)
                    add Solid("#08051438")

                else:
                    add "intro_14_dawn_belfry_open" at _splash_bg_in(1.01, 1.07, 2.5)
                    add Solid("#06040E88")
                    add "images/ui/witch/witch_crest_halo.png" at _intro_spin_slow(10.0):
                        pos (960, 510)
                        alpha 0.42
                    vbox at _splash_verse_in:
                        align (0.5, 0.5)
                        spacing 18
                        text "琉璃钟楼的终夜审诗":
                            xalign 0.5
                            font gui.witch_xinwei_font
                            size (82 if _sm else 74)
                            color gui.gold_bright_color
                            outlines [(4, "#06040EF0", 0, 2)]
                        add "images/ui/witch/title_slash_ornament.png":
                            xalign 0.5
                        text "Nocturne of Glass Bells":
                            xalign 0.5
                            font gui.witch_vivaldi_font
                            size (54 if _sm else 48)
                            color gui.cyan_bright_color
                            outlines [(2, "#06040EE8", 0, 2)]
                    add Solid("#05040B") at _splash_end_veil

        ## 全程叠加柔和雪片花瓣音符粒子 + 电影上下黑边与四周柔焦暗角
        add _witch_ambient_menu_fx
        add "images/ui/vignette_dark.png" alpha 0.52
        add Solid("#04030AE6", xsize=1920, ysize=60, xpos=0, ypos=0)
        add Solid("#04030AE6", xsize=1920, ysize=64, xpos=0, ypos=1016)

    if is_preview:
        if main_menu:
            $ _exit_preview_action = [Stop("movie"), Play("music", config.main_menu_music, fadein=1.0), Hide("splash_cinematic_screen", transition=Dissolve(0.45))]
        elif _has_op_video:
            $ _exit_preview_action = [Stop("movie"), Function(renpy.music.set_pause, False, channel="music"), Hide("splash_cinematic_screen", transition=Dissolve(0.45))]
        else:
            $ _exit_preview_action = [Stop("sound", fadeout=0.2), Hide("splash_cinematic_screen", transition=Dissolve(0.45))]
        key "dismiss" action _exit_preview_action
        key "game_menu" action _exit_preview_action
        button:
            xfill True yfill True
            background None
            action _exit_preview_action
        text "点击任意处 / ESC 退出重播 ▸" at _intro_pulse_hint:
            xpos 1860 ypos 1048
            anchor (1.0, 0.5)
            font gui.interface_text_font
            size (28 if _sm else 22)
            color gui.cyan_bright_color
            outlines [(2, "#05040B", 0, 1)]
    else:
        ## 开屏 OP 严格不可跳过：吞掉所有点击、空格、回车、ESC 与快进键
        key "dismiss" action NullAction()
        key "game_menu" action NullAction()
        key "skip" action NullAction()
        key "toggle_skip" action NullAction()
        key "fast_skip" action NullAction()
        key "hide_windows" action NullAction()
        key "rollback" action NullAction()
        key "K_ESCAPE" action NullAction()
        key "K_SPACE" action NullAction()
        key "K_RETURN" action NullAction()
        key "K_KP_ENTER" action NullAction()
        button:
            xfill True yfill True
            background None
            hover_sound None
            activate_sound None
            action NullAction()


label splashscreen:
    $ config.allow_skipping = False
    $ _skipping = False
    if renpy.loadable("videos/op_nocturne.webm"):
        stop music fadeout 0.2
    scene black
    call screen splash_cinematic_screen(is_preview=False)
    $ renpy.pause(0.15, hard=True)
    $ config.allow_skipping = True
    $ _skipping = True
    return


screen loading_nocturne_screen():
    modal True
    zorder 410

    default slide_idx = 0
    default lore_line = _LOADING_LORE_TIPS[0]
    $ _sm = renpy.variant("small")

    on "show" action SetScreenVariable("lore_line", renpy.random.choice(_LOADING_LORE_TIPS))

    timer 0.90 action SetScreenVariable("slide_idx", 1)
    timer 1.80 action SetScreenVariable("slide_idx", 2)
    timer 2.70 action Return(True)

    add Solid("#070610")

    if slide_idx == 0:
        add "intro_06_load_astrolabe" at _load_slide_breath
    elif slide_idx == 1:
        add "intro_07_load_sheet_music" at _load_slide_breath
    else:
        add "intro_08_load_music_box" at _load_slide_breath

    add Solid("#080614AA")
    add _witch_ambient_menu_fx
    add "images/ui/vignette_dark.png"

    add "images/ui/witch/witch_crest_halo.png" at _intro_spin_slow(14.0):
        pos (1680, 820)
        zoom 0.72
        alpha 0.45

    vbox:
        xpos 120 ypos 770
        spacing 14
        hbox:
            spacing 16
            add "images/ui/ornaments/textbox_gear.png" at _intro_spin_slow(48.0):
                zoom 0.48
                yalign 0.5
            text "Tuning the Glass Belfry...":
                yalign 0.5
                font gui.witch_blackletter_font
                size (42 if _sm else 36)
                color gui.gold_bright_color
                outlines [(2, "#06040D", 0, 1)]
        fixed:
            xysize (480, 18)
            add "images/ui/witch/slider_idle_bar.png"
            add "images/ui/witch/slider_crimson_cyan_bar.png" at _load_bar_progress(2.5)
        text "[lore_line]":
            font gui.witch_xingkai_font
            size (34 if _sm else 28)
            color gui.cyan_bright_color
            outlines [(1, "#05040B", 0, 1)]

    ## 入场加载仪式严格不可跳过：吞掉所有点击、空格、回车、ESC 与快进键
    key "dismiss" action NullAction()
    key "game_menu" action NullAction()
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()
    key "fast_skip" action NullAction()
    key "hide_windows" action NullAction()
    key "rollback" action NullAction()
    key "K_ESCAPE" action NullAction()
    key "K_SPACE" action NullAction()
    key "K_RETURN" action NullAction()
    key "K_KP_ENTER" action NullAction()
    button:
        xfill True yfill True
        background None
        hover_sound None
        activate_sound None
        action NullAction()


label start_with_loading:
    $ config.allow_skipping = False
    $ _skipping = False
    stop music fadeout 0.8
    call screen loading_nocturne_screen()
    scene black
    with Dissolve(0.4)
    $ renpy.pause(0.2, hard=True)
    $ config.allow_skipping = True
    $ _skipping = True
    jump start
