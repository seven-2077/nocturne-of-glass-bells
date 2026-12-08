## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 玩法四：琉璃悬钟音律解谜小游戏（Act 2 · 青铜齿轮钟室）

default bell_last_struck = 0
default bell_feedback = "依照右侧《五钟谐振铭》诗谜提示，依次敲击上方五枚琉璃悬钟。"

init python:
    BELL_CONFIG = [
        {"id": 1, "roman": "Ⅰ", "name": "苍霜钟", "note": "Do · C4", "color": "#7CE8FF", "sfx": "sfx_bell_1", "owner": "白鹭 栞", "phase": 0.0},
        {"id": 2, "roman": "Ⅱ", "name": "绯蔷钟", "note": "Re · D4", "color": "#E05A78", "sfx": "sfx_bell_2", "owner": "月咏 纱夜", "phase": 0.45},
        {"id": 3, "roman": "Ⅲ", "name": "琥珀钟", "note": "Mi · E4", "color": "#E6B86A", "sfx": "sfx_bell_3", "owner": "黑曜 凛", "phase": 0.90},
        {"id": 4, "roman": "Ⅳ", "name": "薰月钟", "note": "Sol · G4", "color": "#C9A6F2", "sfx": "sfx_bell_4", "owner": "雾岛 璃音", "phase": 1.35},
        {"id": 5, "roman": "Ⅴ", "name": "赤樱钟", "note": "La · A4", "color": "#FF5E78", "sfx": "sfx_bell_5", "owner": "绯樱 奏", "phase": 1.80},
    ]

    BELL_MAP = {b["id"]: b for b in BELL_CONFIG}
    BELL_SOLUTION = [5, 1, 4, 3, 2]

    BELL_HINTS = [
        "凛抱起手臂：「先仔细读铭文首尾两句——『先以赤樱镇深海之底』，『绯蔷终归最高处的星穹』，一头一尾已经明摆着了。」",
        "凛轻叩怀表：「『再召苍霜定无声之核；薰月悬于苍霜与琥珀之隙』——也就是说第二拍是苍霜，薰月夹在苍霜和琥珀中间。」",
        "凛叹了口气别开视线：「真拿你没办法……记好这个序列，一次性敲下去：Ⅴ 赤樱 → Ⅰ 苍霜 → Ⅳ 薰月 → Ⅲ 琥珀 → Ⅱ 绯蔷。」",
    ]

    def _bell_strike(bell_id):
        if len(store.bell_sequence) >= 5:
            return
        cfg = BELL_MAP[bell_id]
        renpy.play(getattr(audio, cfg["sfx"], audio.sfx_bell_1), channel="sound")
        store.bell_sequence = list(store.bell_sequence) + [bell_id]
        store.bell_last_struck = bell_id
        store.bell_feedback = "敲响了【{} {}（{}）】。".format(cfg["roman"], cfg["name"], cfg["note"])

    def _bell_reset():
        store.bell_sequence = []
        store.bell_last_struck = 0
        store.bell_feedback = "已清空音律槽，请重新按《五钟谐振铭》依次敲击五钟。"

    def _bell_wrong_reset():
        store.bell_attempts = int(store.bell_attempts) + 1
        if store.bell_attempts >= 2 and store.bell_hint_tier < 3:
            store.bell_hint_tier = int(store.bell_hint_tier) + 1
        store.bell_sequence = []
        store.bell_last_struck = 0
        store.bell_feedback = "五钟未能谐振成阶，青铜齿轮咔哒回弹——顺序有误，请再试一次！"

    def _bell_next_hint():
        store.bell_hint_tier = min(3, int(store.bell_hint_tier) + 1)


