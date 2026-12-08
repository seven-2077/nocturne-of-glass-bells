## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 玩法二：视音联觉声波辨伪系统（实时动态声波频谱 + 琉璃棱镜反证）

init python:
    import math

    def _hex_to_rgba(hex_str, alpha=255):
        s = hex_str.lstrip("#")
        if len(s) >= 6:
            r = int(s[0:2], 16)
            g = int(s[2:4], 16)
            b = int(s[4:6], 16)
            return (r, g, b, alpha)
        return (127, 216, 232, alpha)

    class SynesthesiaWaveDisplayable(renpy.Displayable):
        """Real-time animated acoustic waveform + spectrum analyzer for Ren'Py 8.5.3."""

        def __init__(self, width, height, mode="calm", freq=1.5, amp=0.45, jitter=0.04, color_hex="#7FD8E8", **kwargs):
            super(SynesthesiaWaveDisplayable, self).__init__(**kwargs)
            self.w = int(width)
            self.h = int(height)
            self.mode = mode
            self.freq = float(freq)
            self.amp = float(amp)
            self.jitter = float(jitter)
            self.color_hex = color_hex

        def render(self, width, height, st, at):
            r = renpy.Render(self.w, self.h)
            c = r.canvas()
            cy = self.h * 0.50

            base_col = _hex_to_rgba(self.color_hex, 245)
            glow_col = _hex_to_rgba(self.color_hex, 95)
            echo_col = _hex_to_rgba(self.color_hex, 135)
            bar_col = _hex_to_rgba(self.color_hex, 75)
            grid_col = (127, 216, 232, 36)

            is_lie = self.mode.startswith("lie_")

            # 1. Subtle reference horizon & vertical beat markers
            c.line(grid_col, (12, int(cy)), (self.w - 12, int(cy)), 1)
            for gx in range(80, self.w - 40, 120):
                c.line((127, 216, 232, 22), (gx, 14), (gx, self.h - 14), 1)

            # 2. Spectrum equalizer bars along the bottom
            bar_count = 36
            step_x = (self.w - 40) / float(bar_count)
            for i in range(bar_count):
                bx = int(20 + i * step_x + step_x * 0.2)
                bw = max(6, int(step_x * 0.56))
                phase = i * 0.42 + st * (6.2 if is_lie else 2.4)
                raw_h = 0.5 + 0.5 * math.sin(phase) * math.cos(i * 0.21 - st * 1.9)
                if is_lie:
                    spike = abs(math.sin(i * 1.93 + st * 15.0)) ** 3
                    bh = int(16 + (raw_h * 0.55 + spike * 0.85) * (self.h * 0.34))
                    b_col = (232, 68, 96, 125) if self.mode != "lie_weeping" else (225, 245, 255, 135)
                else:
                    bh = int(10 + raw_h * (self.h * 0.18 * self.amp + 10))
                    b_col = bar_col
                c.rect(b_col, (bx, self.h - 10 - bh, bw, bh), 0)

            # 3. Primary & harmonic flowing waveform ribbons
            samples = 160
            pts_main = []
            pts_echo = []
            spike_nodes = []

            max_amp = (self.h * 0.38) * self.amp
            speed = st * (7.5 if is_lie else 2.8)

            for s in range(samples + 1):
                u = s / float(samples)
                x = 14 + u * (self.w - 28)
                env = math.sin(math.pi * u) ** 0.45

                if is_lie:
                    # Jagged dissonant sawtooth + sharp fracture spikes
                    w1 = math.sin(u * math.pi * 2.0 * self.freq + speed)
                    w2 = 0.62 * math.sin(u * math.pi * 5.7 * self.freq - speed * 1.8)
                    saw = ((u * 14.0 + st * 4.5) % 1.0) * 2.0 - 1.0
                    glitch = math.sin(s * 3.7 + st * 29.0) * math.cos(s * 2.1 - st * 17.0)
                    y_off = (w1 * 0.42 + w2 * 0.32 + saw * 0.28 + glitch * self.jitter * 0.55) * max_amp * env
                    if abs(glitch) > 0.78 and (s % 7 == 0):
                        y_off *= 1.32
                        spike_nodes.append((int(x), int(cy + y_off)))
                    e_off = -y_off * 0.52 + math.sin(u * 26.0 - st * 11.0) * 14.0 * env
                else:
                    w1 = math.sin(u * math.pi * 2.0 * self.freq - speed)
                    w2 = 0.35 * math.sin(u * math.pi * 3.5 * self.freq + speed * 0.65)
                    trem = self.jitter * math.sin(u * 28.0 + st * 9.0)
                    y_off = (w1 * 0.72 + w2 + trem) * max_amp * env
                    e_off = (math.cos(u * math.pi * 2.0 * self.freq - speed * 0.8) * 0.65) * max_amp * 0.65 * env

                pts_main.append((int(x), int(max(12, min(self.h - 12, cy + y_off)))))
                pts_echo.append((int(x), int(max(12, min(self.h - 12, cy + e_off)))))

            if len(pts_echo) >= 2:
                c.lines(echo_col, False, pts_echo, 2)
            if len(pts_main) >= 2:
                c.lines(glow_col, False, pts_main, 6)
                c.lines(base_col, False, pts_main, 3)

            # 4. Highlight dissonance fracture spikes on lie waveforms
            for nx, ny in spike_nodes:
                c.line((255, 210, 220, 150), (nx, int(cy)), (nx, ny), 1)
                c.circle((255, 240, 245, 220), (nx, ny), 4, 0)

            renpy.redraw(self, 0.033)
            return r

        def visit(self):
            return []

        def __eq__(self, other):
            return (
                isinstance(other, SynesthesiaWaveDisplayable)
                and self.w == other.w
                and self.h == other.h
                and self.mode == other.mode
                and self.freq == other.freq
                and self.amp == other.amp
                and self.jitter == other.jitter
                and self.color_hex == other.color_hex
            )

        def __hash__(self):
            return hash((self.w, self.h, self.mode, self.freq, self.amp, self.jitter, self.color_hex))

    def _syn_mark_solved(case_id):
        if case_id not in store.synesthesia_solved:
            store.synesthesia_solved = list(store.synesthesia_solved) + [case_id]
            store.synesthesia_hits = len(store.synesthesia_solved)

    def _syn_penalty():
        # Protected floor of 15 so synesthesia never soft-locks the game
        store.harmony = max(15, int(store.harmony) - 10)


