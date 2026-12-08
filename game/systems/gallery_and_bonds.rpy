## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 玩法五：音骸物证簿、心律档案、五维鉴赏室与乐章回溯（NG+ 多周目控制中心）

################################################################################
## 0. 通用顶部装饰横幅（无缝兼容 ui-audio-artisan 产出的独立装饰横幅）
################################################################################

screen _gilded_section_banner(section_key, subtitle_text=""):
    $ _ext_banner = _ui_banner_path(section_key)
    if _ext_banner:
        add _ext_banner:
            xsize 1288
            ysize 44
            fit "contain"
            xalign 0.5
    else:
        frame:
            xsize 1288
            ysize 44
            padding (18, 4)
            background Solid("#0B101CD8")
            hbox:
                xfill True
                yalign 0.5
                spacing 14
                add Transform("images/ui/logo_crest.png", xsize=86, ysize=36):
                    yalign 0.5
                add Solid("#D4AF6A44", xsize=240, ysize=1):
                    yalign 0.5
                text subtitle_text:
                    font gui.latin_serif_italic_font
                    size 16
                    color gui.gold_color
                    kerning 1.5
                    xalign 0.5
                    yalign 0.5
                add Solid("#D4AF6A44", xsize=240, ysize=1):
                    yalign 0.5
                text "✦":
                    size 18
                    color gui.ice_cyan_color
                    yalign 0.5


################################################################################
## 1. 音骸物证簿 Evidence Screen（支持 15 件物证）
################################################################################

screen evidence_screen():
    tag menu

    on "show" action SetVariable("evidence_new_flag", False)
    default selected_ev_id = (evidence_list[0] if evidence_list else EVIDENCE_ORDER[0])

    use game_menu(_("音骸物证簿"), scroll=None):

        vbox:
            xfill True
            yfill True
            spacing 12

            use _gilded_section_banner("evidence", "ST. CECILIA CONSERVATORY · ACOUSTIC EVIDENCE ARCHIVE")

            hbox:
                xfill True
                yfill True
                spacing 24

                ## 左侧：15 件音骸物证列表 (xsize 520)
                vbox:
                    xsize 520
                    yfill True
                    spacing 10

                    frame:
                        xfill True
                        ysize 46
                        padding (18, 8)
                        background Solid("#0D1322D0")
                        hbox:
                            xfill True
                            yalign 0.5
                            text "✦ 已收录音骸物证":
                                font gui.interface_bold_font
                                size 20
                                color gui.ice_cyan_color
                            text ("[len(evidence_list)] / [len(EVIDENCE_ORDER)]"):
                                font gui.latin_serif_bold_font
                                size 22
                                color gui.gold_bright_color
                                xalign 1.0

                    viewport:
                        xsize 520
                        ysize 628
                        scrollbars "vertical"
                        mousewheel True
                        draggable True

                        vbox:
                            spacing 10
                            for _eid in EVIDENCE_ORDER:
                                $ _ev = EVIDENCE_DB[_eid]
                                $ _owned = (_eid in evidence_list)
                                $ _is_sel = (selected_ev_id == _eid)

                                button:
                                    xsize 494
                                    ysize 86
                                    padding (12, 10)
                                    background Frame(
                                        "images/ui/evidence_card_hover.png" if _is_sel else "images/ui/evidence_card_idle.png",
                                        Borders(16, 12, 16, 12),
                                    )
                                    hover_background Frame("images/ui/evidence_card_hover.png", Borders(16, 12, 16, 12))
                                    action [
                                        Play("sound", audio.sfx_page_turn),
                                        SetScreenVariable("selected_ev_id", _eid),
                                    ]

                                    hbox:
                                        spacing 14
                                        yalign 0.5

                                        if _owned:
                                            add _ev["icon"]:
                                                xsize 58
                                                ysize 58
                                                yalign 0.5
                                        else:
                                            frame:
                                                xsize 58
                                                ysize 58
                                                yalign 0.5
                                                background Solid("#090D16E0")
                                                text "?":
                                                    font gui.latin_serif_bold_font
                                                    size 28
                                                    color "#4E586E"
                                                    align (0.5, 0.5)

                                        vbox:
                                            yalign 0.5
                                            spacing 4
                                            if _owned:
                                                text _ev["name"]:
                                                    font gui.serif_bold_font
                                                    size 21
                                                    color ("#C2F3FC" if _is_sel else gui.gold_bright_color)
                                                text ("{} · {}".format(_ev["category"], _ev["location"])):
                                                    size 16
                                                    color "#A5B0C4"
                                            else:
                                                text ("{:02d}. ？？？（未收录音骸）".format(_ev["order"])):
                                                    size 20
                                                    color "#6C758A"
                                                text ("线索区域：{}".format(_ev["location"])):
                                                    size 16
                                                    color "#545D70"

                ## 右侧：高清物证鉴赏详情卡 (xsize 744)
                frame:
                    xsize 744
                    yfill True
                    padding (30, 24)
                    background Frame("gui/frame.png", Borders(24, 20, 24, 20))

                    $ _sel_ev = EVIDENCE_DB.get(selected_ev_id, EVIDENCE_DB[EVIDENCE_ORDER[0]])
                    $ _sel_owned = (selected_ev_id in evidence_list)

                    if _sel_owned:
                        vbox:
                            xfill True
                            yfill True
                            spacing 16

                            hbox:
                                spacing 24
                                frame:
                                    xsize 184
                                    ysize 184
                                    padding (14, 14)
                                    background Frame("images/ui/evidence_card_hover.png", Borders(20, 20, 20, 20))
                                    add _sel_ev["icon"]:
                                        xsize 150
                                        ysize 150
                                        align (0.5, 0.5)

                                vbox:
                                    yalign 0.5
                                    spacing 10
                                    text ("ARCHIVE NO. {:02d}".format(_sel_ev["order"])):
                                        font gui.latin_serif_bold_font
                                        size 18
                                        color gui.ice_cyan_color
                                    text _sel_ev["name"]:
                                        font gui.serif_bold_font
                                        size 30
                                        color gui.gold_bright_color
                                    hbox:
                                        spacing 12
                                        frame:
                                            padding (14, 5)
                                            background Solid("#183248C8")
                                            text _sel_ev["category"]:
                                                size 18
                                                color gui.ice_cyan_color
                                        frame:
                                            padding (14, 5)
                                            background Solid("#2B2214C8")
                                            text _sel_ev["location"]:
                                                size 18
                                                color gui.gold_bright_color

                            add Solid("#D4AF6A44", xsize=680, ysize=2)

                            viewport:
                                xfill True
                                yfill True
                                scrollbars "vertical"
                                mousewheel True

                                vbox:
                                    spacing 18
                                    vbox:
                                        spacing 8
                                        text "✦ 音骸详录":
                                            font gui.interface_bold_font
                                            size 21
                                            color gui.gold_bright_color
                                        text _sel_ev["description"]:
                                            font gui.text_font
                                            size 22
                                            color "#F0ECE2"
                                            line_spacing 10

                                    frame:
                                        xfill True
                                        padding (20, 16)
                                        background Solid("#0D1526D0")
                                        vbox:
                                            spacing 6
                                            text "✦ 审诗与联觉推理指引":
                                                font gui.interface_bold_font
                                                size 19
                                                color gui.ice_cyan_color
                                            text _sel_ev["usage"]:
                                                size 20
                                                color "#D0D9E8"
                                                line_spacing 8

                    else:
                        vbox:
                            align (0.5, 0.5)
                            spacing 16
                            frame:
                                xsize 176
                                ysize 176
                                xalign 0.5
                                background Solid("#0B0F1AE0")
                                text "?":
                                    font gui.latin_serif_bold_font
                                    size 72
                                    color "#3D465C"
                                    align (0.5, 0.5)
                            text "该音骸物证尚未被收录":
                                font gui.serif_bold_font
                                size 28
                                color "#8A94A8"
                                xalign 0.5
                            text ("预计线索出现位置：{}".format(_sel_ev["location"])):
                                size 21
                                color gui.gold_color
                                xalign 0.5


