## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 商业级暗夜哥特巴洛克琉璃 UI 界面配置 screens.rpy

init offset = -1

################################################################################
## 持久偏好默认值由 game/systems/state_and_data.rpy 统一定义（此处仅做安全兜底校验）


init -1 python:
    import re as _re

    def _ensure_ui_prefs():
        if getattr(persistent, "snow_density", None) not in ("light", "heavy", "off"):
            persistent.snow_density = "light"
        if getattr(persistent, "high_contrast_text", None) is None:
            persistent.high_contrast_text = False
        if getattr(persistent, "textbox_ornaments", None) is None:
            persistent.textbox_ornaments = True
        if getattr(persistent, "click_fx", None) is None:
            persistent.click_fx = True
        if getattr(persistent, "touch_labels", None) is None:
            persistent.touch_labels = False
        if getattr(persistent, "loop_tier", None) not in (1, 2, 3):
            persistent.loop_tier = 1

    _ensure_ui_prefs()

    def _resolve_speaker_emblem(who):
        """Map speaker name to 1 of 7 circular gothic voice-part medallions."""
        if not who:
            return None
        clean = _re.sub(r"\{[^}]*\}", "", str(who)).strip()
        if "镜" in clean:
            return "images/ui/ornaments/emblem_mirror.png"
        if "栞" in clean:
            return "images/ui/ornaments/emblem_shiori.png"
        if "纱夜" in clean:
            return "images/ui/ornaments/emblem_saya.png"
        if "凛" in clean:
            return "images/ui/ornaments/emblem_rin.png"
        if "璃音" in clean:
            return "images/ui/ornaments/emblem_rion.png"
        if "奏" in clean:
            return "images/ui/ornaments/emblem_kanade.png"
        if "克莱因" in clean or "阿斯特蕾亚" in clean:
            return "images/ui/ornaments/emblem_klein.png"
        return None

    def _resolve_speaker_latin(who):
        """Map speaker name to medieval blackletter Latin inscription beside nameplate."""
        if not who:
            return ""
        clean = _re.sub(r"\{[^}]*\}", "", str(who)).strip()
        if "镜" in clean:
            return "Mirror"
        if "栞" in clean:
            return "Shiori"
        if "纱夜" in clean:
            return "Saya"
        if "凛" in clean:
            return "Rin"
        if "璃音" in clean:
            return "Rion"
        if "奏" in clean:
            return "Kanade"
        if "克莱因" in clean or "阿斯特蕾亚" in clean:
            return "Klein"
        return ""

    def _resolve_page_header_ornament(title_text):
        """Return exclusive 1200x90 baroque header ornament for each menu page."""
        t = str(title_text or "")
        if "心律" in t:
            return "images/ui/ornaments/bond_header.png"
        if "物证" in t:
            return "images/ui/ornaments/evidence_header.png"
        if "鉴赏" in t or "音乐" in t:
            return "images/ui/ornaments/gallery_header.png"
        if "乐章" in t or "章节" in t:
            return "images/ui/ornaments/chapter_header.png"
        if "历史" in t:
            return "images/ui/ornaments/history_header.png"
        if "保存" in t or "读取" in t or "档案" in t:
            return "images/ui/ornaments/save_header.png"
        if "设置" in t or "调律" in t:
            return "images/ui/ornaments/settings_header.png"
        return "images/ui/ornaments/gallery_header.png"

    def _get_loop_tier_info(tier=None):
        lv = tier if tier is not None else getattr(persistent, "loop_tier", 1)
        if lv == 2:
            return ("Ⅱ", "第二乐章 · 逆转回响", "#F2D48E", "时间齿轮已曾倒转，隐藏线索与真相共振已苏醒。")
        if lv >= 3:
            return ("Ⅲ", "第三乐章 · 无瑕共鸣", "#7FD8E8", "五重灵魂声纹共鸣全开，通往破晓第五和弦之路畅通。")
        return ("Ⅰ", "第一乐章 · 初始宿命", "#B8E0F6", "初次步入圣塞西莉亚琉璃钟楼的终夜旅途。")

    def _mixer_pct(mixer_name):
        try:
            return int(round(_preferences.get_mixer(mixer_name) * 100))
        except Exception:
            return 80

    def _reset_tuning_console():
        if hasattr(_preferences, "volumes"):
            _preferences.volumes["ambient"] = 0.80
        if hasattr(_preferences, "mute"):
            _preferences.mute["ambient"] = False
        persistent.snow_density = "light"
        persistent.high_contrast_text = False
        persistent.textbox_ornaments = True
        persistent.click_fx = True
        persistent.touch_labels = False

    CHAPTER_SELECT_NODES = [
        {
            "id": "prologue",
            "roman": "PROLOGUE",
            "label": "start",
            "title": "序章 · 无声之冬的第十三声",
            "time": "23:30 · 蚀声海崖中庭",
            "desc": "寒流吞没蚀声海崖，白鹭栞右眼的视音症在午夜前骤然悸动。",
            "tier": 1,
        },
        {
            "id": "act1",
            "roman": "ACT I",
            "label": "_chapter_jump_act1",
            "title": "第一幕 · 裂音之夜",
            "time": "23:45 · 琉璃大礼拜堂",
            "desc": "第十三声裂音钟响撕裂寂静，地下冰封玻璃棺与初场审诗圆桌。",
            "tier": 1,
        },
        {
            "id": "act2",
            "roman": "ACT II",
            "label": "_chapter_jump_act2",
            "title": "第二幕 · 回声碎裂",
            "time": "09:10 · 古谱档案阁与齿轮钟室",
            "desc": "档案阁余烬辨伪、青铜齿轮五钟音律调律，以及暴雨夜的大提琴断弦。",
            "tier": 1,
        },
        {
            "id": "bonds",
            "roman": "INTERLUDE",
            "label": "_chapter_jump_bonds",
            "title": "幕间 · 终夜前夕的心扉私语",
            "time": "22:30 · 雪夜少女寝室长廊",
            "desc": "决战前夜走近四位少女的灯火，唤醒尘封十三年的心律羁绊。",
            "tier": 1,
        },
        {
            "id": "act3",
            "roman": "ACT III",
            "label": "_chapter_jump_act3",
            "title": "第三幕 · 终夜审诗与破晓决断",
            "time": "00:00 · 审诗圆桌审判厅",
            "desc": "终极圆桌三重反转，揭开第零声部真相并迎向四大结局分支。",
            "tier": 1,
        },
    ]


################################################################################
## 基础全局样式
################################################################################

style default:
    properties gui.text_properties()
    language gui.language
    color gui.text_color
    outlines [(1, "#05070DB8", 0, 1)]

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    color gui.ice_cyan_color
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")

style button:
    properties gui.button_properties("button")
    hover_sound "audio/sfx/sfx_ui_hover.ogg"
    activate_sound "audio/sfx/sfx_ui_click.ogg"

style gui_button is button:
    background Frame("gui/button/idle_background.png", gui.button_borders, tile=gui.button_tile)
    hover_background Frame("gui/button/hover_background.png", gui.button_borders, tile=gui.button_tile)
    selected_idle_background Frame("gui/button/selected_idle_background.png", gui.button_borders, tile=gui.button_tile)
    selected_hover_background Frame("gui/button/selected_hover_background.png", gui.button_borders, tile=gui.button_tile)
    insensitive_background Frame("gui/button/insensitive_background.png", gui.button_borders, tile=gui.button_tile)

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5

style gui_button_text is button_text

style gui_label:
    left_padding 0
    right_padding 0

style gui_label_text is gui_text:
    properties gui.text_properties("label", accent=True)
    color gui.gold_bright_color
    font gui.interface_bold_font

style label_text is gui_label_text
style prompt_text is gui_text:
    properties gui.text_properties("prompt")

style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "images/ui/ornaments/slider_thumb_gem.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "images/ui/ornaments/slider_thumb_gem.png"

style tuning_slider is slider:
    xsize 312
    ysize 36
    thumb "images/ui/ornaments/slider_thumb_gem.png"
    thumb_offset 10

style witch_tuning_slider is slider:
    xsize 326
    ysize 34
    left_bar Frame("images/ui/witch/slider_crimson_cyan_bar.png", Borders(10, 0, 10, 0))
    right_bar Frame("images/ui/witch/slider_idle_bar.png", Borders(10, 0, 10, 0))
    hover_left_bar Frame("images/ui/witch/slider_crimson_cyan_bar.png", Borders(10, 0, 10, 0))
    hover_right_bar Frame("images/ui/witch/slider_idle_bar.png", Borders(10, 0, 10, 0))
    thumb "images/ui/ornaments/slider_thumb_gem.png"
    thumb_offset 12

style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)


################################################################################
## 游戏内 HUD 开关
################################################################################

default quick_menu = True
default hud_enabled = True


################################################################################
## 对话画面 Say Screen & 动态发光 CTC 光标
################################################################################

screen ctc(ctc_arg=None):
    zorder 120
    if renpy.get_screen("say"):
        $ _sm_ctc = renpy.variant("small")
        add "images/ui/ornaments/ctc_fork.png" at ctc_float:
            xpos 1742
            yalign 1.0
            yoffset (-72 if _sm_ctc else -60)


