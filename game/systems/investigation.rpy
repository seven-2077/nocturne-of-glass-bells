## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 玩法一：自由点触搜证系统（Investigation System）

label run_investigation(scene_key="inv_act1_chapel"):
    python:
        _sc = INVESTIGATION_SCENES.get(scene_key)
        _prev_qm = store.quick_menu

    if _sc is None:
        $ renpy.notify("【系统提示】未找到调查场景配置：" + str(scene_key))
        return

    $ store.quick_menu = False
    $ store.current_location = _sc["title"]

    python:
        _bgm_name = _sc.get("bgm", "bgm_investigation")
        _bgm_asset = getattr(audio, _bgm_name, audio.bgm_investigation)
        renpy.music.play(_bgm_asset, fadein=0.8, if_changed=True)

    scene expression _sc["bg"] with Dissolve(0.35)
    if _sc.get("overlay"):
        show expression _sc["overlay"]
    show vignette_overlay

    label .inv_loop:
        call screen investigation_screen(scene_key)
        $ _act = _return

        if _act and _act[0] == "inspect":
            $ _hs = _act[1]
            $ _first_time = not _is_hotspot_checked(scene_key, _hs["id"])
            $ _mark_hotspot_checked(scene_key, _hs["id"])

            if _hs.get("label") and renpy.has_label(_hs["label"]):
                call expression _hs["label"]
            else:
                $ _play_dialogue_sequence(_hs.get("lines", []), stage_pos="right")

            if _first_time:
                if _hs.get("evidence"):
                    $ add_evidence(_hs["evidence"])
                if _hs.get("bond"):
                    $ add_bond(_hs["bond"][0], _hs["bond"][1])

            jump .inv_loop

    ## 结束调查，平滑恢复正常演出界面
    $ store.quick_menu = _prev_qm
    scene expression _sc["bg"] with Dissolve(0.25)
    return