################################################################################
## 2. 心律档案 Bond Screen
################################################################################

screen bond_screen():
    tag menu

    default selected_char = "saya"

    use game_menu(_("心律档案 · 羁绊共鸣"), scroll=None):

        $ _prof = CHARACTER_PROFILES.get(selected_char, CHARACTER_PROFILES["saya"])
        $ _tot_res = total_resonance()

        vbox:
            xfill True
            yfill True
            spacing 12

            use _gilded_section_banner("bonds", "RESONANCE ARCHIVE · FIVE MELODIES OF THE BELFRY")

            ## 顶部五位少女切换栏 (ysize 54)
            hbox:
                xfill True
                spacing 12
                for _cid in CHARACTER_ORDER:
                    $ _cp = CHARACTER_PROFILES[_cid]
                    $ _c_sel = (selected_char == _cid)
                    textbutton _cp["name"]:
                        xsize 248
                        ysize 52
                        background Frame(
                            "images/ui/btn_selected.png" if _c_sel else "images/ui/btn_idle.png",
                            Borders(20, 8, 20, 8),
                        )
                        hover_background Frame("images/ui/btn_hover.png", Borders(20, 8, 20, 8))
                        text_font gui.serif_bold_font
                        text_size 22
                        text_idle_color (_cp["color"] if _c_sel else "#B8B2A4")
                        text_hover_color "#FFFFFF"
                        text_xalign 0.5
                        text_yalign 0.5
                        action SetScreenVariable("selected_char", _cid)

            ## 下方主内容左右分栏 (ysize 624)
            hbox:
                xfill True
                ysize 624
                spacing 22

                ## 左侧：少女半身像框与共鸣总览 (xsize 386)
                vbox:
                    xsize 386
                    yfill True
                    spacing 12

                    frame:
                        xsize 386
                        ysize 494
                        padding (12, 12)
                        background Frame("gui/frame.png", Borders(20, 18, 20, 18))
                        add _prof["sprite"]:
                            xalign 0.5
                            yalign 1.0
                            ysize 460
                            fit "contain"

                    frame:
                        xsize 386
                        ysize 118
                        padding (18, 12)
                        background Frame("gui/frame.png", Borders(18, 12, 18, 12))
                        vbox:
                            yalign 0.5
                            spacing 6
                            hbox:
                                xfill True
                                text "全院共鸣度：":
                                    size 18
                                    color "#B8C0D2"
                                text "[harmony] / 100":
                                    font gui.latin_serif_bold_font
                                    size 20
                                    color get_harmony_color()
                                    xalign 1.0
                            hbox:
                                xfill True
                                text "四少女共鸣总和：":
                                    size 18
                                    color "#B8C0D2"
                                text "[_tot_res] / 24":
                                    font gui.latin_serif_bold_font
                                    size 20
                                    color gui.gold_bright_color
                                    xalign 1.0
                            text ("周目层级：第 {} 乐章 · True End 需 >= 12".format(current_loop)):
                                size 15
                                color "#7F8A9E"

                ## 右侧：档案详情与心扉独白解锁 (xsize 880)
                frame:
                    xsize 880
                    yfill True
                    padding (28, 22)
                    background Frame("gui/frame.png", Borders(24, 20, 24, 20))

                    viewport:
                        xfill True
                        yfill True
                        scrollbars "vertical"
                        mousewheel True

                        vbox:
                            spacing 14

                            hbox:
                                xfill True
                                vbox:
                                    spacing 4
                                    hbox:
                                        spacing 14
                                        text _prof["name"]:
                                            font gui.serif_bold_font
                                            size 34
                                            color _prof["color"]
                                        text _prof["en_name"]:
                                            font gui.latin_serif_italic_font
                                            size 21
                                            color "#9DA6B8"
                                            yalign 0.8
                                    text ("{}  ·  {}  ·  {}".format(_prof["age"], _prof["role"], _prof["instrument"])):
                                        size 20
                                        color gui.gold_bright_color

                            ## 共鸣度进度条
                            $ _res_var = _prof["res_var"]
                            $ _prog_val = getattr(store, _res_var, 0) if _res_var else len(evidence_list)
                            $ _prog_max = 6 if _res_var else len(EVIDENCE_ORDER)
                            $ _prog_label = ("心律羁绊度：{} / 6".format(_prog_val)) if _res_var else ("记忆拼图收录：{} / {}".format(_prog_val, _prog_max))

                            frame:
                                xfill True
                                padding (18, 12)
                                background Solid("#0D1322D8")
                                vbox:
                                    spacing 8
                                    hbox:
                                        xfill True
                                        text _prog_label:
                                            font gui.interface_bold_font
                                            size 19
                                            color gui.ice_cyan_color
                                        text ("声纹：{}".format(_prof["voice_wave"])):
                                            size 16
                                            color "#C8D0DF"
                                            xalign 1.0
                                    bar value StaticValue(min(_prog_val, _prog_max), _prog_max):
                                        xfill True
                                        ysize 20
                                    text ("代表意象：{}".format(_prof["motif"])):
                                        size 17
                                        color gui.gold_color

                            text _prof["bio"]:
                                font gui.text_font
                                size 20
                                color "#EDE8DC"
                                line_spacing 9

                            add Solid("#D4AF6A44", xsize=800, ysize=2)

                            text "✦ 心扉独白档案":
                                font gui.serif_bold_font
                                size 23
                                color gui.gold_bright_color

                            for _req, _ftitle, _ftext in _prof["bond_fragments"]:
                                $ _unlocked = (_prog_val >= _req)
                                frame:
                                    xfill True
                                    padding (20, 14)
                                    background Solid("#121D32D8" if _unlocked else "#0B0F18C8")
                                    vbox:
                                        spacing 6
                                        hbox:
                                            xfill True
                                            text ("❖ " + _ftitle if _unlocked else "✧ 未解锁的心扉断章"):
                                                font gui.interface_bold_font
                                                size 20
                                                color (_prof["color"] if _unlocked else "#687286")
                                            text ("已解锁" if _unlocked else ("需 {} >= {}".format("羁绊" if _res_var else "音骸", _req))):
                                                size 17
                                                color (gui.ice_cyan_color if _unlocked else "#566074")
                                                xalign 1.0

                                        if _unlocked:
                                            text _ftext:
                                                font gui.text_font
                                                size 20
                                                color "#F0ECE2"
                                                line_spacing 8
                                        else:
                                            text "随着终夜审诗的推进与心律共鸣加深，这段隐藏在琴声背后的心声将被唤醒。":
                                                size 18
                                                color "#636C80"