label run_synesthesia(case_id="syn_01_saya"):
    python:
        _case = SYNESTHESIA_CASES.get(case_id)
        _prev_qm = store.quick_menu

    if _case is None:
        $ renpy.notify("【系统提示】未找到辨伪关卡：" + str(case_id))
        return "missing"

    $ store.quick_menu = False
    play sound sfx_prism_activate
    $ renpy.music.play(audio.bgm_synesthesia, fadein=0.6, if_changed=True)

    scene expression _case["bg"] with prism_dissolve
    show vignette_overlay
    show gold_dust_overlay

    call screen synesthesia_screen(case_id)
    $ _res = _return

    ## 击破成功演出
    play sound audio.sfx_glass_shatter
    with flash_glass
    $ _syn_mark_solved(case_id)
    if _case["target_id"] == "mirror_shiori":
        $ store.ngp_mirror_awakened = True
        $ unlock_cg("cg_09_mirror_duet")
        $ add_bond("saya", 1)
        $ add_bond("rin", 1)
        $ add_bond("rion", 1)
        $ add_bond("kanade", 1)
    else:
        $ add_bond(_case["target_id"], 1)

    $ _play_dialogue_sequence(_case["success_lines"], stage_pos="right")

    $ store.quick_menu = _prev_qm
    scene expression _case["bg"] with Dissolve(0.25)
    return "success"