screen say(who, what):
    $ _sm = renpy.variant("small")

    ## 左上角地点与钟楼时刻指示牌
    if quick_menu and getattr(store, "hud_enabled", True):
        $ _loc = getattr(store, "current_location", "")
        $ _tm = getattr(store, "current_time_str", "")
        if _loc or _tm:
            frame:
                style "hud_location_frame"
                xpadding (38 if _sm else 34)
                ypadding (12 if _sm else 10)
                hbox:
                    spacing 14
                    yalign 0.5
                    if _tm:
                        text _tm:
                            font gui.latin_serif_bold_font
                            size (28 if _sm else 23)
                            color gui.ice_cyan_color
                    if _tm and _loc:
                        text "·":
                            color gui.gold_color
                            size (28 if _sm else 23)
                    if _loc:
                        text _loc:
                            font gui.interface_text_font
                            size (27 if _sm else 22)
                            color gui.gold_bright_color

        ## 右上角系统快捷 HUD
        hbox:
            style "hud_top_right_hbox"

            $ _ev_list = getattr(store, "evidence_list", None)
            if _ev_list is None:
                $ _ev_list = getattr(store, "collected_evidence", None)
            $ _ev_new = getattr(store, "evidence_new_flag", False)
            $ _ev_total = len(getattr(store, "EVIDENCE_ORDER", [])) or 15
            $ _ev_label = ("物证簿 ({}/{}){}".format(len(_ev_list), _ev_total, " •" if _ev_new else "")) if _ev_list is not None else "物证簿"

            textbutton _ev_label:
                style "hud_pill_button"
                action ShowMenu("evidence_screen")

            textbutton _("心律档案"):
                style "hud_pill_button"
                action ShowMenu("bond_screen")

            textbutton _("鉴赏室"):
                style "hud_pill_button"
                action ShowMenu("gallery_screen")

            textbutton _("系统菜单"):
                style "hud_pill_button"
                action ShowMenu("preferences")

    ## 底部精雕黑曜石琉璃对话框
    window:
        id "window"

        ## 高对比度文字增强底衬（动态适配 gui.textbox_height）
        if persistent.high_contrast_text:
            add Solid("#060812D8", xsize=1728, ysize=(gui.textbox_height - 64), xpos=96, ypos=34)

        ## 动态点缀：四角呼吸蔷薇微光 + 右上角缓慢旋转青铜齿轮 + 边框专属微粒子
        if persistent.textbox_ornaments:
            add _textbox_particle_ribbon

            add "images/ui/ornaments/textbox_corner_glow.png" at ornament_breathe:
                xpos 80
                ypos 24

            add Transform("images/ui/ornaments/textbox_corner_glow.png", xzoom=-1) at ornament_breathe:
                xpos 1660
                ypos 24

            add "images/ui/ornaments/textbox_gear.png" at gear_slow_spin:
                xpos 1788
                ypos 56
                zoom 0.70

            add "images/ui/witch/mini_rose_bud.png":
                xpos 92
                yalign 1.0
                yoffset -20
                zoom 0.54
                alpha 0.86

            add "images/ui/witch/mini_crescent_star.png":
                xpos 1798
                yalign 1.0
                yoffset -20
                zoom 0.56
                alpha 0.88

        if who is not None:
            $ _spk_emblem = _resolve_speaker_emblem(who)
            $ _spk_latin = _resolve_speaker_latin(who)
            if _spk_emblem:
                add _spk_emblem at emblem_appear:
                    xpos 58
                    ypos -38
                    xsize 86
                    ysize 86

            window:
                id "namebox"
                style "namebox"
                hbox:
                    spacing 14
                    yalign 0.5
                    text who id "who" style "say_label"
                    if _spk_latin:
                        text _spk_latin:
                            font gui.witch_blackletter_font
                            size 22
                            color "#7FE8FF"
                            yalign 0.62
                            outlines [(2, "#060812E0", 0, 1)]

        text what id "what":
            style "say_dialogue"
            if persistent.high_contrast_text:
                color "#FFFFFF"
                outlines [(2, "#000000FF", 0, 1)]

    ## 说话人左侧头像 SideImage（非移动端）
    if not renpy.variant("small"):
        add SideImage() xalign 0.03 yalign 1.0


init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label

style window:
    xalign 0.5
    xsize 1920
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    background Transform("images/ui/textbox_bg.png", xsize=1920, ysize=gui.textbox_height)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    ypos gui.name_ypos
    ysize gui.namebox_height
    background Frame("images/ui/namebox_bg.png", gui.namebox_borders, tile=gui.namebox_tile)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    font gui.witch_xinwei_font
    color gui.gold_bright_color
    xalign gui.name_xalign
    yalign 0.5
    outlines [(2, "#060812E5", 0, 1)]

style say_dialogue:
    properties gui.text_properties("dialogue")
    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos
    line_spacing 10
    adjust_spacing False
    outlines [(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)]

style hud_location_frame is empty:
    xpos 36
    ypos 24
    xpadding 30
    ypadding 10
    background Frame("images/ui/witch/hud_glass_pill_idle.png", Borders(28, 10, 28, 10))

style hud_top_right_hbox is hbox:
    xalign 1.0
    xoffset -36
    ypos 24
    spacing 12

style hud_pill_button is button:
    ysize (56 if renpy.variant("small") else 48)
    xpadding (32 if renpy.variant("small") else 26)
    ypadding 6
    background Frame("images/ui/witch/hud_glass_pill_idle.png", Borders(28, 10, 28, 10))
    hover_background Frame("images/ui/witch/hud_glass_pill_hover.png", Borders(28, 10, 28, 10))
    selected_background Frame("images/ui/witch/hud_glass_pill_selected.png", Borders(28, 10, 28, 10))

style hud_pill_button_text is gui_text:
    size (26 if renpy.variant("small") else 22)
    font gui.witch_xinwei_font
    color "#EFE6D4"
    hover_color "#8CF0FF"
    selected_color "#F6DA92"
    outlines [(1, "#060812D8", 0, 1)]
    yalign 0.5
    xalign 0.5


################################################################################
## 文本输入画面 Input Screen
################################################################################

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos
            spacing 14

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")
    color gui.gold_bright_color

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width
    color gui.ice_cyan_color


################################################################################
## 分支选择画面 Choice Screen
################################################################################

screen choice(items):
    style_prefix "choice"
    default hovered_choice = -1

    vbox:
        for idx, i in enumerate(items):
            $ _c_roman = ("I", "II", "III", "IV", "V", "VI", "VII", "VIII")[idx] if idx < 8 else str(idx + 1)
            button:
                style "choice_button"
                hover_sound audio.sfx_ui_hover
                activate_sound audio.sfx_ui_click
                hovered SetScreenVariable("hovered_choice", idx)
                unhovered SetScreenVariable("hovered_choice", -1)
                action i.action
                at choice_appear(idx * 0.06)

                hbox:
                    align (0.5, 0.5)
                    spacing 14
                    text _c_roman:
                        font gui.witch_castellar_font
                        size 21
                        color ("#5CEBFF" if hovered_choice == idx else gui.gold_bright_color)
                        yalign 0.5
                        outlines [(2, "#060812E8", 0, 1)]
                    text "·":
                        size 22
                        color ("#E02A58" if hovered_choice == idx else "#8A94B0")
                        yalign 0.5
                    text i.caption:
                        font gui.witch_xinwei_font
                        size gui.choice_button_text_size
                        color ("#FFFFFF" if hovered_choice == idx else "#EFE8D8")
                        yalign 0.5
                        outlines [(2, "#060812E8", 0, 1)]

style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 430
    yanchor 0.5
    spacing gui.choice_spacing

style choice_button:
    xsize gui.choice_button_width
    ysize gui.choice_button_height
    padding gui.choice_button_borders.padding
    background Frame("images/ui/choice_idle.png", gui.choice_button_borders, tile=gui.choice_button_tile)
    hover_background Frame("images/ui/choice_hover.png", gui.choice_button_borders, tile=gui.choice_button_tile)
    insensitive_background Frame("images/ui/choice_idle.png", gui.choice_button_borders, tile=gui.choice_button_tile)

style choice_button_text:
    properties gui.text_properties("choice_button")
    xalign 0.5
    yalign 0.5
    text_align 0.5
    outlines [(1, "#05070DE0", 0, 1)]


################################################################################
## 底部快捷菜单 Quick Menu
################################################################################

screen quick_menu():

    zorder 100

    if quick_menu and not main_menu:

        frame:
            xalign 0.5
            yalign 1.0
            yoffset -6
            xpadding 86
            ypadding 4
            background Frame("images/ui/witch/quick_bar_ribbon.png", Borders(140, 8, 140, 8))

            hbox:
                style_prefix "quick"
                style "quick_menu"

                text "✦":
                    size 16
                    color "#7FD8E8AA"
                    yalign 0.5

                $ _pc_qm = [
                    (_("回退"), Rollback()),
                    (_("历史"), ShowMenu("history")),
                    (_("快进"), Skip()),
                    (_("自动"), Preference("auto-forward", "toggle")),
                    (_("存档"), ShowMenu("save")),
                    (_("读档"), ShowMenu("load")),
                    (_("快存"), QuickSave()),
                    (_("快读"), QuickLoad()),
                    (_("设置"), ShowMenu("preferences")),
                ]
                for _qi, (_ql, _qa) in enumerate(_pc_qm):
                    if _qi > 0:
                        text "·":
                            size 18
                            color "#D4AF6A68"
                            yalign 0.5
                    textbutton _ql:
                        xpadding 12
                        ypadding 4
                        background None
                        hover_background Frame("images/ui/witch/quick_item_glow.png", Borders(18, 6, 18, 6))
                        selected_background Frame("images/ui/witch/quick_item_glow.png", Borders(18, 6, 18, 6))
                        text_font gui.witch_xinwei_font
                        text_size 23
                        text_idle_color "#DDD6C8"
                        text_hover_color "#8CF0FF"
                        text_selected_color "#F6DA92"
                        text_insensitive_color "#68708688"
                        text_outlines [(2, "#05070FE8", 0, 1)]
                        action _qa

                text "✦":
                    size 16
                    color "#E04068AA"
                    yalign 0.5

init python:
    config.overlay_screens.append("quick_menu")

style quick_menu is hbox
style quick_button is button
style quick_button_text is button_text

style quick_menu:
    xalign 0.5
    yalign 0.5
    spacing 12

style quick_button:
    padding gui.quick_button_borders.padding
    background None
    hover_background None

style quick_button_text:
    properties gui.text_properties("quick_button")
    font gui.interface_text_font