label run_bell_puzzle():
    python:
        _prev_qm = store.quick_menu
        store.bell_sequence = []
        store.bell_last_struck = 0
        store.bell_feedback = "依照右侧《五钟谐振铭》诗谜提示，依次敲击上方五枚琉璃悬钟。"

    $ store.quick_menu = False
    $ store.current_location = "青铜齿轮钟室 · 五钟调律"
    $ renpy.music.play(audio.bgm_investigation, fadein=0.7, if_changed=True)

    scene bg_clockwork_room with Dissolve(0.35)
    show gold_dust_overlay
    show vignette_overlay

    call screen bell_puzzle_screen()
    $ _puzzle_res = _return

    ## 共鸣成功，解锁暗格与核心双物证
    play sound audio.sfx_bell_correct
    with flash_glass

    $ store.bell_puzzle_solved = True
    $ unlock_cg("cg_03_rin_clockwork")

    scene cg_03_rin_clockwork with Dissolve(0.6)
    rin soft_smile "……成功了！五道玻璃泛音在齿轮中心叠出了完美的正和弦！"
    shiori surprised "看那面暗墙——青铜齿轮正在朝两侧退开，露出一个嵌着银锁的密匣！"

    $ add_evidence("ev_zero_manuscript")
    $ add_evidence("ev_copper_cylinder")
    $ add_bond("rin", 2)
    $ add_bond("saya", 1)
    $ add_bond("rion", 1)
    $ add_bond("kanade", 1)

    shiori thinking "里面放着【「第零声部」指挥手稿】和一枚【克莱因首席的留声铜筒】……"
    rin serious "铜筒的唱针断了，不过交给我——用我的怀表发条齿轮，今晚审诗之前一定能修复好它。"

    $ store.quick_menu = _prev_qm
    scene bg_clockwork_room with Dissolve(0.35)
    return "solved"