################################################################################
## 3. 钟楼鉴赏室 Gallery Screen（5 大 Tab：CG / 全身宣传海报 / 音乐室 / 结局墙 / 里侧手记）
################################################################################

screen gallery_screen():
    tag menu

    $ _ensure_persistent_lists()
    $ _ucgs = persistent.unlocked_cgs or []
    $ _uends = persistent.unlocked_endings or []
    $ _udiaries = persistent.unlocked_diaries or []

    default active_tab = "cg"
    default selected_promo_idx = 0
    default selected_diary_id = DIARIES_ORDER[0]

    use game_menu(_("钟楼鉴赏室"), scroll=None):

        vbox:
            xfill True
            yfill True
            spacing 10

            use _gilded_section_banner("gallery", "NOCTURNE EXHIBITION · CG, PROMO POSTERS, SOUNDTRACK, ENDINGS & DIARIES")

            ## 顶部五合一鉴赏切换标签 (5 * 249 + 4 * 10 = 1285px)
            hbox:
                spacing 10
                textbutton ("✦ 事件 CG ({}/{})".format(len(_ucgs), len(CG_GALLERY_LIST))):
                    xsize 249
                    ysize 50
                    background Frame("images/ui/btn_selected.png" if active_tab == "cg" else "images/ui/btn_idle.png", Borders(16, 8, 16, 8))
                    hover_background Frame("images/ui/btn_hover.png", Borders(16, 8, 16, 8))
                    text_font gui.interface_bold_font
                    text_size 19
                    text_idle_color (gui.gold_bright_color if active_tab == "cg" else "#B8B2A4")
                    text_hover_color "#C2F3FC"
                    text_xalign 0.5
                    text_yalign 0.5
                    action SetScreenVariable("active_tab", "cg")

                textbutton ("❖ 宣传海报 ({})".format(len(PROMO_POSTERS_LIST))):
                    xsize 249
                    ysize 50
                    background Frame("images/ui/btn_selected.png" if active_tab == "promo" else "images/ui/btn_idle.png", Borders(16, 8, 16, 8))
                    hover_background Frame("images/ui/btn_hover.png", Borders(16, 8, 16, 8))
                    text_font gui.interface_bold_font
                    text_size 19
                    text_idle_color (gui.gold_bright_color if active_tab == "promo" else "#B8B2A4")
                    text_hover_color "#C2F3FC"
                    text_xalign 0.5
                    text_yalign 0.5
                    action SetScreenVariable("active_tab", "promo")

                textbutton ("♪ 音乐室 ({})".format(len(BGM_TRACKS_LIST))):
                    xsize 249
                    ysize 50
                    background Frame("images/ui/btn_selected.png" if active_tab == "music" else "images/ui/btn_idle.png", Borders(16, 8, 16, 8))
                    hover_background Frame("images/ui/btn_hover.png", Borders(16, 8, 16, 8))
                    text_font gui.interface_bold_font
                    text_size 19
                    text_idle_color (gui.gold_bright_color if active_tab == "music" else "#B8B2A4")
                    text_hover_color "#C2F3FC"
                    text_xalign 0.5
                    text_yalign 0.5
                    action SetScreenVariable("active_tab", "music")

                textbutton ("★ 结局墙 ({}/{})".format(len(_uends), len(ENDINGS_ORDER))):
                    xsize 249
                    ysize 50
                    background Frame("images/ui/btn_selected.png" if active_tab == "endings" else "images/ui/btn_idle.png", Borders(16, 8, 16, 8))
                    hover_background Frame("images/ui/btn_hover.png", Borders(16, 8, 16, 8))
                    text_font gui.interface_bold_font
                    text_size 19
                    text_idle_color (gui.gold_bright_color if active_tab == "endings" else "#B8B2A4")
                    text_hover_color "#C2F3FC"
                    text_xalign 0.5
                    text_yalign 0.5
                    action SetScreenVariable("active_tab", "endings")

                textbutton ("✎ 里侧手记 ({}/{})".format(len(_udiaries), len(DIARIES_ORDER))):
                    xsize 249
                    ysize 50
                    background Frame("images/ui/btn_selected.png" if active_tab == "diaries" else "images/ui/btn_idle.png", Borders(16, 8, 16, 8))
                    hover_background Frame("images/ui/btn_hover.png", Borders(16, 8, 16, 8))
                    text_font gui.interface_bold_font
                    text_size 19
                    text_idle_color (gui.gold_bright_color if active_tab == "diaries" else "#B8B2A4")
                    text_hover_color "#C2F3FC"
                    text_xalign 0.5
                    text_yalign 0.5
                    action SetScreenVariable("active_tab", "diaries")

            ## TAB 1: 事件 CG 鉴赏 (12 张)
            if active_tab == "cg":
                viewport:
                    xsize 1288
                    ysize 628
                    scrollbars "vertical"
                    mousewheel True
                    draggable True

                    vpgrid:
                        cols 3
                        spacing 18

                        for _cg in CG_GALLERY_LIST:
                            $ _cg_open = (_cg["id"] in _ucgs)
                            button:
                                xsize 410
                                ysize 292
                                padding (14, 14)
                                background Frame("images/ui/evidence_card_idle.png", Borders(16, 12, 16, 12))
                                hover_background Frame("images/ui/evidence_card_hover.png", Borders(16, 12, 16, 12))
                                insensitive_background Frame("images/ui/evidence_card_idle.png", Borders(16, 12, 16, 12))
                                sensitive _cg_open
                                action If(_cg_open, Show("cg_fullscreen_viewer", cg_id=_cg["id"]), NullAction())

                                vbox:
                                    spacing 8
                                    xalign 0.5
                                    if _cg_open:
                                        add Transform(_cg["img"], xsize=382, ysize=214):
                                            xalign 0.5
                                        text _cg["title"]:
                                            font gui.serif_bold_font
                                            size 19
                                            color gui.gold_bright_color
                                            xalign 0.5
                                        text (_cg["chapter"] + " · 点击全屏鉴赏"):
                                            size 15
                                            color gui.ice_cyan_color
                                            xalign 0.5
                                    else:
                                        frame:
                                            xsize 382
                                            ysize 214
                                            background Solid("#090D16E8")
                                            vbox:
                                                align (0.5, 0.5)
                                                spacing 6
                                                text "✦ 未解锁事件 CG":
                                                    size 19
                                                    color "#647088"
                                                    xalign 0.5
                                                text _cg["unlock_hint"]:
                                                    size 16
                                                    color "#505A6E"
                                                    xalign 0.5
                                                    text_align 0.5
                                                    xmaximum 340
                                        text _cg["title"]:
                                            size 18
                                            color "#6E778B"
                                            xalign 0.5
                                        text _cg["chapter"]:
                                            size 15
                                            color "#50586A"
                                            xalign 0.5

            ## TAB 2: 五位少女全身宣传立绘海报展厅
            elif active_tab == "promo":
                $ _sel_promo = PROMO_POSTERS_LIST[selected_promo_idx % len(PROMO_POSTERS_LIST)]
                hbox:
                    xsize 1288
                    ysize 628
                    spacing 22

                    ## 左侧：5 张宣传海报索引列表
                    vbox:
                        xsize 430
                        ysize 628
                        spacing 12
                        for _pi, _pitem in enumerate(PROMO_POSTERS_LIST):
                            $ _p_sel = (_pi == selected_promo_idx)
                            button:
                                xsize 430
                                ysize 116
                                padding (14, 10)
                                background Frame(
                                    "images/ui/evidence_card_hover.png" if _p_sel else "images/ui/evidence_card_idle.png",
                                    Borders(16, 12, 16, 12),
                                )
                                hover_background Frame("images/ui/evidence_card_hover.png", Borders(16, 12, 16, 12))
                                action [
                                    Play("sound", audio.sfx_page_turn),
                                    SetScreenVariable("selected_promo_idx", _pi),
                                ]
                                hbox:
                                    spacing 14
                                    yalign 0.5
                                    frame:
                                        xsize 64
                                        ysize 92
                                        padding (2, 2)
                                        background Solid("#090D16E8")
                                        add _pitem["img"]:
                                            xsize 60
                                            ysize 88
                                            fit "contain"
                                            align (0.5, 0.5)
                                    vbox:
                                        yalign 0.5
                                        spacing 4
                                        text _pitem["name"]:
                                            font gui.serif_bold_font
                                            size 24
                                            color (_pitem["color"] if _p_sel else gui.gold_bright_color)
                                        text _pitem["subtitle"]:
                                            size 17
                                            color "#B8C0D2"
                                        text _pitem["palette_note"]:
                                            size 14
                                            color "#8490A8"

                    ## 右侧：全身海报聚光舞台 + 策展诗评 + 全屏鉴赏按钮
                    frame:
                        xsize 836
                        ysize 628
                        padding (24, 22)
                        background Frame("gui/frame.png", Borders(24, 20, 24, 20))

                        hbox:
                            xfill True
                            yfill True
                            spacing 24

                            frame:
                                xsize 380
                                yfill True
                                padding (10, 10)
                                background Solid("#070A12E8")
                                add _sel_promo["img"]:
                                    xsize 360
                                    ysize 560
                                    fit "contain"
                                    align (0.5, 0.5)

                            vbox:
                                xsize 384
                                yfill True
                                spacing 14

                                text "PROMOTIONAL POSTER":
                                    font gui.latin_serif_bold_font
                                    size 16
                                    color gui.ice_cyan_color

                                text _sel_promo["name"]:
                                    font gui.serif_bold_font
                                    size 38
                                    color _sel_promo["color"]

                                text _sel_promo["en_title"]:
                                    font gui.latin_serif_italic_font
                                    size 15
                                    color "#A6B0C4"

                                add Solid("#D4AF6A44", xsize=360, ysize=2)

                                frame:
                                    xfill True
                                    padding (14, 10)
                                    background Solid("#0E1526D0")
                                    vbox:
                                        spacing 4
                                        text _sel_promo["subtitle"]:
                                            font gui.interface_bold_font
                                            size 19
                                            color gui.gold_bright_color
                                        text _sel_promo["palette_note"]:
                                            size 16
                                            color "#B8C2D4"

                                text "✦ 美学评语：":
                                    font gui.interface_bold_font
                                    size 19
                                    color gui.gold_color

                                text _sel_promo["curator_comment"]:
                                    font gui.text_font
                                    size 20
                                    color "#EDE8DC"
                                    line_spacing 9

                                textbutton "✦ 全屏无遮挡鉴赏":
                                    xfill True
                                    ysize 56
                                    yalign 1.0
                                    background Frame("images/ui/btn_selected.png", Borders(20, 8, 20, 8))
                                    hover_background Frame("images/ui/choice_hover.png", Borders(28, 8, 28, 8))
                                    text_font gui.interface_bold_font
                                    text_size 21
                                    text_idle_color "#FFF5D6"
                                    text_hover_color "#C2F3FC"
                                    text_xalign 0.5
                                    text_yalign 0.5
                                    action Show("promo_fullscreen_viewer", promo_idx=selected_promo_idx)

            ## TAB 3: 原声音乐室 (8 首)
            elif active_tab == "music":
                $ _now_bgm = renpy.music.get_playing(channel="music")
                $ _now_title = "尚未播放"
                for _t in BGM_TRACKS_LIST:
                    if _now_bgm == _t["file"]:
                        $ _now_title = _t["title"]

                frame:
                    xfill True
                    ysize 84
                    padding (22, 12)
                    background Frame("gui/frame.png", Borders(20, 14, 20, 14))
                    hbox:
                        xfill True
                        yalign 0.5
                        vbox:
                            spacing 4
                            text "当前留声共振曲目":
                                size 18
                                color gui.ice_cyan_color
                            text _now_title:
                                font gui.serif_bold_font
                                size 25
                                color gui.gold_bright_color
                        textbutton "停止播放":
                            style "hud_pill_button"
                            xalign 1.0
                            yalign 0.5
                            action Stop("music", fadeout=0.6)

                viewport:
                    xsize 1288
                    ysize 532
                    scrollbars "vertical"
                    mousewheel True
                    draggable True

                    vbox:
                        spacing 12
                        for _trk in BGM_TRACKS_LIST:
                            $ _playing = (_now_bgm == _trk["file"])
                            button:
                                xsize 1260
                                padding (24, 14)
                                background Frame(
                                    "images/ui/choice_hover.png" if _playing else "images/ui/choice_idle.png",
                                    Borders(56, 12, 56, 12),
                                )
                                hover_background Frame("images/ui/choice_hover.png", Borders(56, 12, 56, 12))
                                action Play("music", _trk["file"], fadein=0.5, fadeout=0.5)

                                hbox:
                                    xfill True
                                    yalign 0.5
                                    vbox:
                                        spacing 4
                                        text _trk["title"]:
                                            font gui.serif_bold_font
                                            size 23
                                            color (gui.ice_cyan_color if _playing else gui.gold_bright_color)
                                        text _trk["desc"]:
                                            size 18
                                            color "#BCC4D4"
                                    text ("♪ 正在共振" if _playing else _trk["meta"]):
                                        xalign 1.0
                                        yalign 0.5
                                        font gui.latin_serif_italic_font
                                        size 19
                                        color (gui.ice_cyan_color if _playing else gui.gold_color)

            ## TAB 4: 终夜结局成就墙 (5 大结局含 True End+)
            elif active_tab == "endings":
                $ _te_ok, _te_conds = check_true_end_eligible()
                $ _ngp_ok, _ngp_conds = check_true_ngp_eligible()

                frame:
                    xfill True
                    ysize 52
                    padding (20, 8)
                    background Solid("#0D1322D8")
                    hbox:
                        xfill True
                        yalign 0.5
                        spacing 14
                        text ("第 [persistent.loop_tier] 乐章 · 通关 [persistent.playthrough_count] 次"):
                            font gui.interface_bold_font
                            size 18
                            color gui.gold_bright_color
                        text ("共鸣>20:" + ("✓" if _te_conds["harmony_ok"] else "○")):
                            size 17
                            color (gui.ice_cyan_color if _te_conds["harmony_ok"] else "#8890A4")
                        text ("音骸>=10:" + ("✓" if _te_conds["evidence_count_ok"] else "○")):
                            size 17
                            color (gui.ice_cyan_color if _te_conds["evidence_count_ok"] else "#8890A4")
                        text ("五钟:" + ("✓" if _te_conds["bell_puzzle_ok"] else "○")):
                            size 17
                            color (gui.ice_cyan_color if _te_conds["bell_puzzle_ok"] else "#8890A4")
                        text ("羁绊>=12:" + ("✓" if _te_conds["resonance_ok"] else "○")):
                            size 17
                            color (gui.ice_cyan_color if _te_conds["resonance_ok"] else "#8890A4")
                        text ("NG+镜面辨伪:" + ("✓" if _ngp_conds["mirror_syn_ok"] else "○")):
                            size 17
                            color (gui.ice_cyan_color if _ngp_conds["mirror_syn_ok"] else "#8890A4")

                viewport:
                    xsize 1288
                    ysize 566
                    scrollbars "vertical"
                    mousewheel True
                    draggable True

                    vpgrid:
                        cols 2
                        spacing 18

                        for _end_id in ENDINGS_ORDER:
                            $ _ed = ENDINGS_DB[_end_id]
                            $ _ed_open = (_end_id in _uends)
                            frame:
                                xsize 620
                                ysize 276
                                padding (22, 18)
                                background Frame(
                                    "images/ui/evidence_card_hover.png" if _ed_open else "images/ui/evidence_card_idle.png",
                                    Borders(20, 16, 20, 16),
                                )
                                vbox:
                                    spacing 8
                                    hbox:
                                        xfill True
                                        frame:
                                            padding (12, 4)
                                            background Solid(_ed["color"] + "30" if _ed_open else "#1E2330")
                                            text _ed["badge"]:
                                                font gui.latin_serif_bold_font
                                                size 17
                                                color (_ed["color"] if _ed_open else "#70788A")
                                        text ("✦ 已达成" if _ed_open else "◇ 未达成"):
                                            xalign 1.0
                                            yalign 0.5
                                            size 18
                                            color (gui.ice_cyan_color if _ed_open else "#667084")

                                    text _ed["title"]:
                                        font gui.serif_bold_font
                                        size 26
                                        color (_ed["color"] if _ed_open else "#8A92A6")

                                    text _ed["subtitle"]:
                                        size 17
                                        color (gui.gold_bright_color if _ed_open else "#667084")

                                    if _ed_open:
                                        text _ed["epilogue"]:
                                            font gui.text_font
                                            size 17
                                            color "#E6E2D6"
                                            line_spacing 5
                                    else:
                                        text _ed["unlock_hint"]:
                                            size 16
                                            color "#8892A8"
                                            line_spacing 5

            ## TAB 5: 里侧手记（5 篇第一视角隐藏日记）
            else:
                hbox:
                    xsize 1288
                    ysize 628
                    spacing 22

                    vbox:
                        xsize 430
                        ysize 628
                        spacing 12
                        for _did in DIARIES_ORDER:
                            $ _dy = BACKSTAGE_DIARIES_DB[_did]
                            $ _d_open = (_did in _udiaries)
                            $ _d_sel = (selected_diary_id == _did)
                            button:
                                xsize 430
                                ysize 116
                                padding (16, 12)
                                background Frame(
                                    "images/ui/evidence_card_hover.png" if _d_sel else "images/ui/evidence_card_idle.png",
                                    Borders(16, 12, 16, 12),
                                )
                                hover_background Frame("images/ui/evidence_card_hover.png", Borders(16, 12, 16, 12))
                                action [
                                    Play("sound", audio.sfx_page_turn),
                                    SetScreenVariable("selected_diary_id", _did),
                                ]
                                vbox:
                                    yalign 0.5
                                    spacing 5
                                    hbox:
                                        xfill True
                                        text _dy["author"]:
                                            size 16
                                            color (_dy["color"] if _d_open else "#6E788E")
                                        text ("✦ 已解封" if _d_open else "🔒 封缄"):
                                            xalign 1.0
                                            size 15
                                            color (gui.ice_cyan_color if _d_open else "#596278")
                                    text (_dy["title"] if _d_open else "《？？？的里侧手记》"):
                                        font gui.serif_bold_font
                                        size 22
                                        color (gui.gold_bright_color if (_d_open and _d_sel) else ("#EAE4D6" if _d_open else "#70788C"))
                                    text (_dy["unlock_hint"] if not _d_open else "点击翻阅完整第一视角内心独白"):
                                        size 14
                                        color "#8E98AC"

                    frame:
                        xsize 836
                        ysize 628
                        padding (32, 26)
                        background Frame("gui/frame.png", Borders(24, 20, 24, 20))

                        $ _cur_dy = BACKSTAGE_DIARIES_DB.get(selected_diary_id, BACKSTAGE_DIARIES_DB[DIARIES_ORDER[0]])
                        $ _cur_d_open = (selected_diary_id in _udiaries)

                        if _cur_d_open:
                            vbox:
                                xfill True
                                yfill True
                                spacing 14
                                text ("BACKSTAGE DIARY · " + _cur_dy["author"]):
                                    font gui.latin_serif_italic_font
                                    size 17
                                    color gui.ice_cyan_color
                                text _cur_dy["title"]:
                                    font gui.serif_bold_font
                                    size 32
                                    color _cur_dy["color"]
                                add Solid("#D4AF6A44", xsize=760, ysize=2)
                                viewport:
                                    xfill True
                                    yfill True
                                    scrollbars "vertical"
                                    mousewheel True
                                    text _cur_dy["content"]:
                                        font gui.text_font
                                        size 22
                                        color "#F0ECE2"
                                        line_spacing 12
                        else:
                            vbox:
                                align (0.5, 0.5)
                                spacing 16
                                text "✦ 该篇里侧手记尚未解封 ✦":
                                    font gui.serif_bold_font
                                    size 28
                                    color "#7E889C"
                                    xalign 0.5
                                text _cur_dy["unlock_hint"]:
                                    size 20
                                    color gui.gold_color
                                    xalign 0.5
                                    text_align 0.5
                                    xmaximum 600