################################################################################
## 导航菜单 Navigation Screen
################################################################################

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        ypos 142
        spacing 9

        if main_menu:

            $ _latest_slot = renpy.newest_slot()

            textbutton _("开始终夜"):
                action Start("start_with_loading")

            textbutton _("继续审诗"):
                action If(_latest_slot, FileLoad(_latest_slot, confirm=False, slot=True), NullAction())
                sensitive (_latest_slot is not None)

            textbutton _("乐章回溯"):
                action ShowMenu("chapter_select_screen")

            textbutton _("读取档案"):
                action ShowMenu("load")

            textbutton _("鉴赏室"):
                action ShowMenu("gallery_screen")

            textbutton _("音乐室"):
                action ShowMenu("music_room_screen")

            textbutton _("调律控制台"):
                action ShowMenu("preferences")

            textbutton _("关于本作"):
                action ShowMenu("about")

            if renpy.variant("pc"):
                textbutton _("退出游戏"):
                    action Quit(confirm=False)

        else:

            textbutton _("历史对话") action ShowMenu("history")
            textbutton _("保存档案") action ShowMenu("save")
            textbutton _("读取档案") action ShowMenu("load")
            textbutton _("物证簿") action ShowMenu("evidence_screen")
            textbutton _("心律档案") action ShowMenu("bond_screen")
            textbutton _("乐章回溯") action ShowMenu("chapter_select_screen")
            textbutton _("调律控制台") action ShowMenu("preferences")
            textbutton _("操作指南") action ShowMenu("help")
            textbutton _("关于本作") action ShowMenu("about")

            if _in_replay:
                textbutton _("结束回想") action EndReplay(confirm=True)
            else:
                textbutton _("返回标题") action MainMenu()

            if renpy.variant("pc"):
                textbutton _("退出游戏") action Quit(confirm=True)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    xsize gui.navigation_button_width
    ysize (56 if renpy.variant("small") else 52)
    padding (20, 6, 20, 6)
    background Frame("images/ui/btn_idle.png", Borders(24, 10, 24, 10))
    hover_background Frame("images/ui/btn_hover.png", Borders(24, 10, 24, 10))
    selected_idle_background Frame("images/ui/btn_selected.png", Borders(24, 10, 24, 10))
    selected_hover_background Frame("images/ui/btn_selected.png", Borders(24, 10, 24, 10))

style navigation_button_text:
    properties gui.text_properties("navigation_button")
    font gui.interface_text_font
    size (30 if renpy.variant("small") else 24)
    xalign 0.5
    yalign 0.5
    idle_color "#DDD6C8"
    hover_color "#C2F3FC"
    selected_color "#F2D48E"
    insensitive_color "#565D6D"


################################################################################
## 主菜单画面 Main Menu（7 图大片丝滑轮播 + 魔女异形燕尾弧形排布 + 双端自适应）
################################################################################