screen investigation_screen(scene_key):
    tag gameplay_investigation
    modal True

    $ _sc = INVESTIGATION_SCENES.get(scene_key, {})
    $ _req_done, _req_total, _all_done, _all_total = _count_scene_progress(scene_key)
    $ _can_finish = (_req_done >= _req_total)

    default hovered_hs = None
    default show_hint_pin = False

    ## 1. 场景点触热区层（1920x1080 精准布局）
    for _hs in _sc.get("hotspots", []):
        $ _hx, _hy = _hs["pos"]
        $ _is_chk = _is_hotspot_checked(scene_key, _hs["id"])
        $ _is_req = _hs.get("required", True)

        if not _is_chk:
            imagebutton:
                xpos _hx
                ypos _hy
                anchor (0.5, 0.5)
                idle "images/ui/hotspot_ring.png"
                hover "images/ui/hotspot_ring.png"
                at hotspot_pulse
                hovered SetScreenVariable("hovered_hs", _hs)
                unhovered SetScreenVariable("hovered_hs", None)
                action Return(("inspect", _hs))
        else:
            imagebutton:
                xpos _hx
                ypos _hy
                anchor (0.5, 0.5)
                idle Transform("images/ui/hotspot_checked.png", alpha=0.80)
                hover "images/ui/hotspot_checked.png"
                hovered SetScreenVariable("hovered_hs", _hs)
                unhovered SetScreenVariable("hovered_hs", None)
                action Return(("inspect", _hs))

        if show_hint_pin and _is_req and not _is_chk:
            frame:
                xpos _hx
                ypos (_hy - 68)
                xanchor 0.5
                yanchor 1.0
                padding (14, 5)
                background Frame("images/ui/btn_selected.png", Borders(18, 6, 18, 6))
                text "★ 关键线索":
                    font gui.interface_bold_font
                    size 18
                    color gui.gold_bright_color

        ## 触屏 / 常驻热区名称标签（Android 触摸端或开启 touch_labels 时显示）
        if (renpy.variant("touch") or getattr(persistent, "touch_labels", False)) and hovered_hs != _hs:
            $ _t_lbl = _hs.get("name", "")
            if _t_lbl:
                frame:
                    xpos max(120, min(1800, _hx))
                    ypos (_hy + 56 if _hy < 900 else _hy - 62)
                    xanchor 0.5
                    yanchor (0.0 if _hy < 900 else 1.0)
                    padding (12, 4)
                    background Solid("#0D0A1CE0")
                    text "[_t_lbl]":
                        font gui.interface_bold_font
                        size 17
                        color (gui.gold_color if _is_chk else gui.cyan_bright_color)
                        outlines [(1, "#05040B", 0, 0)]

    ## 2. 热区悬停浮标提示（自动钳位防止越界与遮挡 HUD）
    if hovered_hs is not None:
        $ _tx = max(210, min(1710, hovered_hs["pos"][0]))
        $ _ty = hovered_hs["pos"][1] - 78
        if _ty < 145:
            $ _ty = hovered_hs["pos"][1] + 84
        $ _h_chk = _is_hotspot_checked(scene_key, hovered_hs["id"])
        $ _h_req = hovered_hs.get("required", True)

        frame:
            xpos _tx
            ypos _ty
            xanchor 0.5
            yanchor 0.5
            padding (22, 12)
            background Frame("images/ui/namebox_bg.png", Borders(36, 10, 36, 10))
            vbox:
                spacing 4
                xalign 0.5
                text hovered_hs["name"]:
                    font gui.serif_bold_font
                    size 24
                    color gui.gold_bright_color
                    xalign 0.5
                if _h_chk:
                    text "✓ 已调查（点击可再次检视）":
                        size 17
                        color "#9FC2D4"
                        xalign 0.5
                elif _h_req:
                    text "★ 关键线索 ・ 点击调查":
                        size 17
                        color gui.ice_cyan_color
                        xalign 0.5
                else:
                    text "✧ 环境细节 ・ 点击观察":
                        size 17
                        color "#D4AF6A"
                        xalign 0.5

    ## 3. 顶部暗夜鎏金搜证 HUD（高度 76px，不遮挡中景核心热区）
    frame:
        xpos 28
        ypos 18
        xsize 1864
        ysize 78
        padding (24, 10)
        background Frame("gui/frame.png", Borders(24, 14, 24, 14))

        hbox:
            xfill True
            yalign 0.5

            hbox:
                spacing 20
                yalign 0.5

                vbox:
                    spacing 2
                    text _sc.get("title", "现场调查"):
                        font gui.serif_bold_font
                        size 26
                        color gui.gold_bright_color
                    text "关键线索：[_req_done]/[_req_total]   ·   全部探索：[_all_done]/[_all_total]":
                        size 18
                        color (gui.ice_cyan_color if _can_finish else "#C4C9D6")

            hbox:
                xalign 1.0
                yalign 0.5
                spacing 12

                textbutton ("✦ 隐藏指引" if show_hint_pin else "✦ 线索指引"):
                    style "hud_pill_button"
                    action ToggleScreenVariable("show_hint_pin")

                $ _ev_txt = ("物证簿 ({}/{}){}".format(len(evidence_list), len(EVIDENCE_ORDER), " •" if evidence_new_flag else ""))
                textbutton _ev_txt:
                    style "hud_pill_button"
                    action ShowMenu("evidence_screen")

                textbutton "心律档案":
                    style "hud_pill_button"
                    action ShowMenu("bond_screen")

                textbutton "系统菜单":
                    style "hud_pill_button"
                    action ShowMenu("preferences")

                if _can_finish:
                    textbutton "✦ 结束调查・推进剧情":
                        ysize 48
                        xpadding 26
                        background Frame("images/ui/btn_selected.png", Borders(22, 8, 22, 8))
                        hover_background Frame("images/ui/choice_hover.png", Borders(42, 8, 42, 8))
                        text_font gui.interface_bold_font
                        text_size 21
                        text_idle_color "#FFF5D6"
                        text_hover_color "#C2F3FC"
                        action Return(("finish", None))
                else:
                    textbutton ("尚余 {} 处关键线索".format(_req_total - _req_done)):
                        ysize 48
                        xpadding 24
                        background Frame("gui/button/insensitive_background.png", Borders(22, 8, 22, 8))
                        text_size 19
                        text_color "#7B8294"
                        action NullAction()

    ## 4. 底部引导信息条
    frame:
        xalign 0.5
        yalign 1.0
        yoffset -20
        xsize 1380
        padding (32, 12)
        background Frame("images/ui/choice_idle.png", Borders(64, 10, 64, 10))
        hbox:
            xalign 0.5
            spacing 14
            text "✦":
                color gui.ice_cyan_color
                size 22
                yalign 0.5
            if _can_finish:
                text "关键线索已收集齐备！可继续调查遗漏细节，或点击右上角【结束调查・推进剧情】。":
                    size 21
                    color "#E8F6FC"
                    yalign 0.5
            else:
                text _sc.get("subtitle", "点击场景中的琉璃罗盘光环搜集线索，悬停可预览调查点名称。"):
                    size 21
                    color "#DDD6C8"
                    yalign 0.5

    key "game_menu" action ShowMenu("preferences")