################################################################################
## 4. 乐章回溯与多周目轮回界面 Chapter Select & NG+ Hub
################################################################################

screen chapter_select_screen():
    tag menu

    $ _ensure_persistent_lists()
    $ _loop_names = {1: "第一乐章 · 裂音之夜", 2: "第二乐章 · 逆转回响 (NG+)", 3: "第三乐章 · 无瑕共鸣 (All Clear)"}
    $ _cur_tier_name = _loop_names.get(persistent.loop_tier, _loop_names[1])
    $ _ngp_entry_lbl = "ngp_start" if renpy.has_label("ngp_start") else "start"

    use game_menu(_("乐章回溯 · 多周目轮回"), scroll=None):

        vbox:
            xfill True
            yfill True
            spacing 12

            use _gilded_section_banner("chapters", "CHORUS OF LOOPS · CHAPTER SELECT & NEW GAME+")

            ## 顶部周目状态与 NG+ 启动控制栏 (ysize 110)
            frame:
                xsize 1288
                ysize 110
                padding (24, 14)
                background Frame("gui/frame.png", Borders(20, 16, 20, 16))

                hbox:
                    xfill True
                    yalign 0.5
                    spacing 18

                    vbox:
                        spacing 4
                        hbox:
                            spacing 12
                            text "当前已解锁轮回层级：":
                                size 18
                                color "#B8C2D4"
                                yalign 0.5
                            text _cur_tier_name:
                                font gui.serif_bold_font
                                size 24
                                color gui.ice_cyan_color
                        text ("累计通关：[persistent.playthrough_count] 次  ·  已解锁章节：[len(persistent.unlocked_chapters)] / [len(CHAPTER_REGISTRY) - 1]  ·  里侧手记：[len(persistent.unlocked_diaries)] / [len(DIARIES_ORDER)]"):
                            size 17
                            color "#C8D0DF"

                    hbox:
                        xalign 1.0
                        yalign 0.5
                        spacing 12

                        if persistent.loop_tier >= 2:
                            textbutton "✦ 以二周目（NG+）开启新轮回":
                                xsize 356
                                ysize 56
                                background Frame("images/ui/btn_selected.png", Borders(20, 8, 20, 8))
                                hover_background Frame("images/ui/choice_hover.png", Borders(28, 8, 28, 8))
                                text_font gui.interface_bold_font
                                text_size 20
                                text_idle_color "#FFF5D6"
                                text_hover_color "#C2F3FC"
                                text_xalign 0.5
                                text_yalign 0.5
                                action [
                                    SetField(persistent, "_pending_loop_tier", 2),
                                    Start(_ngp_entry_lbl),
                                ]
                        else:
                            textbutton "通关任一结局解锁 NG+":
                                xsize 300
                                ysize 56
                                background Frame("gui/button/insensitive_background.png", Borders(20, 8, 20, 8))
                                text_size 18
                                text_idle_color "#7B8294"
                                text_xalign 0.5
                                text_yalign 0.5
                                action NullAction()

                        textbutton "✧ 评测直通：解锁全周目":
                            xsize 256
                            ysize 56
                            background Frame("images/ui/btn_idle.png", Borders(18, 8, 18, 8))
                            hover_background Frame("images/ui/btn_hover.png", Borders(18, 8, 18, 8))
                            text_font gui.interface_bold_font
                            text_size 18
                            text_idle_color gui.gold_bright_color
                            text_hover_color "#C2F3FC"
                            text_xalign 0.5
                            text_yalign 0.5
                            action Function(unlock_all_ngp_debug)

            ## 章节与后续衍生卡片网格 (ysize 554)
            viewport:
                xsize 1288
                ysize 554
                scrollbars "vertical"
                mousewheel True
                draggable True

                vpgrid:
                    cols 2
                    spacing 16

                    for _ch in CHAPTER_REGISTRY:
                        $ _is_soon = _ch.get("coming_soon", False)
                        $ _ch_open = (not _is_soon) and (_ch["id"] in persistent.unlocked_chapters or persistent.loop_tier >= _ch["loop_req"])
                        $ _has_lbl = bool(_ch["label"] and renpy.has_label(_ch["label"]))

                        frame:
                            xsize 624
                            ysize 168
                            padding (22, 16)
                            background Frame(
                                "images/ui/evidence_card_hover.png" if _ch_open else "images/ui/evidence_card_idle.png",
                                Borders(18, 14, 18, 14),
                            )

                            vbox:
                                xfill True
                                yfill True
                                spacing 8

                                hbox:
                                    xfill True
                                    frame:
                                        padding (10, 3)
                                        background Solid(_ch["color"] + "2A")
                                        text _ch["tag"]:
                                            font gui.latin_serif_bold_font
                                            size 15
                                            color _ch["color"]
                                    if _is_soon:
                                        text "Episode II 衍生扩展位":
                                            xalign 1.0
                                            size 16
                                            color "#8E98AC"
                                    elif _ch_open:
                                        text ("✦ 可直达" if _has_lbl else "✧ 剧情扩写接口就绪"):
                                            xalign 1.0
                                            size 16
                                            color (gui.ice_cyan_color if _has_lbl else gui.gold_color)
                                    else:
                                        text ("🔒 需第 {} 乐章解锁".format(_ch["loop_req"])):
                                            xalign 1.0
                                            size 16
                                            color "#687286"

                                text _ch["title"]:
                                    font gui.serif_bold_font
                                    size 24
                                    color (_ch["color"] if (_ch_open or _is_soon) else "#788298")

                                hbox:
                                    xfill True
                                    yalign 1.0
                                    spacing 12
                                    text _ch["subtitle"]:
                                        size 17
                                        color ("#D4DAE6" if _ch_open else "#7C869A")
                                        line_spacing 4
                                        xmaximum 410

                                    if _ch_open and _has_lbl:
                                        textbutton "▶ 进入":
                                            xsize 144
                                            ysize 44
                                            xalign 1.0
                                            yalign 1.0
                                            background Frame("images/ui/btn_selected.png", Borders(16, 6, 16, 6))
                                            hover_background Frame("images/ui/choice_hover.png", Borders(20, 6, 20, 6))
                                            text_font gui.interface_bold_font
                                            text_size 18
                                            text_idle_color "#FFF5D6"
                                            text_hover_color "#C2F3FC"
                                            text_xalign 0.5
                                            text_yalign 0.5
                                            action [
                                                SetField(persistent, "_pending_loop_tier", _ch["loop_req"]),
                                                Start(_ch["label"]),
                                            ]
                                    elif _is_soon:
                                        frame:
                                            xsize 144
                                            ysize 44
                                            xalign 1.0
                                            yalign 1.0
                                            background Solid("#141B2ACC")
                                            text "敬请期待":
                                                size 17
                                                color "#9CA6BA"
                                                align (0.5, 0.5)