screen main_menu():

    tag menu

    default carousel_idx = 0
    default carousel_prev = 0
    default hover_btn_idx = -1
    $ _sm = renpy.variant("small")

    timer 6.5 repeat True action [SetScreenVariable("carousel_prev", carousel_idx), SetScreenVariable("carousel_idx", (carousel_idx + 1) % len(MENU_CAROUSEL_SLIDES))]

    ## 1. 十二张主题戏剧大片丝滑交叉叠化（首帧立显无黑屏，切图底层静驻不跳变、顶层 1.45s 渐入推进）
    add Solid("#070512")
    if carousel_prev != carousel_idx:
        $ _prev_slide_img = MENU_CAROUSEL_SLIDES[carousel_prev][0]
        add _prev_slide_img at witch_carousel_out

    for _si, (_slide_img, _slide_cn, _slide_en) in enumerate(MENU_CAROUSEL_SLIDES):
        if carousel_idx == _si:
            if carousel_prev == carousel_idx:
                add _slide_img at witch_carousel_initial
            else:
                add _slide_img at witch_carousel_in

    ## 2. 右侧半透明旋转哥特星盘钟表 + 左侧 Title 炼金星芒法阵
    add "images/ui/ornaments/menu_clock_dial.png" at clock_dial_spin:
        xpos 1460
        ypos 520
        alpha 0.44

    add "images/ui/witch/witch_crest_halo.png" at witch_halo_rotate_slow:
        xpos 325
        ypos 235
        alpha 0.45

    ## 3. 魔女多层次动态粒子与暗角蒙版
    add _witch_ambient_menu_fx
    add "images/ui/vignette_dark.png" alpha 0.72
    add "gui/overlay/main_menu.png"

    ## 4. 右上角悬垂柔和摇曳的鎏金琉璃铃铛挂坠
    add "images/ui/witch/mini_bell_pendant.png" at witch_bell_sway:
        xpos 1842
        ypos -6
        alpha 0.94

    ## 5. 非对称艺术书法主标题排版
    fixed:
        xpos 82
        ypos (44 if _sm else 54)
        xsize 700
        ysize 320

        text "Act I – III  ·  St. Cecilia Belfry":
            xpos 24
            ypos 8
            font gui.witch_blackletter_font
            size (26 if _sm else 24)
            color "#DEC696"
            outlines [(2, "#06040D", 0, 1)]

        text _("琉璃钟楼"):
            xpos 8
            ypos 42
            font gui.witch_xinwei_font
            size (90 if _sm else 86)
            color gui.gold_bright_color
            outlines [(4, "#06040EF5", 0, 2)]

        add "images/ui/witch/title_slash_ornament.png":
            xpos 0
            ypos 136
            xsize 660
            ysize 76

        add "images/ui/witch/mini_wax_seal.png" at witch_wax_seal_pulse:
            xpos 626
            ypos 152
            zoom 0.84

        text _("的终夜审诗"):
            xpos 186
            ypos 194
            font gui.witch_xingkai_font
            size (62 if _sm else 58)
            color gui.cyan_bright_color
            outlines [(3, "#06040EF0", 0, 2)]

        text "Nocturne of Glass Bells":
            xpos 34
            ypos 262
            font gui.witch_vivaldi_font
            size (44 if _sm else 42)
            color "#E8D2A0"
            outlines [(2, "#06040ED0", 0, 1)]

    ## 6. 七枚非矩形魔女燕尾符文按钮（桌面 430x76 / 手机 small 480x84 自适应放大）
    $ _latest_slot = renpy.newest_slot()
    $ _bw = 480 if _sm else 430
    $ _bh = 84 if _sm else 76
    $ _mm_items = [
        ("开启审诗", "START", "images/ui/witch/ico_start.png", Start("start_with_loading"), True, 0),
        ("续奏残章", "CONTINUE", "images/ui/witch/ico_continue.png", If(_latest_slot, FileLoad(_latest_slot, confirm=False, slot=True), NullAction()), _latest_slot is not None, 26),
        ("记忆档案", "ARCHIVE", "images/ui/witch/ico_load.png", ShowMenu("load"), True, 48),
        ("乐章回溯", "CHAPTERS", "images/ui/witch/ico_chapter.png", ShowMenu("chapter_select_screen"), True, 56),
        ("鉴赏画廊", "GALLERY", "images/ui/witch/ico_gallery.png", ShowMenu("gallery_screen"), True, 46),
        ("调律控制台", "TUNING", "images/ui/witch/ico_settings.png", ShowMenu("preferences"), True, 26),
    ]
    if renpy.variant("pc"):
        $ _mm_items.append(("辞别钟楼", "LEAVE", "images/ui/witch/ico_quit.png", Quit(confirm=False), True, 4))
    else:
        $ _mm_items.append(("留声音乐室", "MUSIC", "images/ui/witch/ico_quit.png", ShowMenu("music_room_screen"), True, 4))

    vbox:
        xpos 78
        ypos (372 if _sm else 388)
        spacing (7 if _sm else 8)

        for _bi, (_b_cn, _b_en, _b_ico, _b_act, _b_sens, _b_arc_x) in enumerate(_mm_items):
            button at witch_btn_item(_bi * 0.055):
                xsize _bw
                ysize _bh
                xoffset _b_arc_x
                background Transform("images/ui/witch/btn_witch_idle.png", xsize=_bw, ysize=_bh)
                hover_background Transform("images/ui/witch/btn_witch_hover.png", xsize=_bw, ysize=_bh)
                insensitive_background Transform("images/ui/witch/btn_witch_idle.png", xsize=_bw, ysize=_bh, alpha=0.45)
                hover_sound audio.sfx_ui_hover
                activate_sound audio.sfx_ui_click
                sensitive _b_sens
                hovered SetScreenVariable("hover_btn_idx", _bi)
                unhovered SetScreenVariable("hover_btn_idx", -1)
                action _b_act

                fixed:
                    xysize (_bw, _bh)
                    add _b_ico:
                        xpos (50 if _sm else 45)
                        ypos (_bh // 2)
                        anchor (0.5, 0.5)
                        zoom (1.12 if _sm else 1.0)
                        alpha (1.0 if _b_sens else 0.45)

                    text _b_cn:
                        xpos (102 if _sm else 94)
                        yalign 0.5
                        font gui.witch_xinwei_font
                        size (38 if _sm else 32)
                        color ("#C8F6FF" if (hover_btn_idx == _bi and _b_sens) else ("#EFE7D2" if _b_sens else "#666C7E"))
                        outlines [(2, "#06040EE0", 0, 1)]

                    text _b_en:
                        xpos (_bw - 64)
                        xanchor 1.0
                        yalign 0.54
                        font gui.witch_castellar_font
                        size (19 if _sm else 16)
                        color ("#F2D48E" if (hover_btn_idx == _bi and _b_sens) else ("#9B8A68" if _b_sens else "#4E5362"))

                    if hover_btn_idx == _bi and _b_sens:
                        add "images/ui/witch/mini_wax_seal.png":
                            xpos (_bw - 38)
                            ypos 18
                            anchor (0.5, 0.5)
                            zoom 0.48

    ## 7. 右下角斜切紧凑周目徽章 + 七图轮播角色铭签 & 七枚月相切换点（绝不遮挡栞面部）
    $ _lt_roman, _lt_title, _lt_col, _lt_desc = _get_loop_tier_info()

    vbox:
        xalign 1.0
        xoffset -44
        yalign 1.0
        yoffset -28
        spacing 10

        ## 周目星象小印章 + 音乐室快捷入口
        hbox:
            xalign 1.0
            spacing 12

            textbutton _("♪ 留声室"):
                style "hud_pill_button"
                text_size (26 if _sm else 22)
                action ShowMenu("music_room_screen")

            frame:
                padding (26, 8)
                background Frame("images/ui/witch/hud_glass_pill_selected.png", Borders(28, 10, 28, 10))
                hbox:
                    spacing 8
                    yalign 0.5
                    add "images/ui/witch/mini_hourglass.png":
                        zoom (0.54 if _sm else 0.48)
                        yalign 0.5
                    text ("LOOP {} · {}".format(_lt_roman, _lt_title)):
                        font gui.witch_castellar_font
                        size (22 if _sm else 18)
                        color _lt_col
                        yalign 0.5

        ## 角色曲名铭签飘带（通透暗夜玻璃质感，首帧立显、切图平滑淡入）
        frame:
            xalign 1.0
            padding (28, 10)
            background Frame("images/ui/witch/hud_glass_pill_idle.png", Borders(28, 12, 28, 12))
            for _ci, (_cs_img, _cs_cn, _cs_en) in enumerate(MENU_CAROUSEL_SLIDES):
                if carousel_idx == _ci:
                    hbox:
                        spacing 12
                        yalign 0.5
                        add "images/ui/witch/mini_crescent_star.png":
                            zoom (0.56 if _sm else 0.50)
                            yalign 0.5
                        vbox:
                            spacing 2
                            text _cs_cn:
                                font gui.witch_xingkai_font
                                size (32 if _sm else 26)
                                color gui.gold_bright_color
                                xalign 1.0
                                outlines [(2, "#05040BE0", 0, 1)]
                            text _cs_en:
                                font gui.witch_vivaldi_font
                                size (24 if _sm else 20)
                                color "#5CEBFF"
                                xalign 1.0
                                outlines [(1, "#05040BE0", 0, 1)]

        ## 12 枚月相琉璃菱形切换点 + 版本号
        hbox:
            xalign 1.0
            spacing 16
            yalign 0.5

            text "Ver. [config.version]  ·  ST. CECILIA BELFRY":
                font gui.latin_serif_italic_font
                size (22 if _sm else 19)
                color "#C4CAE0"
                yalign 0.5
                outlines [(2, "#05040BE0", 0, 1)]

            hbox:
                spacing 2
                yalign 0.5
                for _di in range(len(MENU_CAROUSEL_SLIDES)):
                    $ _dot_active = (carousel_idx == _di)
                    button:
                        xysize ((38, 38) if _sm else (32, 32))
                        background None
                        hover_sound audio.sfx_ui_hover
                        activate_sound audio.sfx_ui_click
                        action [SetScreenVariable("carousel_prev", carousel_idx), SetScreenVariable("carousel_idx", _di)]
                        text ("✦" if _dot_active else "◇"):
                            align (0.5, 0.5)
                            size ((26 if _dot_active else 20) if _sm else (22 if _dot_active else 17))
                            color ("#5CEBFF" if _dot_active else ("#E02A58" if _di % 2 == 1 else "#8A82A8"))
                            outlines [(1, "#05040B", 0, 1)]


################################################################################
## 通用系统菜单框架 Game Menu（自动挂载对应页面专属 1200x90 顶栏纹饰）
################################################################################

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        if renpy.loadable("images/cg/cg_title_main.png"):
            add "images/cg/cg_title_main.png"
        elif renpy.loadable("images/cg/cg_title_main.jpg"):
            add "images/cg/cg_title_main.jpg"
        elif renpy.loadable("images/cg/cg_title_main.webp"):
            add "images/cg/cg_title_main.webp"
        else:
            add gui.main_menu_background
    else:
        add gui.game_menu_background

    add "gui/overlay/game_menu.png"
    add "images/ui/vignette_dark.png"

    ## 顶部专属页面哥特纹饰条（1200x90 悬浮于主面板上方，绝不侵占面板内部 1288x744 空间）
    $ _hdr_ornament = _resolve_page_header_ornament(title)
    add _hdr_ornament:
        xpos 556
        ypos 22
        xsize 1200
        ysize 90

    ## 右侧主内容哥特鎏金暗面板
    frame:
        style "game_menu_panel_frame"
        at ui_panel_appear

        frame:
            style "game_menu_content_frame"

            if scroll == "viewport":
                viewport:
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True
                    side_yfill True

                    vbox:
                        spacing spacing
                        transclude

            elif scroll == "vpgrid":
                vpgrid:
                    cols 1
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True
                    side_yfill True
                    spacing spacing
                    transclude

            else:
                transclude

    use navigation

    textbutton _("返回"):
        style "return_button"
        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_panel_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_vscrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_panel_frame:
    xpos 456
    ypos 128
    xsize 1400
    ysize 840
    padding (56, 48, 56, 48)
    background Frame("images/ui/panel_dark.png", Borders(48, 48, 48, 48))

style game_menu_content_frame:
    xfill True
    yfill True

style game_menu_viewport:
    xfill True
    yfill True

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 16

style game_menu_label:
    xpos gui.navigation_xpos
    ypos 38
    ysize 78

style game_menu_label_text:
    font gui.witch_xinwei_font
    size 46
    color gui.gold_bright_color
    yalign 0.5
    outlines [(3, "#05070DE0", 0, 2)]

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -44


## （乐章回溯界面 screen chapter_select_screen 已由 game/systems/gallery_and_bonds.rpy 完整实现）


################################################################################
## 音乐室画面 Music Room Screen（内置完整 12 首 Flow Music OST 留声播放）
################################################################################

init 1 python:
    nocturne_mr = MusicRoom(fadeout=0.8, fadein=0.6, loop=True, single_track=True)

    NOCTURNE_TRACKS = [
        (_safe_audio("audio/bgm/bgm_intro_overture.ogg", "audio/bgm/bgm_title.ogg"), "00. 序幕 · 琉璃钟楼开幕诗篇", "C# Minor · 76 BPM", "Flow Music 呈献的开屏抒情哥特弦乐与琉璃钟声开幕序曲。"),
        ("audio/bgm/bgm_title.ogg", "01. 终夜序曲 · 琉璃钟楼之夜", "D Minor · 72 BPM", "琉璃八音盒、钢琴与圣堂管风琴交织的宿命主题。"),
        ("audio/bgm/bgm_daily_snow.ogg", "02. 落雪回廊 · 寂静白昼", "F Major · 80 BPM", "寒冬落雪下暂时宁静的学院日常与淡淡怀想。"),
        ("audio/bgm/bgm_mystery_corridor.ogg", "03. 共鸣长廊 · 裂痕回响", "C Minor · 76 BPM", "低沉大提琴与零星玻璃谐音勾勒的未知疑云。"),
        ("audio/bgm/bgm_investigation.ogg", "04. 音叉搜证 · 时钟刻度", "A Minor · 96 BPM", "精准机械节拍与拨弦引领的现场勘查与推演。"),
        ("audio/bgm/bgm_trial_debate.ogg", "05. 审诗圆桌 · 锋芒对质", "E Minor · 116 BPM", "巴洛克管风琴、定音鼓与急促弦乐驱动的辩论高潮。"),
        ("audio/bgm/bgm_synesthesia.ogg", "06. 视音联觉 · 棱镜波纹", "F# Minor · 64 BPM", "空灵玻璃泛音与漂浮弦乐构筑的声波精神视界。"),
        ("audio/bgm/bgm_tragedy_confession.ogg", "07. 冰封自白 · 迟来的挽歌", "G Minor · 66 BPM", "深沉钢琴独奏与悲恸大提琴倾诉的往事与悔恨。"),
        ("audio/bgm/bgm_dawn_true.ogg", "08. 破晓第五和弦 · 黄金黎明", "D Major · 84 BPM", "雪霁天晴时分响彻圣塞西莉亚穹顶的希望终曲。"),
        (_safe_audio("audio/bgm/bgm_tea_parlor.ogg", "audio/bgm/bgm_daily_snow.ogg"), "09. 温室茶会 · 暖灯蔷薇", "G Major · 82 BPM", "炉火暖灯与红茶氤氲中流淌的温馨巴洛克室内乐小品。"),
        (_safe_audio("audio/bgm/bgm_trial_climax.ogg", "audio/bgm/bgm_trial_debate.ogg"), "10. 真相击碎 · 终极指证", "E Minor · 132 BPM", "终极真相击碎谎言瞬间的狂风骤雨式交响与圣咏冲刺。"),
        (_safe_audio("audio/bgm/bgm_moonlight_bond.ogg", "audio/bgm/bgm_daily_snow.ogg"), "11. 月下心律 · 少女羁绊", "Ab Major · 70 BPM", "月光洒落露台之际五位少女彼此共鸣的温柔竖琴与钢琴二重奏。"),
        (_safe_audio("audio/bgm/bgm_academy_morning.ogg", "audio/bgm/bgm_daily_snow.ogg"), "12. 冬日晨钟 · 学院新晓", "C Major · 96 BPM", "冬日阳光透过彩绘玻璃窗洒向积雪庭院的明朗晨曲。"),
        (_safe_audio("audio/bgm/bgm_library_waltz.ogg", "audio/bgm/bgm_tea_parlor.ogg"), "13. 古籍书阁 · 午后圆舞曲", "A Major · 86 BPM", "旧书阁壁炉旁大键琴与单簧管交织的优雅三拍子小品。"),
        (_safe_audio("audio/bgm/bgm_starlight_rooftop.ogg", "audio/bgm/bgm_moonlight_bond.ogg"), "14. 星夜天台 · 琉璃八音盒", "F Major · 72 BPM", "冬夜星空下纯澈八音盒与中提琴低声倾诉的温柔夜曲。"),
        (_safe_audio("audio/bgm/bgm_silver_duet.ogg", "audio/bgm/bgm_tea_parlor.ogg"), "15. 双琴合奏 · 银色和弦", "G Major · 80 BPM", "钢琴与大提琴彼此呼应、象征和解与默契的室内乐二重奏。"),
        (_safe_audio("audio/bgm/bgm_truth_resolve.ogg", "audio/bgm/bgm_trial_debate.ogg"), "16. 破晓前奏 · 坚定誓言", "D Major · 114 BPM", "抛开阴霾、以坚定信念迈向真相破晓的昂扬弦乐推进曲。"),
        (_safe_audio("audio/bgm/bgm_afterglow_epilogue.ogg", "audio/bgm/bgm_dawn_true.ogg"), "17. 雪霁余晖 · 钟楼尾声", "E Major · 78 BPM", "漫长冬夜落幕后、暖阳与木吉他伴随微笑收尾的治愈终章。"),
        (_safe_audio("audio/bgm/bgm_char_shiori.ogg", "audio/bgm/bgm_daily_snow.ogg"), "18. 栞之主题 · 银雪与失律音叉", "E Major · 84 BPM", "清冷而坚定的钢片琴与独奏钢琴，勾勒白鹭栞独行雪夜的心境。"),
        (_safe_audio("audio/bgm/bgm_char_saya.ogg", "audio/bgm/bgm_tea_parlor.ogg"), "19. 纱夜之主题 · 温室白山茶", "F Major · 76 BPM", "温柔大提琴、竖琴与长笛交织，如同温室中静静绽放的白山茶花。"),
        (_safe_audio("audio/bgm/bgm_char_rin.ogg", "audio/bgm/bgm_tea_parlor.ogg"), "20. 凛之主题 · 琥珀怀表与红茶", "D Major · 108 BPM", "轻快拨弦与灵动古键琴，映照黑曜凛嘴硬心软的学院午后。"),
        (_safe_audio("audio/bgm/bgm_char_rion.ogg", "audio/bgm/bgm_moonlight_bond.ogg"), "21. 璃音之主题 · 星尘竖琴曲", "Eb Major · 74 BPM", "空灵竖琴与八音盒碎响，陪伴雾岛璃音仰望冬夜星空的秘密。"),
        (_safe_audio("audio/bgm/bgm_char_kanade.ogg", "audio/bgm/bgm_daily_snow.ogg"), "22. 奏之主题 · 暖阳绯樱华尔兹", "A Major · 102 BPM", "明朗热情的独奏小提琴与木吉他圆舞曲，宛如绯樱奏带来的冬日暖阳。"),
        (_safe_audio("audio/bgm/bgm_chapel_sunbeam.ogg", "audio/bgm/bgm_dawn_true.ogg"), "23. 圣堂晨曦 · 彩窗虹光", "C Major · 80 BPM", "沐浴在七彩玻璃晨光中的圣堂管风琴赞歌，庄严而充满希冀。"),
        (_safe_audio("audio/bgm/bgm_rainy_window.ogg", "audio/bgm/bgm_tea_parlor.ogg"), "24. 融雪听窗 · 炉火私语", "Bb Major · 72 BPM", "毛毡钢琴与尼龙弦吉他的轻柔对话，伴随窗外雪融的温暖夜谈。"),
        (_safe_audio("audio/bgm/bgm_memory_musicbox.ogg", "audio/bgm/bgm_moonlight_bond.ogg"), "25. 旧日八音盒 · 童谣残响", "F Major · 76 BPM", "古董八音盒与轻柔竖琴唤起的珍贵童年回忆与温柔摇篮曲。"),
        (_safe_audio("audio/bgm/bgm_grand_concert.ogg", "audio/bgm/bgm_dawn_true.ogg"), "26. 圣夜协奏曲 · 五重奏华章", "G Major · 112 BPM", "钢琴、小提琴、大提琴、竖琴与长笛齐鸣的辉煌冬夜五重奏华章。"),
        (_safe_audio("audio/bgm/bgm_spring_thaw.ogg", "audio/bgm/bgm_dawn_true.ogg"), "27. 冬去春来 · 钟声新章", "D Major · 98 BPM", "冰雪消融、春风拂过钟楼尖顶之际，迈向全新未来的明快进行曲。"),
    ]

    for _t_file, _t_title, _t_meta, _t_desc in NOCTURNE_TRACKS:
        nocturne_mr.add(_t_file, always_unlocked=True)


screen music_room_screen():

    tag menu

    use game_menu(_("音乐室 · 钟楼留声室"), scroll="viewport"):

        vbox:
            spacing 16

            $ _now_playing = renpy.music.get_playing(channel="music")
            $ _current_title = "尚未播放"
            for _tf, _tt, _tm, _td in NOCTURNE_TRACKS:
                if _now_playing == _tf:
                    $ _current_title = _tt

            frame:
                xfill True
                padding (24, 16)
                background Frame("gui/frame.png", Borders(24, 16, 24, 16))
                hbox:
                    xfill True
                    yalign 0.5
                    vbox:
                        spacing 4
                        text _("当前共振曲目"):
                            size 19
                            color gui.ice_cyan_color
                        text _current_title:
                            font gui.serif_bold_font
                            size 28
                            color gui.gold_bright_color

                    hbox:
                        xalign 1.0
                        yalign 0.5
                        spacing 12
                        textbutton _("上一首") style "hud_pill_button" action nocturne_mr.Previous()
                        textbutton _("停止") style "hud_pill_button" action nocturne_mr.Stop()
                        textbutton _("下一首") style "hud_pill_button" action nocturne_mr.Next()

            for _tf, _tt, _tm, _td in NOCTURNE_TRACKS:
                $ _is_playing = (_now_playing == _tf)
                button:
                    xfill True
                    padding (24, 16)
                    background Frame(
                        "images/ui/choice_hover.png" if _is_playing else "images/ui/choice_idle.png",
                        Borders(64, 12, 64, 12),
                    )
                    hover_background Frame("images/ui/choice_hover.png", Borders(64, 12, 64, 12))
                    hover_sound audio.sfx_ui_hover
                    activate_sound audio.sfx_ui_music_play
                    action nocturne_mr.Play(_tf)

                    hbox:
                        xfill True
                        yalign 0.5
                        vbox:
                            spacing 4
                            text _tt:
                                font gui.serif_bold_font
                                size 25
                                color (gui.ice_cyan_color if _is_playing else gui.gold_bright_color)
                            text _td:
                                size 20
                                color "#B8C0CE"
                        text (_("♪ 正在共振") if _is_playing else _tm):
                            xalign 1.0
                            yalign 0.5
                            font gui.latin_serif_italic_font
                            size 20
                            color (gui.ice_cyan_color if _is_playing else gui.gold_color)

    on "replace" action nocturne_mr.Play()
    on "replaced" action If(main_menu, Play("music", config.main_menu_music, if_changed=True), NullAction())


################################################################################
## 关于画面 About Screen
################################################################################

screen about():

    tag menu

    use game_menu(_("关于本作"), scroll="viewport"):

        style_prefix "about"

        vbox:
            spacing 16

            label "[config.name!t]"
            text _("版本：[config.version!t]  ·  Nocturne of Glass Bells"):
                font gui.latin_serif_font
                color gui.ice_cyan_color

            if gui.about:
                text "[gui.about!t]":
                    line_spacing 10

            null height 12

            text _("由 {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only] 引擎强力驱动。"):
                size 22
                color gui.idle_small_color


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    font gui.serif_bold_font
    size 36
    color gui.gold_bright_color


################################################################################
## 存读档画面 Save & Load Screens（古谱封缄饰带 + 相框角花丝带书签）
################################################################################

screen save():
    tag menu
    use file_slots(_("保存档案"))

screen load():
    tag menu
    use file_slots(_("读取档案"))

screen file_slots(title):

    default page_name_value = FilePageNameInputValue(
        pattern=_("第 {} 页"),
        auto=_("自动存档"),
        quick=_("快速存档"),
    )

    use game_menu(title):

        fixed:
            order_reverse True

            ## 顶部页码名称
            button:
                style "page_label"
                key_events True
                xalign 0.5
                ypos -6
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## 3x2 声骸乐谱归档槽位网格
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"
                xalign 0.5
                yalign 0.48
                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):
                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        vbox:
                            spacing 6
                            xalign 0.5

                            fixed:
                                xsize config.thumbnail_width
                                ysize config.thumbnail_height
                                xalign 0.5
                                add FileScreenshot(slot):
                                    align (0.5, 0.5)
                                add Transform("images/ui/ornaments/save_slot_ornament.png", xsize=config.thumbnail_width, ysize=config.thumbnail_height):
                                    align (0.5, 0.5)
                                if FileLoadable(slot):
                                    add "images/ui/witch/mini_wax_seal.png":
                                        xpos (config.thumbnail_width - 36)
                                        ypos (config.thumbnail_height - 36)
                                        zoom 0.62

                            text FileTime(slot, format=_("{#file_time}%Y/%m/%d %H:%M"), empty=_("— 空置记忆槽 —")):
                                style "slot_time_text"

                            text FileSaveName(slot):
                                style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## 底部翻页栏
            hbox:
                style_prefix "page"
                xalign 0.5
                yalign 1.0
                spacing gui.page_spacing

                textbutton _("<") action FilePagePrevious()
                key "save_page_prev" action FilePagePrevious()

                if config.has_autosave:
                    textbutton _("{#auto_page}A") action FilePage("auto")

                if config.has_quicksave:
                    textbutton _("{#quick_page}Q") action FilePage("quick")

                for page in range(1, 10):
                    textbutton "[page]" action FilePage(page)

                textbutton _(">") action FilePageNext()
                key "save_page_next" action FilePageNext()


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 40
    ypadding 4
    xalign 0.5