screen bell_puzzle_screen():
    tag gameplay_bell_puzzle
    modal True

    $ _seq_len = len(bell_sequence)
    $ _is_solved_seq = (bell_sequence == BELL_SOLUTION)
    $ _is_wrong_seq = (_seq_len == 5 and not _is_solved_seq)

    ## 1. 顶部栏 (x=28..1892, y=16..88)
    frame:
        xpos 28
        ypos 16
        xsize 1864
        ysize 72
        padding (24, 10)
        background Frame("gui/frame.png", Borders(24, 14, 24, 14))

        hbox:
            xfill True
            yalign 0.5
            hbox:
                spacing 16
                text "✦ 青铜齿轮钟室":
                    font gui.interface_bold_font
                    size 22
                    color gui.ice_cyan_color
                text "琉璃悬钟五音调律":
                    font gui.serif_bold_font
                    size 26
                    color gui.gold_bright_color
                text "（已敲击：[_seq_len] / 5 音）":
                    size 20
                    color "#D4D8E4"
                    yalign 0.5

            hbox:
                xalign 1.0
                spacing 12
                textbutton ("物证簿 ({}/{})".format(len(evidence_list), len(EVIDENCE_ORDER))):
                    style "hud_pill_button"
                    action ShowMenu("evidence_screen")
                textbutton "系统菜单":
                    style "hud_pill_button"
                    action ShowMenu("preferences")

    ## 2. 左上方：五枚琉璃悬钟交互区 (x=28..1238, y=104..636)
    frame:
        xpos 28
        ypos 104
        xsize 1210
        ysize 532
        padding (16, 16)
        background Frame("images/ui/panel_dark.png", Borders(36, 30, 36, 30))

        fixed:
            xfill True
            yfill True

            ## 顶部青铜横梁
            frame:
                xpos 34
                ypos 22
                xsize 1110
                ysize 14
                background Solid("#4A3824")

            for _idx, _b in enumerate(BELL_CONFIG):
                $ _bx = 122 + _idx * 234
                $ _in_seq = (_b["id"] in bell_sequence)
                $ _just_hit = (bell_last_struck == _b["id"])
                $ _b_img = "images/ui/bell_active.png" if (_just_hit or _is_solved_seq) else ("images/ui/bell_glow.png" if _in_seq else "images/ui/bell_idle.png")

                vbox:
                    xpos _bx
                    ypos 34
                    xanchor 0.5
                    xsize 206
                    spacing 6

                    button:
                        xalign 0.5
                        xsize 186
                        ysize 268
                        background None
                        hover_background None
                        insensitive_background None
                        sensitive (_seq_len < 5)
                        action Function(_bell_strike, _b["id"])

                        fixed:
                            xfill True
                            yfill True
                            if _just_hit:
                                add _b_img at bell_strike_shake:
                                    xalign 0.5
                                    ypos 0
                            else:
                                add _b_img at bell_sway(_b["phase"]):
                                    xalign 0.5
                                    ypos 0

                    ## 钟名与音阶色牌
                    frame:
                        xalign 0.5
                        xsize 196
                        padding (12, 10)
                        background Frame("gui/frame.png", Borders(14, 10, 14, 10))
                        vbox:
                            xalign 0.5
                            spacing 3
                            hbox:
                                xalign 0.5
                                spacing 6
                                text _b["roman"]:
                                    font gui.latin_serif_bold_font
                                    size 22
                                    color _b["color"]
                                text _b["name"]:
                                    font gui.serif_bold_font
                                    size 23
                                    color _b["color"]
                            text _b["note"]:
                                font gui.latin_serif_italic_font
                                size 18
                                color "#E8E3D8"
                                xalign 0.5
                            text ("共鸣：" + _b["owner"]):
                                size 16
                                color "#A8B2C4"
                                xalign 0.5

    ## 3. 左下方：五音序列槽与控制按钮 (x=28..1238, y=652..1056)
    frame:
        xpos 28
        ypos 652
        xsize 1210
        ysize 404
        padding (28, 22)
        background Frame("images/ui/panel_dark.png", Borders(36, 30, 36, 30))

        vbox:
            xfill True
            yfill True
            spacing 16

            hbox:
                xfill True
                text "✦ 当前敲击音律序列":
                    font gui.serif_bold_font
                    size 26
                    color gui.gold_bright_color
                    yalign 0.5

                hbox:
                    xalign 1.0
                    spacing 12
                    textbutton "↺ 重奏清空":
                        xsize 190
                        ysize 48
                        background Frame("images/ui/btn_idle.png", Borders(18, 8, 18, 8))
                        hover_background Frame("images/ui/btn_hover.png", Borders(18, 8, 18, 8))
                        sensitive (_seq_len > 0 and not _is_solved_seq)
                        text_size 20
                        text_idle_color "#E2DDD0"
                        text_hover_color "#C2F3FC"
                        text_xalign 0.5
                        text_yalign 0.5
                        action [Play("sound", audio.sfx_page_turn), Function(_bell_reset)]

                    textbutton ("✦ 请教黑曜凛 (提示 {}/3)".format(bell_hint_tier)):
                        xsize 286
                        ysize 48
                        background Frame("images/ui/btn_selected.png", Borders(18, 8, 18, 8))
                        hover_background Frame("images/ui/choice_hover.png", Borders(28, 8, 28, 8))
                        sensitive (bell_hint_tier < 3 and not _is_solved_seq)
                        text_size 20
                        text_idle_color gui.gold_bright_color
                        text_hover_color "#C2F3FC"
                        text_xalign 0.5
                        text_yalign 0.5
                        action Function(_bell_next_hint)

            ## 5 个音符插槽
            hbox:
                xalign 0.5
                spacing 20
                for _slot in range(5):
                    $ _has_note = (_slot < _seq_len)
                    frame:
                        xsize 210
                        ysize 168
                        padding (14, 14)
                        background Frame(
                            "images/ui/evidence_card_hover.png" if _has_note else "images/ui/evidence_card_idle.png",
                            Borders(18, 14, 18, 14),
                        )
                        vbox:
                            xalign 0.5
                            yalign 0.5
                            spacing 6
                            text ("第 {} 音".format(_slot + 1)):
                                size 17
                                color "#8E98AC"
                                xalign 0.5
                            if _has_note:
                                $ _sb = BELL_MAP[bell_sequence[_slot]]
                                text _sb["roman"]:
                                    font gui.latin_serif_bold_font
                                    size 34
                                    color _sb["color"]
                                    xalign 0.5
                                text _sb["name"]:
                                    font gui.serif_bold_font
                                    size 24
                                    color "#F4EFE2"
                                    xalign 0.5
                                text _sb["note"]:
                                    font gui.latin_serif_italic_font
                                    size 17
                                    color _sb["color"]
                                    xalign 0.5
                            else:
                                text "◇":
                                    size 36
                                    color "#485266"
                                    xalign 0.5
                                text "待敲击":
                                    size 19
                                    color "#6B7488"
                                    xalign 0.5

            ## 状态反馈条
            frame:
                xfill True
                ysize 66
                padding (20, 10)
                background Solid("#102A3ACC" if _is_solved_seq else ("#3A121CCC" if _is_wrong_seq else "#0E1422CC"))
                if _is_solved_seq:
                    text "✦ 五钟次第谐振共鸣！暗墙齿轮正在开启……":
                        font gui.serif_bold_font
                        size 23
                        color "#C2F3FC"
                        align (0.5, 0.5)
                else:
                    text bell_feedback:
                        size 21
                        color ("#FFAEBC" if _is_wrong_seq else "#DDE2EC")
                        align (0.5, 0.5)

    ## 4. 右侧：《五钟谐振铭》石碑诗谜与黑曜凛渐进提示 (x=1254..1892, y=104..1056)
    frame:
        xpos 1254
        ypos 104
        xsize 638
        ysize 952
        padding (30, 26)
        background Frame("images/ui/panel_dark.png", Borders(42, 36, 42, 36))

        vbox:
            xfill True
            yfill True
            spacing 18

            text "《五钟谐振铭》":
                font gui.serif_bold_font
                size 34
                color gui.gold_bright_color
                xalign 0.5

            frame:
                xfill True
                padding (26, 24)
                background Frame("gui/frame.png", Borders(24, 20, 24, 20))
                vbox:
                    spacing 14
                    text "「先以{color=#FF5E78}{b}赤樱{/b}{/color}镇深海之底，\n  再召{color=#7CE8FF}{b}苍霜{/b}{/color}定无声之核；":
                        font gui.text_font
                        size 25
                        color "#EDE8DC"
                        line_spacing 12
                    text "  {color=#C9A6F2}{b}薰月{/b}{/color}悬于{color=#7CE8FF}苍霜{/color}与{color=#E6B86A}{b}琥珀{/b}{/color}之隙，\n  {color=#E05A78}{b}绯蔷{/b}{/color}终归最高处的星穹。":
                        font gui.text_font
                        size 25
                        color "#EDE8DC"
                        line_spacing 12
                    text "  唯有五声次第成阶，暗匣方启。」":
                        font gui.text_font
                        size 23
                        color gui.gold_color

            ## 黑曜凛提示阶梯区
            frame:
                xfill True
                yfill True
                padding (22, 18)
                background Solid("#0B101CD8")
                vbox:
                    spacing 12
                    text "✦ 黑曜凛的钟室备忘":
                        font gui.interface_bold_font
                        size 22
                        color gui.ice_cyan_color

                    if bell_hint_tier == 0:
                        text "点击左侧上方五枚悬钟试听音阶。\n若在推理顺序上卡住，可随时点击【请教黑曜凛】获得逐步线索。":
                            size 20
                            color "#A8B2C6"
                            line_spacing 8
                    else:
                        viewport:
                            xfill True
                            yfill True
                            scrollbars "vertical"
                            mousewheel True
                            vbox:
                                spacing 12
                                for _ht in range(bell_hint_tier):
                                    frame:
                                        xfill True
                                        padding (16, 12)
                                        background Frame("gui/frame.png", Borders(16, 12, 16, 12))
                                        vbox:
                                            spacing 4
                                            text ("提示第 {} 阶：".format(_ht + 1)):
                                                size 17
                                                color gui.gold_bright_color
                                            text BELL_HINTS[_ht]:
                                                size 19
                                                color "#EAE4D6"
                                                line_spacing 6

    ## 5. 五音凑齐后的自动结算计时器（确保第5声完整敲响后再触发共鸣/回弹）
    if _is_solved_seq:
        timer 0.70 action Return("solved")
    elif _is_wrong_seq:
        timer 0.65 action [Play("sound", audio.sfx_bell_wrong), Function(_bell_wrong_reset)]

    key "game_menu" action ShowMenu("preferences")