################################################################################
## 5. 全屏 CG 与全身宣传海报鉴赏弹窗
################################################################################

screen cg_fullscreen_viewer(cg_id):
    modal True
    zorder 240
    on "hide" action SetScreenVariable("cur_idx", None)

    $ _ensure_persistent_lists()
    $ _ucgs = persistent.unlocked_cgs or ["cg_title_main"]
    $ _unlocked_items = [c for c in CG_GALLERY_LIST if c["id"] in _ucgs]
    $ _start_idx = 0
    for _i, _c in enumerate(_unlocked_items):
        if _c["id"] == cg_id:
            $ _start_idx = _i

    default cur_idx = None
    default show_hud = True

    $ _active_idx = (_start_idx if cur_idx is None else cur_idx) % len(_unlocked_items)
    $ _cur_cg = _unlocked_items[_active_idx]

    add Solid("#05070D")
    add _cur_cg["img"]:
        align (0.5, 0.5)
        fit "contain"

    button:
        xfill True
        yfill True
        background None
        hover_background None
        action ToggleScreenVariable("show_hud")

    if show_hud:
        frame:
            xalign 0.5
            yalign 1.0
            yoffset -28
            padding (28, 12)
            background Frame("images/ui/choice_idle.png", Borders(48, 12, 48, 12))
            hbox:
                spacing 24
                yalign 0.5
                text _cur_cg["title"]:
                    font gui.serif_bold_font
                    size 22
                    color gui.gold_bright_color
                    yalign 0.5
                textbutton "◀ 上一张":
                    style "hud_pill_button"
                    action SetScreenVariable("cur_idx", (_active_idx - 1) % len(_unlocked_items))
                textbutton "下一张 ▶":
                    style "hud_pill_button"
                    action SetScreenVariable("cur_idx", (_active_idx + 1) % len(_unlocked_items))
                textbutton "返回鉴赏室":
                    style "hud_pill_button"
                    action Hide("cg_fullscreen_viewer")

    key "game_menu" action Hide("cg_fullscreen_viewer")