style page_label_text:
    font gui.serif_bold_font
    size 28
    color gui.gold_bright_color
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    padding gui.page_button_borders.padding
    ysize 44
    min_width 48

style page_button_text:
    properties gui.text_properties("page_button")
    xalign 0.5
    yalign 0.5

style slot_button:
    xsize gui.slot_button_width
    ysize gui.slot_button_height
    padding gui.slot_button_borders.padding
    background Frame("gui/button/slot_idle_background.png", gui.slot_button_borders)
    hover_background Frame("gui/button/slot_hover_background.png", gui.slot_button_borders)
    selected_idle_background Frame("gui/button/slot_hover_background.png", gui.slot_button_borders)

style slot_button_text:
    properties gui.text_properties("slot_button")
    xalign 0.5
    text_align 0.5


################################################################################
## 【系统设置 · 调律控制台 Tuning Console】
################################################################################

screen preferences():

    tag menu

    $ _sm = renpy.variant("small")
    $ _lt_roman, _lt_title, _lt_col, _lt_desc = _get_loop_tier_info()
    $ _cps_label = ("瞬间显现" if preferences.text_cps == 0 else "{} 字/秒".format(int(preferences.text_cps)))
    $ _end_cnt = len(getattr(persistent, "unlocked_endings", None) or [])
    $ _end_total = len(getattr(store, "ENDINGS_ORDER", [])) or 5

    ## 1. 深邃靛紫 #0C0918 丝绒底遮罩 + 多层粒子 + 微隐旋转炼金魔阵 + 右上角斜切星轨与铃铛挂坠
    add Solid("#0C0918")
    if renpy.loadable("images/cg/cg_title_main.png"):
        add "images/cg/cg_title_main.png" alpha 0.22
    add Solid("#0C0918D6")
    add _witch_ambient_menu_fx
    add "images/ui/vignette_dark.png"

    add "images/ui/witch/witch_crest_halo.png" at witch_halo_rotate_slow:
        xpos 195
        ypos 905
        zoom 0.90
        alpha 0.34

    add "images/ui/ornaments/settings_header.png":
        xpos 380
        ypos 18
        xsize 810
        ysize 74

    add "images/ui/witch/title_slash_ornament.png":
        xpos 1216
        ypos 24
        xsize 580
        ysize 64
        alpha 0.88

    add "images/ui/witch/mini_bell_pendant.png" at witch_bell_sway:
        xpos 1864
        ypos -6
        alpha 0.94

    ## 左侧导航栏与页面主标题
    use navigation

    text _("调律祭坛"):
        xpos gui.navigation_xpos
        ypos 52
        font gui.witch_xinwei_font
        size (46 if _sm else 44)
        color gui.gold_bright_color
        outlines [(3, "#05040B", 0, 2)]

    textbutton _("返回"):
        style "return_button"
        action Return()

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")

    ## =========================================================================
    ## 非对称双翼 · 调律祭坛主舞台（左翼 810px + 右翼 656px 零超框宽敞布局）
    ## =========================================================================

    ## -------------------------------------------------------------------------
    ## 左翼主控区 (xpos 380, xsize 810, ysize 924 -> 内宽 730px, 内高 874px)
    ## -------------------------------------------------------------------------
    frame at ui_panel_appear:
        xpos 380
        ypos 104
        xsize 810
        ysize 924
        padding (40, 26, 40, 24)
        background Frame("images/ui/ornaments/settings_card.png", Borders(40, 56, 40, 56))

        vbox:
            xfill True
            yfill True
            spacing 12

            ## 标题饰带（去除第三段右侧挤占文本，杜绝碰撞）
            hbox:
                xfill True
                spacing 14
                yalign 0.5
                add "images/ui/witch/mini_rose_bud.png":
                    zoom 0.64
                    yalign 0.5
                vbox:
                    spacing 2
                    text "ACOUSTIC MIXER & TEXT RHYTHM":
                        font gui.witch_castellar_font
                        size (17 if _sm else 16)
                        color gui.ice_cyan_color
                    text "声学混音调音台 · 文本节奏校准":
                        font gui.witch_xinwei_font
                        size (34 if _sm else 30)
                        color gui.gold_bright_color

            frame:
                xfill True
                ysize 1
                padding (0, 0)
                background Solid("#D4AF6A44")

            ## 四通道双色发光细滑轨混音台（2x2 均衡排布，xfill True 绝不超宽）
            grid 2 2:
                xfill True
                spacing 24

                ## 1. Master
                vbox:
                    xfill True
                    spacing 6
                    hbox:
                        xfill True
                        text "主音量 (Master)":
                            font gui.interface_bold_font
                            size (25 if _sm else 22)
                            color gui.gold_color
                        text ("{}%".format(_mixer_pct("main"))):
                            xalign 1.0
                            font gui.latin_serif_bold_font
                            size (24 if _sm else 21)
                            color gui.ice_cyan_color
                    bar value Preference("main volume") style "witch_tuning_slider" xfill True

                ## 2. BGM
                vbox:
                    xfill True
                    spacing 6
                    hbox:
                        xfill True
                        text "背景乐章 (BGM)":
                            font gui.interface_bold_font
                            size (25 if _sm else 22)
                            color gui.gold_color
                        text ("{}%".format(_mixer_pct("music"))):
                            xalign 1.0
                            font gui.latin_serif_bold_font
                            size (24 if _sm else 21)
                            color gui.ice_cyan_color
                    bar value Preference("music volume") style "witch_tuning_slider" xfill True

                ## 3. SFX
                vbox:
                    xfill True
                    spacing 6
                    hbox:
                        xfill True
                        text "交互音效 (SFX)":
                            font gui.interface_bold_font
                            size (25 if _sm else 22)
                            color gui.gold_color
                        text ("{}%".format(_mixer_pct("sfx"))):
                            xalign 1.0
                            font gui.latin_serif_bold_font
                            size (24 if _sm else 21)
                            color gui.ice_cyan_color
                    bar value Preference("sound volume") style "witch_tuning_slider" xfill True

                ## 4. Voice
                vbox:
                    xfill True
                    spacing 6
                    hbox:
                        xfill True
                        text "角色配音 (Voice)":
                            font gui.interface_bold_font
                            size (25 if _sm else 22)
                            color gui.gold_color
                        text ("{}%".format(_mixer_pct("voice"))):
                            xalign 1.0
                            font gui.latin_serif_bold_font
                            size (24 if _sm else 21)
                            color gui.ice_cyan_color
                    bar value Preference("voice volume") style "witch_tuning_slider" xfill True

            ## 5 枚五色宝石琉璃撞色迷你试音键 C5/D5/E5/G5/A5（独立居中横排，宽敞无挤压）
            hbox:
                xalign 0.5
                spacing 14
                yalign 0.5

                $ _bell_keys = [
                    ("C5", audio.sfx_bell_1, "images/ui/witch/bell_key_0.png", "images/ui/witch/bell_key_0_hover.png", "#5CEBFF"),
                    ("D5", audio.sfx_bell_2, "images/ui/witch/bell_key_1.png", "images/ui/witch/bell_key_1_hover.png", "#FF8CA8"),
                    ("E5", audio.sfx_bell_3, "images/ui/witch/bell_key_2.png", "images/ui/witch/bell_key_2_hover.png", "#FFE18E"),
                    ("G5", audio.sfx_bell_4, "images/ui/witch/bell_key_3.png", "images/ui/witch/bell_key_3_hover.png", "#D4ACFF"),
                    ("A5", audio.sfx_bell_5, "images/ui/witch/bell_key_4.png", "images/ui/witch/bell_key_4_hover.png", "#FF86BC"),
                ]
                for _bk_lbl, _bk_sfx, _bk_bg, _bk_hbg, _bk_col in _bell_keys:
                    textbutton ("♪ " + _bk_lbl):
                        xsize 120
                        ysize (50 if _sm else 46)
                        background Transform(_bk_bg, xsize=120, ysize=(50 if _sm else 46))
                        hover_background Transform(_bk_hbg, xsize=120, ysize=(50 if _sm else 46))
                        hover_sound audio.sfx_ui_hover
                        text_font gui.witch_castellar_font
                        text_size (21 if _sm else 18)
                        text_idle_color _bk_col
                        text_hover_color "#FFFFFF"
                        text_xalign 0.56
                        text_yalign 0.5
                        text_outlines [(1, "#060812E0", 0, 1)]
                        action Play("sound", _bk_sfx)

            frame:
                xfill True
                ysize 1
                padding (0, 0)
                background Solid("#D4AF6A44")

            ## 文本显示与窗口模式控制
            if renpy.variant("pc") or renpy.variant("web"):
                hbox:
                    xfill True
                    spacing 16
                    yalign 0.5
                    text "显示模式":
                        font gui.interface_bold_font
                        size (24 if _sm else 22)
                        color gui.gold_color
                        yalign 0.5
                    textbutton _("窗口 16:9"):
                        style "tuning_seg_button"
                        xsize 178
                        ysize 44
                        text_size (22 if _sm else 20)
                        action Preference("display", "window")
                    textbutton _("全屏沉浸"):
                        style "tuning_seg_button"
                        xsize 178
                        ysize 44
                        text_size (22 if _sm else 20)
                        action Preference("display", "fullscreen")

            grid 2 1:
                xfill True
                spacing 24

                vbox:
                    xfill True
                    spacing 6
                    hbox:
                        xfill True
                        text "文字显示速度":
                            font gui.interface_bold_font
                            size (25 if _sm else 22)
                            color gui.gold_color
                        text _cps_label:
                            xalign 1.0
                            size (22 if _sm else 19)
                            color gui.ice_cyan_color
                    bar value Preference("text speed") style "witch_tuning_slider" xfill True

                vbox:
                    xfill True
                    spacing 6
                    hbox:
                        xfill True
                        text "自动前进间隔":
                            font gui.interface_bold_font
                            size (25 if _sm else 22)
                            color gui.gold_color
                        text ("{:.1f} 秒".format(preferences.afm_time)):
                            xalign 1.0
                            size (22 if _sm else 19)
                            color gui.ice_cyan_color
                    bar value Preference("auto-forward time") style "witch_tuning_slider" xfill True

            ## 实时透明琉璃对白视效预览框（充足高度 ysize 192 与左右内边距，字不碰框）
            frame:
                xfill True
                ysize (198 if _sm else 186)
                padding (46, 24, 46, 20)
                background Transform("images/ui/textbox_bg.png", xsize=730, ysize=(198 if _sm else 186))
                fixed:
                    xfill True
                    yfill True
                    if persistent.high_contrast_text:
                        add Solid("#060812D8", xsize=638, ysize=(152 if _sm else 142))
                    vbox:
                        spacing 8
                        hbox:
                            spacing 10
                            add "images/ui/witch/mini_crescent_star.png":
                                zoom 0.48
                                yalign 0.5
                            text "白鹭 栞":
                                font gui.witch_xinwei_font
                                size (28 if _sm else 25)
                                color "#F6DA92"
                                yalign 0.5
                                outlines [(2, "#060812E0", 0, 1)]
                            text "Shiori":
                                font gui.witch_blackletter_font
                                size (22 if _sm else 19)
                                color "#7FE8FF"
                                yalign 0.60
                            text "· 透明彩窗对白预览":
                                font gui.interface_text_font
                                size (19 if _sm else 17)
                                color "#9AA2BE"
                                yalign 0.55
                        text "「当第十三声主钟落下，雪雾之中唯有银音叉仍记得谎言的频率。」":
                            font gui.text_font
                            size (26 if _sm else 24)
                            line_spacing 7
                            color ("#FFFFFF" if persistent.high_contrast_text else gui.text_color)
                            outlines ([(2, "#000000FF", 0, 1)] if persistent.high_contrast_text else [(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)])

            text "提示：轻触上方 C5–A5 五枚琉璃音阶琴键，可按当前音量即时试听五钟共鸣。":
                size (19 if _sm else 17)
                color "#9AA2BA"

    ## -------------------------------------------------------------------------
    ## 右翼双子侧卡（xpos 1216, xsize 656 -> 净内宽 576px，彻底告别文字超框！）
    ## -------------------------------------------------------------------------
    ## 右上卡：「魔女演出律令」
    frame at ui_panel_appear:
        xpos 1216
        ypos 104
        xsize 656
        ysize 596
        padding (40, 26, 40, 24)
        background Frame("images/ui/ornaments/settings_card.png", Borders(40, 56, 40, 56))

        vbox:
            xfill True
            yfill True
            spacing 5

            hbox:
                xfill True
                spacing 12
                yalign 0.5
                add "images/ui/witch/mini_wax_seal.png":
                    zoom 0.66
                    yalign 0.5
                vbox:
                    spacing 1
                    text "WITCH DECREES":
                        font gui.witch_castellar_font
                        size (16 if _sm else 15)
                        color gui.ice_cyan_color
                    text "魔女演出律令 · 声画与触屏开关":
                        font gui.witch_xinwei_font
                        size (28 if _sm else 25)
                        color gui.gold_bright_color

            frame:
                xfill True
                ysize 1
                padding (0, 0)
                background Solid("#D4AF6A44")

            textbutton _("全部静音总控"):
                style "tuning_check_button"
                ysize 44
                xfill True
                text_size (24 if _sm else 21)
                action Preference("all mute", "toggle")

            textbutton _("快进未读文本"):
                style "tuning_check_button"
                ysize 44
                xfill True
                text_size (24 if _sm else 21)
                action Preference("skip", "toggle")

            textbutton _("选项后继续快进"):
                style "tuning_check_button"
                ysize 44
                xfill True
                text_size (24 if _sm else 21)
                action Preference("after choices", "toggle")

            textbutton _("启用剧场转场演出"):
                style "tuning_check_button"
                ysize 44
                xfill True
                text_size (24 if _sm else 21)
                action InvertSelected(Preference("transitions", "toggle"))

            textbutton _("全局点击星芒特效"):
                style "tuning_check_button"
                ysize 44
                xfill True
                text_size (24 if _sm else 21)
                action ToggleField(persistent, "click_fx")

            textbutton _("对话框齿轮与边框粒子点缀"):
                style "tuning_check_button"
                ysize 44
                xfill True
                text_size (24 if _sm else 21)
                action ToggleField(persistent, "textbox_ornaments")

            textbutton _("高对比度文字增强"):
                style "tuning_check_button"
                ysize 44
                xfill True
                text_size (24 if _sm else 21)
                action ToggleField(persistent, "high_contrast_text")

            textbutton _("触屏常驻热区标签"):
                style "tuning_check_button"
                ysize 44
                xfill True
                text_size (24 if _sm else 21)
                action ToggleField(persistent, "touch_labels")

            null height 2

            hbox:
                xfill True
                spacing 10
                yalign 0.5
                text "飘雪浓度":
                    font gui.interface_bold_font
                    size (23 if _sm else 21)
                    color gui.gold_color
                    yalign 0.5
                for _sd_val, _sd_txt in [("light", "轻雪"), ("heavy", "暴雪"), ("off", "关闭")]:
                    textbutton _sd_txt:
                        style "tuning_seg_button"
                        xsize 128
                        ysize 42
                        text_size (22 if _sm else 19)
                        action SetField(persistent, "snow_density", _sd_val)

    ## 右下错位卡：「轮回星象印记」（净内宽 564px，充足边距绝不碰边框）
    frame at ui_panel_appear:
        xpos 1228
        ypos 714
        xsize 644
        ysize 318
        padding (40, 26, 40, 24)
        background Frame("images/ui/ornaments/settings_card.png", Borders(40, 56, 40, 56))

        fixed:
            xfill True
            yfill True

            add "images/ui/witch/witch_crest_halo.png" at witch_halo_rotate_slow:
                xpos 470
                ypos 138
                zoom 0.42
                alpha 0.22

            vbox:
                xfill True
                yfill True
                spacing 10

                hbox:
                    xfill True
                    spacing 10
                    yalign 0.5
                    add "images/ui/witch/mini_hourglass.png":
                        zoom 0.64
                        yalign 0.5
                    vbox:
                        spacing 1
                        text "LOOP ASTROLABE":
                            font gui.witch_castellar_font
                            size (15 if _sm else 14)
                            color gui.ice_cyan_color
                        text "轮回星象印记 · 仪式回放":
                            font gui.witch_xinwei_font
                            size (27 if _sm else 24)
                            color gui.gold_bright_color

                    frame:
                        xalign 1.0
                        padding (14, 5)
                        background Solid("#140D2AE0")
                        text ("结局 {}/{}".format(_end_cnt, _end_total)):
                            font gui.interface_bold_font
                            size (19 if _sm else 17)
                            color gui.gold_bright_color

                text ("当前位阶：{} · {}".format(_lt_roman, _lt_title)):
                    font gui.interface_bold_font
                    size (23 if _sm else 20)
                    color _lt_col

                text _lt_desc:
                    size (21 if _sm else 18)
                    color "#CBD1E4"
                    line_spacing 5

                hbox:
                    xfill True
                    yalign 1.0
                    spacing 16
                    textbutton _("✦ 重温开幕序诗"):
                        xsize 268
                        ysize 50
                        background Frame("images/ui/btn_idle.png", Borders(18, 6, 18, 6))
                        hover_background Frame("images/ui/btn_hover.png", Borders(18, 6, 18, 6))
                        hover_sound audio.sfx_ui_hover
                        text_font gui.interface_bold_font
                        text_size (23 if _sm else 20)
                        text_idle_color gui.ice_cyan_color
                        text_hover_color "#FFFFFF"
                        text_xalign 0.5
                        text_yalign 0.5
                        action Show("splash_cinematic_screen", is_preview=True)

                    textbutton _("↺ 恢复默认调律"):
                        xsize 268
                        ysize 50
                        background Frame("images/ui/btn_idle.png", Borders(18, 6, 18, 6))
                        hover_background Frame("images/ui/btn_hover.png", Borders(18, 6, 18, 6))
                        hover_sound audio.sfx_ui_hover
                        text_font gui.interface_bold_font
                        text_size (23 if _sm else 20)
                        text_idle_color gui.gold_color
                        text_hover_color "#FFFFFF"
                        text_xalign 0.5
                        text_yalign 0.5
                        action [Preference("reset"), Function(_reset_tuning_console)]