screen synesthesia_screen(case_id):
    tag gameplay_synesthesia
    modal True

    $ _case = SYNESTHESIA_CASES[case_id]
    $ _stmts = _case["statements"]

    default selected_idx = 0
    default step = "select_wave"
    default selected_ev = None
    default feedback_msg = ""
    default feedback_err = False

    $ _cur_stmt = _stmts[selected_idx]
    $ _sprite_tag = _case["sprite_shaken"] if step == "present_evidence" else _case["sprite_calm"]
    $ _valid_evs = _case["valid_evidence"]
    $ _has_any_valid = any(ev in evidence_list for ev in _valid_evs)

    ## 1. 顶部暗夜鎏金视音辨伪 HUD
    frame:
        xpos 28
        ypos 16
        xsize 1864
        ysize 74
        padding (24, 10)
        background Frame("gui/frame.png", Borders(24, 14, 24, 14))

        hbox:
            xfill True
            yalign 0.5

            hbox:
                spacing 16
                yalign 0.5
                text "✦ 视音联觉辨伪":
                    font gui.interface_bold_font
                    size 22
                    color gui.ice_cyan_color
                text _case["title"]:
                    font gui.serif_bold_font
                    size 26
                    color gui.gold_bright_color
                frame:
                    padding (14, 4)
                    background Frame("images/ui/btn_selected.png", Borders(14, 4, 14, 4))
                    text ("步骤 1/2：锁定伪音波形" if step == "select_wave" else "步骤 2/2：奏响反证物证"):
                        size 18
                        color gui.gold_bright_color

            hbox:
                xalign 1.0
                yalign 0.5
                spacing 16

                hbox:
                    spacing 10
                    yalign 0.5
                    text "全院共鸣度":
                        size 19
                        color "#D4D8E4"
                    bar value StaticValue(harmony, 100):
                        xsize 200
                        ysize 22
                        yalign 0.5
                    text "[harmony]/100":
                        font gui.latin_serif_bold_font
                        size 20
                        color get_harmony_color()

                textbutton ("物证簿 ({}/{})".format(len(evidence_list), len(EVIDENCE_ORDER))):
                    style "hud_pill_button"
                    action ShowMenu("evidence_screen")

    ## 2. 左侧：被质询少女立绘 + 栞的视音解析盒
    frame:
        xpos 28
        ypos 106
        xsize 490
        ysize 648
        padding (16, 16)
        background Frame("gui/frame.png", Borders(24, 20, 24, 20))

        fixed:
            xfill True
            yfill True
            add _sprite_tag at breath_idle:
                xalign 0.5
                yalign 1.0
                ysize 590
                fit "contain"

            frame:
                xalign 0.5
                yalign 1.0
                yoffset -8
                xsize 420
                ysize 56
                padding (16, 6)
                background Frame("images/ui/namebox_bg.png", Borders(36, 10, 36, 10))
                text _case["target_name"]:
                    font gui.serif_bold_font
                    size 26
                    color gui.gold_bright_color
                    xalign 0.5
                    yalign 0.5

    frame:
        xpos 28
        ypos 768
        xsize 490
        ysize 288
        padding (24, 20)
        background Frame("gui/frame.png", Borders(24, 20, 24, 20))

        vbox:
            spacing 10
            text "✦ 栞的视音直觉":
                font gui.interface_bold_font
                size 21
                color gui.ice_cyan_color

            text _cur_stmt["insight"]:
                size 22
                color "#EDE8DC"
                line_spacing 7

            if feedback_msg:
                null height 4
                frame:
                    xfill True
                    padding (14, 10)
                    background Solid("#3A101CB0" if feedback_err else "#112D3CB0")
                    text feedback_msg:
                        size 19
                        color ("#FFAEBC" if feedback_err else "#C2F3FC")
                        line_spacing 5

    ## 3. 右侧上方：实时动态声波棱镜分析仪 (1354 x 312)
    fixed:
        xpos 538
        ypos 106
        xsize 1354
        ysize 312

        add "images/ui/prism_frame.png":
            xsize 1354
            ysize 312

        $ _stmt_num = selected_idx + 1
        hbox:
            xpos 34
            ypos 18
            xsize 1286
            text "✦ 实时声波频谱棱镜  ·  第 [_stmt_num] 句":
                font gui.interface_bold_font
                size 20
                color gui.ice_cyan_color
            text _cur_stmt["color_label"]:
                xalign 1.0
                font gui.serif_bold_font
                size 21
                color _cur_stmt["color_hex"]

        add SynesthesiaWaveDisplayable(
            width=1286,
            height=226,
            mode=_cur_stmt["mode"],
            freq=_cur_stmt["freq"],
            amp=_cur_stmt["amp"],
            jitter=_cur_stmt["jitter"],
            color_hex=_cur_stmt["color_hex"],
        ):
            xpos 34
            ypos 62

    ## 4. 右侧中部：4 句证词切换区 (1354 x 336)
    vbox:
        xpos 538
        ypos 430
        xsize 1354
        spacing 10

        for _idx, _st in enumerate(_stmts):
            $ _is_sel = (_idx == selected_idx)
            $ _locked_this = (step == "present_evidence" and _idx == _case["lie_idx"])
            button:
                xsize 1354
                ysize 76
                padding (24, 10)
                background Frame(
                    "images/ui/btn_selected.png" if _locked_this else ("images/ui/choice_hover.png" if _is_sel else "images/ui/choice_idle.png"),
                    Borders(48, 12, 48, 12),
                )
                hover_background Frame("images/ui/choice_hover.png", Borders(48, 12, 48, 12))
                sensitive (step == "select_wave" or _locked_this)
                action [
                    SetScreenVariable("selected_idx", _idx),
                    SetScreenVariable("feedback_msg", ""),
                    SetScreenVariable("feedback_err", False),
                ]

                hbox:
                    xfill True
                    yalign 0.5
                    spacing 16

                    frame:
                        xsize 46
                        ysize 36
                        yalign 0.5
                        background Solid(_st["color_hex"] + "33")
                        text ("0{}".format(_idx + 1)):
                            font gui.latin_serif_bold_font
                            size 20
                            color _st["color_hex"]
                            align (0.5, 0.5)

                    text _st["text"]:
                        size 22
                        color ("#FFF5DA" if _is_sel else "#DCD6C8")
                        yalign 0.5
                        xmaximum 1160

                    if _locked_this:
                        text "★ 已锁定":
                            xalign 1.0
                            yalign 0.5
                            font gui.interface_bold_font
                            size 19
                            color "#FF9EAD"

    ## 5. 右侧下方：锁定伪音 / 出示音骸物证反驳区 (1354 x 280)
    frame:
        xpos 538
        ypos 776
        xsize 1354
        ysize 280
        padding (24, 18)
        background Frame("gui/frame.png", Borders(24, 18, 24, 18))

        if step == "select_wave":
            hbox:
                xfill True
                yfill True
                spacing 24

                vbox:
                    yalign 0.5
                    spacing 10
                    xmaximum 820
                    text "✦ 第一步：捕捉不协调的伪音波形":
                        font gui.serif_bold_font
                        size 28
                        color gui.gold_bright_color
                    text "逐句点击上方证词以观察实时棱镜频谱。真正的谎言会激发剧烈的锯齿震颤与刺眼色偏；锁定目标语句后即可进入反证阶段。":
                        size 21
                        color "#CBD2E0"
                        line_spacing 7

                vbox:
                    xalign 1.0
                    yalign 0.5
                    spacing 12
                    textbutton "✦ 锁定此句伪音":
                        xsize 400
                        ysize 72
                        background Frame("images/ui/btn_selected.png", Borders(24, 10, 24, 10))
                        hover_background Frame("images/ui/choice_hover.png", Borders(42, 10, 42, 10))
                        text_font gui.interface_bold_font
                        text_size 24
                        text_idle_color "#FFF5D6"
                        text_hover_color "#C2F3FC"
                        text_xalign 0.5
                        text_yalign 0.5
                        action If(
                            selected_idx == _case["lie_idx"],
                            [
                                Play("sound", audio.sfx_prism_activate),
                                SetScreenVariable("step", "present_evidence"),
                                SetScreenVariable("feedback_msg", "✓ 已精准捕捉异常伪音！请从右侧物证栏选择击破谎言的音骸。"),
                                SetScreenVariable("feedback_err", False),
                            ],
                            [
                                Play("sound", audio.sfx_bell_wrong),
                                Function(_syn_penalty),
                                SetScreenVariable("feedback_msg", _case["hint_wrong_wave"]),
                                SetScreenVariable("feedback_err", True),
                            ],
                        )

        else:
            hbox:
                xfill True
                yfill True
                spacing 20

                ## 左侧可选音骸物证网格
                vbox:
                    xsize 890
                    spacing 8
                    text "✦ 第二步：选择击破该伪音的音骸物证（点击选取）":
                        font gui.interface_bold_font
                        size 20
                        color gui.ice_cyan_color

                    viewport:
                        xsize 890
                        ysize 206
                        scrollbars "vertical"
                        mousewheel True
                        draggable True

                        vpgrid:
                            cols 3
                            spacing 10
                            for _eid in evidence_list:
                                $ _ev = EVIDENCE_DB[_eid]
                                $ _e_sel = (selected_ev == _eid)
                                button:
                                    xsize 282
                                    ysize 74
                                    padding (10, 8)
                                    background Frame(
                                        "images/ui/evidence_card_hover.png" if _e_sel else "images/ui/evidence_card_idle.png",
                                        Borders(16, 10, 16, 10),
                                    )
                                    hover_background Frame("images/ui/evidence_card_hover.png", Borders(16, 10, 16, 10))
                                    action SetScreenVariable("selected_ev", _eid)

                                    hbox:
                                        spacing 10
                                        yalign 0.5
                                        add _ev["icon"]:
                                            xsize 52
                                            ysize 52
                                        text _ev["name"]:
                                            size 18
                                            color ("#C2F3FC" if _e_sel else "#EAE4D6")
                                            yalign 0.5
                                            xmaximum 200

                            if not _has_any_valid:
                                button:
                                    xsize 282
                                    ysize 74
                                    padding (10, 8)
                                    background Frame("images/ui/evidence_card_hover.png", Borders(16, 10, 16, 10))
                                    action SetScreenVariable("selected_ev", "__intuition_fork__")
                                    hbox:
                                        spacing 10
                                        yalign 0.5
                                        add "images/items/ev_01.png":
                                            xsize 52
                                            ysize 52
                                        text "银音叉直觉共鸣":
                                            size 18
                                            color gui.gold_bright_color
                                            yalign 0.5

                ## 右侧选中物证预览与奏响反证按钮
                vbox:
                    xsize 396
                    yfill True
                    spacing 8

                    if selected_ev == "__intuition_fork__":
                        text "银音叉直觉共鸣":
                            font gui.serif_bold_font
                            size 22
                            color gui.gold_bright_color
                        text "以440Hz纯银音叉直接震碎眼前的伪音波形，触发强行突破。":
                            size 17
                            color "#C8D0DF"
                            ysize 78
                    elif selected_ev and selected_ev in EVIDENCE_DB:
                        $ _sev = EVIDENCE_DB[selected_ev]
                        text _sev["name"]:
                            font gui.serif_bold_font
                            size 22
                            color gui.gold_bright_color
                        text _sev["summary"]:
                            size 17
                            color "#C8D0DF"
                            ysize 78
                    else:
                        text "尚未选择物证":
                            font gui.serif_bold_font
                            size 22
                            color "#8A92A6"
                        text "请从左侧点击一件与当前谎言矛盾的音骸物证。":
                            size 17
                            color "#9AA2B4"
                            ysize 78

                    hbox:
                        spacing 10
                        yalign 1.0
                        textbutton "✦ 奏响反证":
                            xsize 246
                            ysize 58
                            background Frame("images/ui/btn_selected.png", Borders(20, 8, 20, 8))
                            hover_background Frame("images/ui/choice_hover.png", Borders(32, 8, 32, 8))
                            insensitive_background Frame("gui/button/insensitive_background.png", Borders(20, 8, 20, 8))
                            sensitive (selected_ev is not None)
                            text_font gui.interface_bold_font
                            text_size 21
                            text_idle_color "#FFF5D6"
                            text_hover_color "#C2F3FC"
                            text_xalign 0.5
                            text_yalign 0.5
                            action If(
                                selected_ev in _valid_evs or selected_ev == "__intuition_fork__",
                                [
                                    Play("sound", audio.sfx_objection),
                                    Return(("success", selected_ev)),
                                ],
                                [
                                    Play("sound", audio.sfx_bell_wrong),
                                    Function(_syn_penalty),
                                    SetScreenVariable("feedback_msg", _case["hint_wrong_ev"]),
                                    SetScreenVariable("feedback_err", True),
                                ],
                            )

                        textbutton "← 重选":
                            xsize 132
                            ysize 58
                            background Frame("images/ui/btn_idle.png", Borders(18, 8, 18, 8))
                            hover_background Frame("images/ui/btn_hover.png", Borders(18, 8, 18, 8))
                            text_size 19
                            text_idle_color "#D4D8E4"
                            text_hover_color "#C2F3FC"
                            text_xalign 0.5
                            text_yalign 0.5
                            action [
                                SetScreenVariable("step", "select_wave"),
                                SetScreenVariable("selected_ev", None),
                                SetScreenVariable("feedback_msg", ""),
                                SetScreenVariable("feedback_err", False),
                            ]

    key "game_menu" action ShowMenu("preferences")