screen promo_fullscreen_viewer(promo_idx=0):
    modal True
    zorder 240
    on "hide" action SetScreenVariable("cur_p_idx", None)

    default cur_p_idx = None
    default show_hud = True

    $ _p_active = (promo_idx if cur_p_idx is None else cur_p_idx) % len(PROMO_POSTERS_LIST)
    $ _cur_p = PROMO_POSTERS_LIST[_p_active]

    add Solid("#05070D")
    add "gold_dust_overlay"
    add _cur_p["img"]:
        align (0.5, 0.5)
        ysize 1020
        fit "contain"

    button:
        xfill True
        yfill True
        background None
        hover_background None
        action ToggleScreenVariable("show_hud")

    if show_hud:
        frame:
            xpos 46
            ypos 46
            xsize 430
            padding (24, 20)
            background Frame("images/ui/panel_dark.png", Borders(28, 24, 28, 24))
            vbox:
                spacing 10
                text _cur_p["name"]:
                    font gui.serif_bold_font
                    size 36
                    color _cur_p["color"]
                text _cur_p["en_title"]:
                    font gui.latin_serif_italic_font
                    size 15
                    color gui.ice_cyan_color
                text _cur_p["curator_comment"]:
                    font gui.text_font
                    size 19
                    color "#EDE8DC"
                    line_spacing 8

        frame:
            xalign 0.5
            yalign 1.0
            yoffset -28
            padding (28, 12)
            background Frame("images/ui/choice_idle.png", Borders(48, 12, 48, 12))
            hbox:
                spacing 24
                yalign 0.5
                text "点击画面任意处隐藏/显示说明":
                    size 18
                    color "#A8B2C6"
                    yalign 0.5
                textbutton "◀ 上一位":
                    style "hud_pill_button"
                    action SetScreenVariable("cur_p_idx", (_p_active - 1) % len(PROMO_POSTERS_LIST))
                textbutton "下一位 ▶":
                    style "hud_pill_button"
                    action SetScreenVariable("cur_p_idx", (_p_active + 1) % len(PROMO_POSTERS_LIST))
                textbutton "返回展厅":
                    style "hud_pill_button"
                    action Hide("promo_fullscreen_viewer")

    key "game_menu" action Hide("promo_fullscreen_viewer")