style tuning_seg_button is gui_button:
    ysize 40
    padding (8, 4, 8, 4)
    background Frame("images/ui/btn_idle.png", Borders(14, 6, 14, 6))
    hover_background Frame("images/ui/btn_hover.png", Borders(14, 6, 14, 6))
    selected_idle_background Frame("images/ui/btn_selected.png", Borders(14, 6, 14, 6))
    selected_hover_background Frame("images/ui/btn_selected.png", Borders(14, 6, 14, 6))

style tuning_seg_button_text is gui_text:
    font gui.interface_text_font
    size 18
    xalign 0.5
    yalign 0.5
    idle_color "#C0BAC0"
    hover_color "#C2F3FC"
    selected_color "#FFF5D6"

style tuning_check_button is gui_button:
    padding (48, 4, 10, 4)
    ysize 48
    background Frame("images/ui/btn_idle.png", Borders(16, 6, 16, 6))
    hover_background Frame("images/ui/btn_hover.png", Borders(16, 6, 16, 6))
    selected_idle_background Frame("images/ui/btn_idle.png", Borders(16, 6, 16, 6))
    selected_hover_background Frame("images/ui/btn_hover.png", Borders(16, 6, 16, 6))
    foreground "gui/button/check_[prefix_]foreground.png"

style tuning_check_button_text is gui_text:
    font gui.interface_text_font
    size 19
    xalign 0.0
    yalign 0.5
    idle_color "#D4CEC2"
    hover_color "#C2F3FC"
    selected_color "#F2D48E"

