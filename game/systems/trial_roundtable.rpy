## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 玩法三：审诗圆桌多阶段质证与动态天平系统（Roundtable Poetic Audit）

init python:
    def _trial_calc_tilt(harm, recent_hit=False):
        """Compute gothic scale beam tilt angle in degrees [-20, 20]."""
        base = -(100.0 - float(harm)) * 0.22
        if recent_hit:
            base += 8.0
        return max(-20.0, min(20.0, base))

    def _trial_pan_y(tilt_deg, side="left"):
        """Vertical offset for left/right hanging scale pan matching rotated beam hook."""
        import math
        rad = math.radians(tilt_deg)
        # Positive rotate tilts right end down, left end up in Ren'Py screen coords
        dy = math.sin(rad) * 157.0
        if side == "left":
            return int(round(56 - dy))
        return int(round(56 + dy))

    def _trial_pan_x(tilt_deg, side="left"):
        import math
        rad = math.radians(tilt_deg)
        dx = math.cos(rad) * 157.0
        if side == "left":
            return int(round(230 - dx))
        return int(round(230 + dx))


## 反驳成功「此音失调！」短暂演出层
screen trial_objection_banner(title_text="此音失调！"):
    zorder 180
    frame at ui_panel_appear:
        xalign 0.5
        yalign 0.44
        xsize 1100
        ysize 170
        padding (40, 24)
        background Frame("images/ui/choice_hover.png", Borders(64, 16, 64, 16))
        vbox:
            xalign 0.5
            yalign 0.5
            spacing 6
            text "✦ OBJECTION · 审诗反驳成立 ✦":
                font gui.latin_serif_bold_font
                size 22
                color gui.ice_cyan_color
                xalign 0.5
            text title_text:
                font gui.serif_bold_font
                size 42
                color gui.gold_bright_color
                xalign 0.5
                outlines [(3, "#05070DF0", 0, 2)]
    timer 1.5 action Hide("trial_objection_banner")


label run_trial(trial_id="trial_act1"):
    python:
        _trial = TRIAL_ROUNDS.get(trial_id)
        _prev_qm = store.quick_menu

    if _trial is None:
        $ renpy.notify("【系统提示】未找到审诗配置：" + str(trial_id))
        return "passed"

    $ store.quick_menu = False
    $ store.current_location = _trial["title"]

    python:
        _bgm_asset = getattr(audio, _trial.get("bgm", "bgm_trial_debate"), audio.bgm_trial_debate)
        renpy.music.play(_bgm_asset, fadein=0.7, if_changed=True)

    scene bg_roundtable_trial with trial_swipe
    show vignette_overlay
    show gold_dust_overlay

    $ _r_idx = 0
    $ _s_idx = 0
    $ _recent_hit = False
    $ _round_count = len(_trial["rounds"])
    $ _score_acc = 0

    label .round_loop:
        if _r_idx >= _round_count:
            jump .trial_complete

        $ _cur_round = _trial["rounds"][_r_idx]
        call screen trial_roundtable_screen(trial_id, _r_idx, _s_idx, _recent_hit)
        $ _act = _return
        $ _recent_hit = False

        if _act and _act[0] == "press":
            $ _s_idx = _act[1]
            $ _stmt_obj = _cur_round["statements"][_s_idx]
            play sound audio.sfx_gavel
            $ _play_dialogue_sequence(_stmt_obj.get("press_lines", []), stage_pos="right")
            jump .round_loop

        elif _act and _act[0] == "rebuttal_ok":
            $ _pick_id = _act[1]
            $ _used_stmt = _act[2]
            $ _bonus = 15 if _used_stmt == _cur_round.get("weak_idx", 0) else 10
            $ _score_acc += _bonus
            $ change_harmony(5)
            $ _recent_hit = True

            play sound audio.sfx_objection
            show screen trial_objection_banner(_cur_round.get("objection_title", "此音失调！"))
            with flash_glass
            pause 0.9
            hide screen trial_objection_banner

            $ _play_dialogue_sequence(_cur_round.get("success_lines", []), stage_pos="right")

            if _cur_round.get("reward_evidence"):
                $ add_evidence(_cur_round["reward_evidence"])

            $ _r_idx += 1
            $ _s_idx = 0
            jump .round_loop

        elif _act and _act[0] == "rebuttal_wrong":
            $ _s_idx = _act[2]
            play sound audio.sfx_gavel
            $ change_harmony(-15)
            with flash_crimson
            $ renpy.show("bg_roundtable_trial", at_list=[shake_hit])
            play sound audio.sfx_bell_wrong

            shiori thinking "不对……这个论据还不足以撼动眼前的证言。"
            $ _hint_msg = _cur_round.get("hint", "再仔细追问每一句证词的细节吧。")
            rin serious "提示：[_hint_msg]"

            if harmony <= 0:
                $ store.last_trial_passed = False
                if trial_id == "trial_act1":
                    $ store.trial1_score = _score_acc
                else:
                    $ store.trial2_score = _score_acc
                $ store.quick_menu = _prev_qm
                return "failed"

            jump .round_loop

    label .trial_complete:
        if trial_id == "trial_act1":
            $ store.trial1_score = _score_acc
        else:
            $ store.trial2_score = _score_acc

        $ store.last_trial_passed = (harmony > 20)
        $ store.quick_menu = _prev_qm
        scene bg_roundtable_trial with Dissolve(0.3)

        if harmony <= 20:
            return "failed"
        return "passed"