style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin 8
    bottom_margin 4

style pref_label_text:
    font gui.interface_bold_font
    size 26
    color gui.gold_bright_color
    yalign 1.0

style pref_vbox:
    xsize 340
    spacing 10

style radio_vbox:
    spacing 10

style radio_button:
    padding gui.radio_button_borders.padding
    ysize 48
    xsize 300
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")
    xalign 0.0

style check_vbox:
    spacing 10

style check_button:
    padding gui.check_button_borders.padding
    ysize 48
    xsize 300
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")
    xalign 0.0

style slider_slider:
    xsize 460
    yalign 0.5

style slider_vbox:
    xsize 560


################################################################################
## 历史记录画面 History Screen（共鸣手札时间轴 + 琉璃菱形节点）
################################################################################

screen history():

    tag menu
    predict False

    use game_menu(_("历史对话记录"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:
            window:
                has fixed:
                    yfit True

                ## 左侧琉璃菱形时间轴节点与连线
                add Solid("#D4AF6A44", xsize=2, ysize=46, xpos=17, ypos=32)
                add "images/ui/ornaments/history_timeline_node.png":
                    xpos 2
                    ypos 4

                if h.who:
                    label h.who:
                        style "history_name"
                        substitute False
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("尚无对话回溯记录。")


define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }

style history_window is empty
style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text
style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    font gui.serif_bold_font
    size (32 if renpy.variant("small") else 26)
    color gui.gold_bright_color
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    font gui.text_font
    size (32 if renpy.variant("small") else 26)
    line_spacing 10
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


################################################################################
## 操作指南 Help Screen
################################################################################

screen help():

    tag menu
    default device = "keyboard"

    use game_menu(_("操作指南"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 18

            hbox:
                spacing 14
                textbutton _("键盘快捷键") action SetScreenVariable("device", "keyboard")
                textbutton _("鼠标操作") action SetScreenVariable("device", "mouse")
                if GamepadExists():
                    textbutton _("手柄操作") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():
    hbox:
        label "Enter / Space"
        text _("推进剧情与确认选项。")
    hbox:
        label "Esc"
        text _("打开系统菜单 / 返回。")
    hbox:
        label "Ctrl"
        text _("按住快进已读或已设定的文本。")
    hbox:
        label "Tab"
        text _("切换持续快进模式。")
    hbox:
        label "PageUp / PageDown"
        text _("回退或前进查看之前的对话。")
    hbox:
        label "H"
        text _("隐藏 / 恢复界面，纯净欣赏立绘与 CG。")
    hbox:
        label "S"
        text _("保存当前游戏画面截图。")


screen mouse_help():
    hbox:
        label _("左键单击")
        text _("推进对话、点击搜证热区与选择选项。")
    hbox:
        label _("右键单击")
        text _("打开系统菜单或取消当前选择。")
    hbox:
        label _("滚轮向上 / 向下")
        text _("回退或恢复历史对话。")
    hbox:
        label _("中键单击")
        text _("隐藏 / 显示游戏界面。")


screen gamepad_help():
    hbox:
        label _("A / 确认键")
        text _("推进对话与激活界面按钮。")
    hbox:
        label _("B / 菜单键")
        text _("打开系统菜单或返回。")


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    padding (24, 8, 24, 8)
    ysize 48

style help_button_text:
    xalign 0.5
    yalign 0.5

style help_label:
    xsize 280
    right_padding 24

style help_label_text:
    font gui.latin_serif_bold_font
    size 24
    color gui.ice_cyan_color
    xalign 1.0
    textalign 1.0

style help_text:
    size 24
    yalign 0.5


################################################################################
## 确认弹窗 / 快进指示 / 通知 / NVL / Bubble
################################################################################

screen confirm(message, yes_action, no_action):

    modal True
    zorder 200
    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame at ui_panel_appear:

        vbox:
            xalign 0.5
            yalign 0.5
            spacing 36

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 64

                textbutton _("确认") action yes_action
                textbutton _("取消") action no_action

    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_button
style confirm_button_text is gui_button_text

style confirm_frame:
    background Frame("gui/confirm_frame.png", gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign 0.5
    yalign 0.5
    min_width 660

style confirm_prompt_text:
    font gui.text_font
    size (36 if renpy.variant("small") else 30)
    color gui.gold_bright_color
    textalign 0.5
    layout "subtitle"

style confirm_button:
    xsize (260 if renpy.variant("small") else 220)
    ysize (68 if renpy.variant("small") else 58)

style confirm_button_text:
    xalign 0.5
    yalign 0.5


screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:
        hbox:
            spacing 8
            text _("正在快进")
            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


transform delayed_blink(delay, cycle):
    alpha 0.5
    pause delay
    block:
        linear 0.2 alpha 1.0
        pause 0.2
        linear 0.2 alpha 0.5
        pause (cycle - 0.4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    xpos 36
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size 22
    color gui.ice_cyan_color

style skip_triangle:
    font "DejaVuSans.ttf"


screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0.0
        xoffset -24
        parallel:
            easeout_cubic 0.25 xoffset 0
        parallel:
            linear 0.25 alpha 1.0
    on hide:
        linear 0.40 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    xpos 36
    ypos gui.notify_ypos
    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")
    color gui.gold_bright_color


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        if gui.nvl_height:
            vpgrid:
                cols 1
                yinitial 1.0
                use nvl_dialogue(dialogue)
        else:
            use nvl_dialogue(dialogue)

        for i in items:
            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.03 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:
        window:
            id d.window_id
            fixed:
                yfit gui.nvl_height is None
                if d.who is not None:
                    text d.who id d.who_id
                text d.what id d.what_id


define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default
style nvl_label is say_label
style nvl_dialogue is say_dialogue
style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True
    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    line_spacing 12
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    line_spacing 12
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


screen bubble(who, what):
    style_prefix "bubble"
    window:
        id "window"
        if who is not None:
            window:
                id "namebox"
                style "bubble_namebox"
                text who id "who"
        text what id "what"
        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)


################################################################################
## 乐章回溯安全跳板（预装前置证物防卡关）
################################################################################

label _chapter_jump_act1:
    python:
        harmony = 100
        res_saya = 0
        res_rin = 0
        res_rion = 0
        res_kanade = 0
        evidence_list = []
        collected_evidence = []
        investigated_hotspots = {}
    jump act1_start

label _chapter_jump_act2:
    python:
        harmony = 95
        res_saya = 2
        res_rin = 2
        res_rion = 1
        res_kanade = 1
        evidence_list = []
        collected_evidence = []
        investigated_hotspots = {}
        for _eid in ("ev_broken_fork", "ev_gold_review", "ev_wax_score", "ev_corridor_glass", "ev_burned_roster"):
            add_evidence(_eid, silent=True)
    jump act2_start

label _chapter_jump_bonds:
    python:
        harmony = 90
        res_saya = 3
        res_rin = 3
        res_rion = 3
        res_kanade = 3
        evidence_list = []
        collected_evidence = []
        for _eid in (
            "ev_broken_fork", "ev_gold_review", "ev_wax_score", "ev_corridor_glass", "ev_burned_roster",
            "ev_brass_pin", "ev_charred_chronicle", "ev_hizakura_letter", "ev_cello_string",
            "ev_zero_manuscript", "ev_copper_cylinder",
        ):
            add_evidence(_eid, silent=True)
        bell_puzzle_solved = True
    jump act2_bonds_hub

label _chapter_jump_act3:
    python:
        harmony = 92
        res_saya = 4
        res_rin = 4
        res_rion = 4
        res_kanade = 4
        evidence_list = []
        collected_evidence = []
        for _eid in EVIDENCE_ORDER:
            add_evidence(_eid, silent=True)
        bell_puzzle_solved = True
    jump act3_start


################################################################################
## 移动端变体
################################################################################

screen quick_menu():
    variant "touch"
    zorder 100
    if quick_menu and not main_menu:
        frame:
            xalign 0.5
            yalign 1.0
            yoffset -8
            xpadding 96
            ypadding 4
            background Frame("images/ui/witch/quick_bar_ribbon.png", Borders(140, 8, 140, 8))

            hbox:
                spacing 10
                yalign 0.5

                text "✦":
                    size 20
                    color "#7FD8E8B8"
                    yalign 0.5

                $ _touch_qm = [
                    (_("回退"), Rollback()),
                    (_("历史"), ShowMenu("history")),
                    (_("快进"), Skip()),
                    (_("自动"), Preference("auto-forward", "toggle")),
                    (_("存档"), ShowMenu("save")),
                    (_("设置"), ShowMenu("preferences")),
                ]
                for _qi, (_qm_lbl, _qm_act) in enumerate(_touch_qm):
                    if _qi > 0:
                        text "·":
                            size 22
                            color "#D4AF6A78"
                            yalign 0.5
                    textbutton _qm_lbl:
                        ysize 48
                        xpadding 20
                        ypadding 4
                        background None
                        hover_background Frame("images/ui/witch/quick_item_glow.png", Borders(18, 6, 18, 6))
                        selected_background Frame("images/ui/witch/quick_item_glow.png", Borders(18, 6, 18, 6))
                        text_font gui.witch_xinwei_font
                        text_size 30
                        text_idle_color "#F0E9DA"
                        text_hover_color "#8CF0FF"
                        text_selected_color "#F6DA92"
                        text_insensitive_color "#68708688"
                        text_outlines [(2, "#05070FF0", 0, 1)]
                        text_xalign 0.5
                        text_yalign 0.5
                        action _qm_act

                text "✦":
                    size 20
                    color "#E04068B8"
                    yalign 0.5