screen trial_roundtable_screen(trial_id, round_idx, init_stmt_idx=0, recent_hit=False):
    tag gameplay_trial
    modal True

    $ _trial = TRIAL_ROUNDS[trial_id]
    $ _rounds = _trial["rounds"]
    $ _rnd = _rounds[round_idx]
    $ _stmts = _rnd["statements"]
    $ _stmt_count = len(_stmts)

    default stmt_idx = init_stmt_idx
    default show_tray = False
    default show_hint_box = False
    default selected_pick = None

    $ _safe_idx = max(0, min(_stmt_count - 1, stmt_idx))
    $ _cur_stmt = _stmts[_safe_idx]
    $ _tilt = _trial_calc_tilt(harmony, recent_hit)
    $ _lpan_x = _trial_pan_x(_tilt, "left")
    $ _lpan_y = _trial_pan_y(_tilt, "left")
    $ _rpan_x = _trial_pan_x(_tilt, "right")
    $ _rpan_y = _trial_pan_y(_tilt, "right")

    $ _valid_evs = _rnd.get("valid_evidence", [])
    $ _suspect_picks = _rnd.get("allow_suspect_pick", [])
    $ _valid_suspect_ids = [s["id"] for s in _suspect_picks]
    $ _has_solution = any(ev in evidence_list for ev in _valid_evs) or bool(_suspect_picks)

    ## 1. 顶部左卡：轮次进度与主题 (x=28..640, y=14..166)
    frame:
        xpos 28
        ypos 14
        xsize 612
        ysize 152
        padding (22, 14)
        background Frame("gui/frame.png", Borders(24, 16, 24, 16))
        vbox:
            spacing 6
            hbox:
                spacing 12
                text "✦ 审诗圆桌":
                    font gui.interface_bold_font
                    size 20
                    color gui.ice_cyan_color
                text ("第 {} / {} 轮".format(round_idx + 1, len(_rounds))):
                    font gui.latin_serif_bold_font
                    size 20
                    color gui.gold_bright_color
            text _rnd["round_title"]:
                font gui.serif_bold_font
                size 24
                color gui.gold_bright_color
            text _rnd["prompt"]:
                size 18
                color "#D2D8E4"
                line_spacing 4

    ## 2. 顶部中央：动态哥特审诗天平 (x=730..1190, y=10..238)
    fixed:
        xpos 730
        ypos 8
        xsize 460
        ysize 232

        add Transform("images/ui/scale_pillar.png", xsize=88, ysize=198):
            xpos 230
            ypos 24
            xanchor 0.5

        add Transform("images/ui/scale_beam.png", xsize=352, ysize=88) at scale_beam_tilt(_tilt):
            xpos 230
            ypos 54

        add Transform("images/ui/scale_pan.png", xsize=82, ysize=99):
            xpos _lpan_x
            ypos _lpan_y
            xanchor 0.5
            yanchor 0.0

        add Transform("images/ui/scale_pan.png", xsize=82, ysize=99):
            xpos _rpan_x
            ypos _rpan_y
            xanchor 0.5
            yanchor 0.0

    ## 3. 顶部右卡：全院共鸣度条 & 快捷功能 (x=1280..1892, y=14..166)
    frame:
        xpos 1280
        ypos 14
        xsize 612
        ysize 152
        padding (22, 14)
        background Frame("gui/frame.png", Borders(24, 16, 24, 16))
        vbox:
            spacing 12
            hbox:
                xfill True
                text "全院共鸣度（心音稳定天平）":
                    size 20
                    color "#D8DCE8"
                    yalign 0.5
                text "[harmony] / 100":
                    font gui.latin_serif_bold_font
                    size 24
                    color get_harmony_color()
                    xalign 1.0

            bar value StaticValue(harmony, 100):
                xfill True
                ysize 24

            hbox:
                spacing 12
                xalign 1.0
                textbutton ("✦ 隐藏提示" if show_hint_box else "✦ 轮次提示"):
                    style "hud_pill_button"
                    action ToggleScreenVariable("show_hint_box")
                textbutton ("物证簿 ({}/{})".format(len(evidence_list), len(EVIDENCE_ORDER))):
                    style "hud_pill_button"
                    action ShowMenu("evidence_screen")
                textbutton "系统":
                    style "hud_pill_button"
                    action ShowMenu("preferences")

    ## 4. 中央左侧：发言少女立绘框 (x=28..532, y=184..702)
    frame:
        xpos 28
        ypos 184
        xsize 504
        ysize 518
        padding (14, 14)
        background Frame("gui/frame.png", Borders(24, 18, 24, 18))

        fixed:
            xfill True
            yfill True
            $ _spk_id = _rnd["speaker"]
            $ _spk_img = ("shiori awaken" if _spk_id == "mirror_shiori" else "{} {}".format(_spk_id, _rnd["sprite_expr"]))
            add _spk_img at breath_idle:
                xalign 0.5
                yalign 1.0
                ysize 470
                fit "contain"

            frame:
                xalign 0.5
                yalign 1.0
                yoffset -4
                xsize 410
                ysize 56
                padding (16, 6)
                background Frame("images/ui/namebox_bg.png", Borders(36, 10, 36, 10))
                text _rnd["speaker_name"]:
                    font gui.serif_bold_font
                    size 26
                    color gui.gold_bright_color
                    xalign 0.5
                    yalign 0.5

    ## 5. 中央右侧：证言条幅与四大质证操作 (x=556..1892, y=246..702)
    frame:
        xpos 556
        ypos 246
        xsize 1336
        ysize 456
        padding (28, 22)
        background Frame("images/ui/panel_dark.png", Borders(42, 36, 42, 36))

        vbox:
            xfill True
            yfill True
            spacing 16

            ## 证言页签条
            hbox:
                spacing 12
                text "当前证言序列：":
                    size 20
                    color gui.ice_cyan_color
                    yalign 0.5
                for _i in range(_stmt_count):
                    $ _is_cur = (_i == _safe_idx)
                    textbutton ("证词 {}".format(_i + 1)):
                        ysize 42
                        xpadding 20
                        background Frame("images/ui/btn_selected.png" if _is_cur else "images/ui/btn_idle.png", Borders(16, 6, 16, 6))
                        hover_background Frame("images/ui/btn_hover.png", Borders(16, 6, 16, 6))
                        text_size 19
                        text_idle_color (gui.gold_bright_color if _is_cur else "#A8B0C2")
                        text_hover_color "#C2F3FC"
                        text_xalign 0.5
                        text_yalign 0.5
                        action SetScreenVariable("stmt_idx", _i)

            ## 证词大字框
            frame:
                xfill True
                ysize 236
                padding (28, 22)
                background Frame("gui/frame.png", Borders(24, 18, 24, 18))
                vbox:
                    yalign 0.5
                    spacing 14
                    text _cur_stmt["text"]:
                        font gui.text_font
                        size 31
                        color "#F4EFE2"
                        line_spacing 12

                    hbox:
                        spacing 12
                        text "✧ 关键焦段：":
                            size 19
                            color gui.gold_color
                            yalign 0.5
                        frame:
                            padding (14, 5)
                            background Solid("#183248CC")
                            text _cur_stmt["keyword"]:
                                font gui.interface_bold_font
                                size 19
                                color gui.ice_cyan_color

            ## 四大核心审诗交互动作
            hbox:
                xfill True
                spacing 16

                textbutton "◀ 上一句":
                    xsize 210
                    ysize 64
                    background Frame("images/ui/btn_idle.png", Borders(20, 8, 20, 8))
                    hover_background Frame("images/ui/btn_hover.png", Borders(20, 8, 20, 8))
                    text_size 22
                    text_idle_color "#E2DDD0"
                    text_hover_color "#C2F3FC"
                    text_xalign 0.5
                    text_yalign 0.5
                    action SetScreenVariable("stmt_idx", (_safe_idx - 1) % _stmt_count)

                textbutton "下一句 ▶":
                    xsize 210
                    ysize 64
                    background Frame("images/ui/btn_idle.png", Borders(20, 8, 20, 8))
                    hover_background Frame("images/ui/btn_hover.png", Borders(20, 8, 20, 8))
                    text_size 22
                    text_idle_color "#E2DDD0"
                    text_hover_color "#C2F3FC"
                    text_xalign 0.5
                    text_yalign 0.5
                    action SetScreenVariable("stmt_idx", (_safe_idx + 1) % _stmt_count)

                textbutton "✧ 追问细节":
                    xsize 340
                    ysize 64
                    background Frame("images/ui/btn_idle.png", Borders(22, 8, 22, 8))
                    hover_background Frame("images/ui/btn_hover.png", Borders(22, 8, 22, 8))
                    text_font gui.interface_bold_font
                    text_size 23
                    text_idle_color gui.ice_cyan_color
                    text_hover_color "#FFFFFF"
                    text_xalign 0.5
                    text_yalign 0.5
                    action Return(("press", _safe_idx))

                textbutton ("✦ 收起托盘" if show_tray else "✦ 出示音骸物证反驳"):
                    xsize 468
                    ysize 64
                    background Frame("images/ui/btn_selected.png", Borders(24, 10, 24, 10))
                    hover_background Frame("images/ui/choice_hover.png", Borders(40, 10, 40, 10))
                    text_font gui.interface_bold_font
                    text_size 24
                    text_idle_color "#FFF5D6"
                    text_hover_color "#C2F3FC"
                    text_xalign 0.5
                    text_yalign 0.5
                    action ToggleScreenVariable("show_tray")

    ## 6. 下方区域：默认显示提示/指引，打开反驳托盘时平滑切换为暗夜鎏金物证托盘 (x=28..1892, y=716..1060)
    if not show_tray:
        frame:
            xpos 28
            ypos 716
            xsize 1864
            ysize 344
            padding (32, 24)
            background Frame("images/ui/panel_dark.png", Borders(42, 36, 42, 36))

            vbox:
                spacing 14
                hbox:
                    spacing 12
                    text "✦ 审诗圆桌指引":
                        font gui.serif_bold_font
                        size 26
                        color gui.gold_bright_color
                    text "·  可先用【追问细节】套出对方破绽与隐含信息，再点击【出示音骸物证反驳】打开证据托盘。":
                        size 21
                        color "#BAC2D4"
                        yalign 0.5

                if show_hint_box:
                    frame:
                        xfill True
                        padding (22, 16)
                        background Frame("gui/frame.png", Borders(20, 14, 20, 14))
                        vbox:
                            spacing 6
                            text "✧ 同伴共鸣提示：":
                                font gui.interface_bold_font
                                size 20
                                color gui.ice_cyan_color
                            text _rnd.get("hint", "请仔细检视当前证言与手头音骸的矛盾。"):
                                size 22
                                color "#F0ECE2"
                                line_spacing 8
                else:
                    frame:
                        xfill True
                        padding (22, 16)
                        background Solid("#0D1322B8")
                        vbox:
                            spacing 6
                            text "当前审诗焦段：":
                                size 19
                                color gui.gold_color
                            text _rnd["prompt"]:
                                size 24
                                color "#EDE8DC"
                            text "提示：若在关键轮次连续误判导致共鸣度跌破 20，审诗天平将面临失衡崩毁风险。随时可点击右上角【轮次提示】免费获取指引。":
                                size 18
                                color "#8F99AD"

    else:
        frame at ui_panel_appear:
            xpos 28
            ypos 716
            xsize 1864
            ysize 344
            padding (26, 18)
            background Frame("images/ui/panel_dark.png", Borders(42, 36, 42, 36))

            hbox:
                xfill True
                yfill True
                spacing 24

                ## 左侧：物证 & 推理指认卡片列表
                vbox:
                    xsize 1280
                    spacing 8
                    text "✦ 请选择用于反驳当前证言的【音骸物证】或【推理指认】：":
                        font gui.interface_bold_font
                        size 20
                        color gui.ice_cyan_color

                    viewport:
                        xsize 1280
                        ysize 268
                        scrollbars "vertical"
                        mousewheel True
                        draggable True

                        vpgrid:
                            cols 3
                            spacing 12

                            ## 轮次专属推理/指认卡片（如有）
                            for _sp in _suspect_picks:
                                $ _sp_sel = (selected_pick == _sp["id"])
                                button:
                                    xsize 408
                                    ysize 84
                                    padding (14, 10)
                                    background Frame(
                                        "images/ui/btn_selected.png" if _sp_sel else "images/ui/choice_idle.png",
                                        Borders(24, 12, 24, 12),
                                    )
                                    hover_background Frame("images/ui/choice_hover.png", Borders(24, 12, 24, 12))
                                    action SetScreenVariable("selected_pick", _sp["id"])
                                    hbox:
                                        spacing 12
                                        yalign 0.5
                                        text "❖":
                                            size 28
                                            color gui.gold_bright_color
                                            yalign 0.5
                                        text _sp["name"]:
                                            font gui.interface_bold_font
                                            size 20
                                            color ("#C2F3FC" if _sp_sel else gui.gold_bright_color)
                                            yalign 0.5
                                            xmaximum 330

                            ## 玩家收集的音骸物证卡片
                            for _eid in evidence_list:
                                $ _ev = EVIDENCE_DB[_eid]
                                $ _e_sel = (selected_pick == _eid)
                                button:
                                    xsize 408
                                    ysize 84
                                    padding (12, 10)
                                    background Frame(
                                        "images/ui/evidence_card_hover.png" if _e_sel else "images/ui/evidence_card_idle.png",
                                        Borders(16, 10, 16, 10),
                                    )
                                    hover_background Frame("images/ui/evidence_card_hover.png", Borders(16, 10, 16, 10))
                                    action SetScreenVariable("selected_pick", _eid)
                                    hbox:
                                        spacing 12
                                        yalign 0.5
                                        add _ev["icon"]:
                                            xsize 58
                                            ysize 58
                                        text _ev["name"]:
                                            size 20
                                            color ("#C2F3FC" if _e_sel else "#EAE4D6")
                                            yalign 0.5
                                            xmaximum 300

                            if not _has_solution:
                                button:
                                    xsize 408
                                    ysize 84
                                    padding (12, 10)
                                    background Frame("images/ui/btn_selected.png", Borders(16, 10, 16, 10))
                                    action SetScreenVariable("selected_pick", "__trial_fallback__")
                                    hbox:
                                        spacing 12
                                        yalign 0.5
                                        add "images/items/ev_01.png":
                                            xsize 58
                                            ysize 58
                                        text "音叉声波直觉推演":
                                            size 20
                                            color gui.gold_bright_color
                                            yalign 0.5

                ## 右侧：选中卡片详情与提交确认
                frame:
                    xsize 508
                    yfill True
                    padding (22, 18)
                    background Frame("gui/frame.png", Borders(20, 16, 20, 16))
                    vbox:
                        yfill True
                        spacing 10

                        if selected_pick in EVIDENCE_DB:
                            $ _pev = EVIDENCE_DB[selected_pick]
                            text _pev["name"]:
                                font gui.serif_bold_font
                                size 24
                                color gui.gold_bright_color
                            text ("分类：{}  ·  {}".format(_pev["category"], _pev["location"])):
                                size 17
                                color gui.ice_cyan_color
                            text _pev["summary"]:
                                size 19
                                color "#E6E2D6"
                                line_spacing 6
                        elif selected_pick in _valid_suspect_ids:
                            $ _psp = [s for s in _suspect_picks if s["id"] == selected_pick][0]
                            text _psp["name"]:
                                font gui.serif_bold_font
                                size 23
                                color gui.gold_bright_color
                            text _psp["desc"]:
                                size 19
                                color "#E6E2D6"
                                line_spacing 6
                        elif selected_pick == "__trial_fallback__":
                            text "音叉声波直觉推演":
                                font gui.serif_bold_font
                                size 23
                                color gui.gold_bright_color
                            text "以随身纯银音叉验证当前矛盾的声学逻辑。":
                                size 19
                                color "#E6E2D6"
                        else:
                            text "请选择反驳依据":
                                font gui.serif_bold_font
                                size 23
                                color "#8C95A8"
                            text "从左侧选择音骸物证或推理指认，再点击下方按钮提出异议。":
                                size 19
                                color "#9AA2B4"
                                line_spacing 6

                        hbox:
                            yalign 1.0
                            spacing 12
                            $ _is_correct_pick = (
                                selected_pick in _valid_evs
                                or selected_pick in _valid_suspect_ids
                                or selected_pick == "__trial_fallback__"
                            )
                            textbutton "✦ 此音失调！确认反驳":
                                xsize 316
                                ysize 58
                                background Frame("images/ui/btn_selected.png", Borders(20, 8, 20, 8))
                                hover_background Frame("images/ui/choice_hover.png", Borders(32, 8, 32, 8))
                                insensitive_background Frame("gui/button/insensitive_background.png", Borders(20, 8, 20, 8))
                                sensitive (selected_pick is not None)
                                text_font gui.interface_bold_font
                                text_size 21
                                text_idle_color "#FFF5D6"
                                text_hover_color "#C2F3FC"
                                text_xalign 0.5
                                text_yalign 0.5
                                action If(
                                    _is_correct_pick,
                                    Return(("rebuttal_ok", selected_pick, _safe_idx)),
                                    Return(("rebuttal_wrong", selected_pick, _safe_idx)),
                                )

                            textbutton "取消":
                                xsize 132
                                ysize 58
                                background Frame("images/ui/btn_idle.png", Borders(16, 8, 16, 8))
                                hover_background Frame("images/ui/btn_hover.png", Borders(16, 8, 16, 8))
                                text_size 20
                                text_idle_color "#D4D8E4"
                                text_hover_color "#C2F3FC"
                                text_xalign 0.5
                                text_yalign 0.5
                                action [
                                    SetScreenVariable("show_tray", False),
                                    SetScreenVariable("selected_pick", None),
                                ]

    key "game_menu" action ShowMenu("preferences")
