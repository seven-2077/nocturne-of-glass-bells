## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 1920x1080 暗夜哥特琉璃美学 GUI 配置

init offset = -2

init python:
    gui.init(1920, 1080)

    ## 静态字重映射：确保 {b} / {i} 自动调用真实静态字重文件而非 FreeType 伪粗体
    config.font_replacement_map["fonts/NotoSerifSC-Regular.ttf", True, False] = ("fonts/NotoSerifSC-Bold.ttf", False, False)
    config.font_replacement_map["fonts/NotoSansSC-Regular.ttf", True, False] = ("fonts/NotoSansSC-Bold.ttf", False, False)
    config.font_replacement_map["fonts/georgia.ttf", True, False] = ("fonts/georgiab.ttf", False, False)
    config.font_replacement_map["fonts/georgia.ttf", False, True] = ("fonts/georgiai.ttf", False, False)

define config.check_conflicting_properties = True


## 暗夜哥特琉璃色板 ############################################################

define gui.obsidian_color = "#0B0E17"
define gui.gold_color = "#D4AF6A"
define gui.gold_bright_color = "#F2D48E"
define gui.crimson_color = "#A82840"
define gui.ice_cyan_color = "#7FD8E8"
define gui.cyan_bright_color = "#C2F3FC"

define gui.accent_color = "#7FD8E8"
define gui.idle_color = "#B8B2A4"
define gui.idle_small_color = "#9CA4B4"
define gui.hover_color = "#7FD8E8"
define gui.selected_color = "#F2D48E"
define gui.insensitive_color = "#5A607080"

define gui.muted_color = "#1B3347"
define gui.hover_muted_color = "#28506B"

define gui.text_color = "#F0ECE2"
define gui.interface_text_color = "#E8E3D8"


## 字体体系（实例化静态思源宋/黑 + Georgia 拉丁衬线 + DejaVu 符号兜底） #########

init python:
    ## 对话与 UI 字体组：先将箭头/几何三角/星芒/勾选符号映射至 DejaVuSans，其余全部字符默认走静态思源字重
    gui.serif_text_group = (
        FontGroup()
        .add("DejaVuSans.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans.ttf", 0x2600, 0x27BF)
        .add("fonts/NotoSerifSC-Regular.ttf", None, None)
    )
    gui.serif_bold_group = (
        FontGroup()
        .add("DejaVuSans-Bold.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans-Bold.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans-Bold.ttf", 0x2600, 0x27BF)
        .add("fonts/NotoSerifSC-Bold.ttf", None, None)
    )
    gui.sans_ui_group = (
        FontGroup()
        .add("DejaVuSans.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans.ttf", 0x2600, 0x27BF)
        .add("fonts/NotoSansSC-Regular.ttf", None, None)
    )
    gui.sans_bold_group = (
        FontGroup()
        .add("DejaVuSans-Bold.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans-Bold.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans-Bold.ttf", 0x2600, 0x27BF)
        .add("fonts/NotoSansSC-Bold.ttf", None, None)
    )

    ## 拉丁衬线混排组：拉丁字符与常规标点走 Georgia，符号走 DejaVuSans，中文/罗马数字自动回退静态思源宋体
    gui.latin_serif_group = (
        FontGroup()
        .add("fonts/georgia.ttf", 0x0000, 0x024F)
        .add("fonts/georgia.ttf", 0x2000, 0x206F)
        .add("DejaVuSans.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans.ttf", 0x2600, 0x27BF)
        .add("fonts/NotoSerifSC-Regular.ttf", None, None)
    )
    gui.latin_serif_bold_group = (
        FontGroup()
        .add("fonts/georgiab.ttf", 0x0000, 0x024F)
        .add("fonts/georgiab.ttf", 0x2000, 0x206F)
        .add("DejaVuSans-Bold.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans-Bold.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans-Bold.ttf", 0x2600, 0x27BF)
        .add("fonts/NotoSerifSC-Bold.ttf", None, None)
    )
    gui.latin_serif_italic_group = (
        FontGroup()
        .add("fonts/georgiai.ttf", 0x0000, 0x024F)
        .add("fonts/georgiai.ttf", 0x2000, 0x206F)
        .add("DejaVuSans.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans.ttf", 0x2600, 0x27BF)
        .add("fonts/NotoSerifSC-Regular.ttf", None, None)
    )

define gui.text_font = gui.serif_text_group
define gui.interface_text_font = gui.sans_ui_group
define gui.interface_bold_font = gui.sans_bold_group
define gui.serif_bold_font = gui.serif_bold_group
define gui.latin_serif_font = gui.latin_serif_group
define gui.latin_serif_bold_font = gui.latin_serif_bold_group
define gui.latin_serif_italic_font = gui.latin_serif_italic_group

## 哥特魔女艺术字体包（黑体咒铭 / 维瓦尔第花体 / 雕花罗马 / 华文新魏 / 华文行楷，含全量防缺字回退）
init python:
    gui.witch_blackletter_group = (
        FontGroup()
        .add("DejaVuSans.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans.ttf", 0x2600, 0x27BF)
        .add("fonts/OLDENGL.TTF", 0x0020, 0x007E)
        .add("fonts/OLDENGL.TTF", 0x00B7, 0x00B7)
        .add("fonts/OLDENGL.TTF", 0x2013, 0x2026)
        .add("fonts/NotoSerifSC-Regular.ttf", None, None)
    )
    gui.witch_vivaldi_group = (
        FontGroup()
        .add("DejaVuSans.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans.ttf", 0x2600, 0x27BF)
        .add("fonts/georgia.ttf", 0x00B7, 0x00B7)
        .add("fonts/VIVALDII.TTF", 0x0020, 0x007E)
        .add("fonts/VIVALDII.TTF", 0x2013, 0x2026)
        .add("fonts/NotoSerifSC-Regular.ttf", None, None)
    )
    gui.witch_castellar_group = (
        FontGroup()
        .add("DejaVuSans.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans.ttf", 0x2600, 0x27BF)
        .add("fonts/georgia.ttf", 0x00B7, 0x00B7)
        .add("fonts/CASTELAR.TTF", 0x0020, 0x007E)
        .add("fonts/CASTELAR.TTF", 0x2013, 0x2026)
        .add("fonts/NotoSerifSC-Regular.ttf", None, None)
    )
    gui.witch_xinwei_group = (
        FontGroup()
        .add("DejaVuSans.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans.ttf", 0x2600, 0x27BF)
        .add("fonts/georgia.ttf", 0x2013, 0x2013)
        .add("fonts/NotoSerifSC-Regular.ttf", 0x2022, 0x2022)
        .add("fonts/NotoSerifSC-Regular.ttf", 0x30FB, 0x30FB)
        .add("fonts/NotoSerifSC-Regular.ttf", 0x681E, 0x681E)
        .add("fonts/STXINWEI.TTF", 0x0020, 0x007E)
        .add("fonts/STXINWEI.TTF", 0x00B7, 0x00B7)
        .add("fonts/STXINWEI.TTF", 0x2014, 0x2026)
        .add("fonts/STXINWEI.TTF", 0x3000, 0x303F)
        .add("fonts/STXINWEI.TTF", 0x4E00, 0x9FFF)
        .add("fonts/STXINWEI.TTF", 0xFF00, 0xFFEF)
        .add("fonts/NotoSerifSC-Regular.ttf", None, None)
    )
    gui.witch_xingkai_group = (
        FontGroup()
        .add("DejaVuSans.ttf", 0x2190, 0x21FF)
        .add("DejaVuSans.ttf", 0x25B0, 0x25CF)
        .add("DejaVuSans.ttf", 0x2600, 0x27BF)
        .add("fonts/georgia.ttf", 0x2013, 0x2013)
        .add("fonts/NotoSerifSC-Regular.ttf", 0x2022, 0x2022)
        .add("fonts/NotoSerifSC-Regular.ttf", 0x30FB, 0x30FB)
        .add("fonts/NotoSerifSC-Regular.ttf", 0x681E, 0x681E)
        .add("fonts/STXINGKA.TTF", 0x0020, 0x007E)
        .add("fonts/STXINGKA.TTF", 0x00B7, 0x00B7)
        .add("fonts/STXINGKA.TTF", 0x2014, 0x2026)
        .add("fonts/STXINGKA.TTF", 0x3000, 0x303F)
        .add("fonts/STXINGKA.TTF", 0x4E00, 0x9FFF)
        .add("fonts/STXINGKA.TTF", 0xFF00, 0xFFEF)
        .add("fonts/NotoSerifSC-Regular.ttf", None, None)
    )

define gui.witch_blackletter_font = gui.witch_blackletter_group
define gui.witch_vivaldi_font = gui.witch_vivaldi_group
define gui.witch_castellar_font = gui.witch_castellar_group
define gui.witch_xinwei_font = gui.witch_xinwei_group
define gui.witch_xingkai_font = gui.witch_xingkai_group
define gui.name_text_font = gui.witch_xinwei_font

define gui.text_size = 34
define gui.name_text_size = 36
define gui.interface_text_size = 28
define gui.label_text_size = 32
define gui.notify_text_size = 26
define gui.title_text_size = 64


## 主菜单与系统菜单背景 ########################################################

define gui.main_menu_background = "gui/main_menu.png"
define gui.game_menu_background = "gui/game_menu.png"


## 对话框与铭牌布局（适配 1920x290 textbox_bg.png & 420x68 namebox_bg.png） #####

define gui.textbox_height = 296
define gui.textbox_yalign = 1.0

define gui.name_xpos = 148
define gui.name_ypos = -28
define gui.name_xalign = 0.0
define gui.namebox_width = None
define gui.namebox_height = 68
define gui.namebox_borders = Borders(54, 12, 54, 12)
define gui.namebox_tile = False

define gui.dialogue_xpos = 166
define gui.dialogue_ypos = 56
define gui.dialogue_width = 1588
define gui.dialogue_text_xalign = 0.0


## 通用按钮配置 ################################################################

define gui.button_width = None
define gui.button_height = None
define gui.button_borders = Borders(24, 10, 24, 10)
define gui.button_tile = False

define gui.button_text_font = gui.interface_text_font
define gui.button_text_size = 28
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color
define gui.button_text_xalign = 0.0

define gui.radio_button_borders = Borders(48, 6, 16, 6)
define gui.check_button_borders = Borders(48, 6, 16, 6)
define gui.confirm_button_text_xalign = 0.5
define gui.page_button_borders = Borders(18, 8, 18, 8)

define gui.quick_button_borders = Borders(16, 6, 16, 6)
define gui.quick_button_text_size = 24
define gui.quick_button_text_idle_color = "#B2BCD0"
define gui.quick_button_text_hover_color = "#7FD8E8"
define gui.quick_button_text_selected_color = "#F2D48E"

define gui.navigation_button_width = 304


## 选择支按钮（适配 980x78 choice_idle/hover.png） #############################

define gui.choice_button_width = 980
define gui.choice_button_height = 78
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(84, 12, 84, 12)
define gui.choice_button_text_font = gui.witch_xinwei_font
define gui.choice_button_text_size = 28
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_idle_color = "#EFE8D8"
define gui.choice_button_text_hover_color = "#FFFFFF"
define gui.choice_button_text_insensitive_color = "#687080"


## 存读档槽位 ##################################################################

define gui.slot_button_width = 410
define gui.slot_button_height = 285
define gui.slot_button_borders = Borders(18, 16, 18, 14)
define gui.slot_button_text_size = 20
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.idle_small_color
define gui.slot_button_text_hover_color = "#C2F3FC"
define gui.slot_button_text_selected_idle_color = gui.selected_color
define gui.slot_button_text_selected_hover_color = gui.hover_color

define config.thumbnail_width = 368
define config.thumbnail_height = 207
define gui.file_slot_cols = 3
define gui.file_slot_rows = 2


## 间距与坐标定位 ##############################################################

define gui.navigation_xpos = 56
define gui.skip_ypos = 22
define gui.notify_ypos = 78
define gui.choice_spacing = 22
define gui.navigation_spacing = 12
define gui.pref_spacing = 18
define gui.pref_button_spacing = 8
define gui.page_spacing = 8
define gui.slot_spacing = 26
define gui.main_menu_text_xalign = 0.0


## 边框与面板 ##################################################################

define gui.frame_borders = Borders(24, 24, 24, 24)
define gui.confirm_frame_borders = Borders(54, 48, 54, 48)
define gui.skip_frame_borders = Borders(40, 10, 40, 10)
define gui.notify_frame_borders = Borders(44, 12, 32, 12)
define gui.frame_tile = False


## 进度条、滚动条与滑块 ########################################################

define gui.bar_size = 28
define gui.scrollbar_size = 16
define gui.slider_size = 26

define gui.bar_tile = False
define gui.scrollbar_tile = False
define gui.slider_tile = False

define gui.bar_borders = Borders(10, 8, 10, 8)
define gui.scrollbar_borders = Borders(6, 6, 6, 6)
define gui.slider_borders = Borders(8, 6, 8, 6)

define gui.vbar_borders = Borders(8, 10, 8, 10)
define gui.vscrollbar_borders = Borders(6, 6, 6, 6)
define gui.vslider_borders = Borders(6, 8, 6, 8)

define gui.unscrollable = "hide"


## 历史记录 ####################################################################

define gui.history_height = None
define gui.history_spacing = 14
define gui.history_name_xpos = 240
define gui.history_name_ypos = 4
define gui.history_name_width = 220
define gui.history_name_xalign = 1.0

define gui.history_text_xpos = 275
define gui.history_text_ypos = 4
define gui.history_text_width = 960
define gui.history_text_xalign = 0.0


## NVL 全屏独白模式 ############################################################

define gui.nvl_borders = Borders(0, 40, 0, 40)
define gui.nvl_list_length = 6
define gui.nvl_height = None
define gui.nvl_spacing = 18

define gui.nvl_name_xpos = 460
define gui.nvl_name_ypos = 0
define gui.nvl_name_width = 220
define gui.nvl_name_xalign = 1.0

define gui.nvl_text_xpos = 495
define gui.nvl_text_ypos = 6
define gui.nvl_text_width = 940
define gui.nvl_text_xalign = 0.0

define gui.nvl_thought_xpos = 340
define gui.nvl_thought_ypos = 0
define gui.nvl_thought_width = 1240
define gui.nvl_thought_xalign = 0.0

define gui.nvl_button_xpos = 495
define gui.nvl_button_xalign = 0.0


## 中文换行规则 ################################################################

define gui.language = "unicode"


## 移动端适配变体（保留标准接口防止引擎报错） ###################################

init python:
    @gui.variant
    def touch():
        gui.quick_button_borders = Borders(20, 8, 20, 8)
        gui.quick_button_text_size = 32

    @gui.variant
    def small():
        gui.text_size = 42
        gui.name_text_size = 44
        gui.notify_text_size = 32
        gui.interface_text_size = 34
        gui.button_text_size = 34
        gui.label_text_size = 40
        gui.textbox_height = 372
        gui.name_xpos = 148
        gui.name_ypos = -36
        gui.namebox_height = 82
        gui.dialogue_xpos = 160
        gui.dialogue_ypos = 62
        gui.dialogue_width = 1600
        gui.quick_button_text_size = 32
        gui.quick_button_borders = Borders(20, 8, 20, 8)
        gui.navigation_xpos = 48
        gui.navigation_button_width = 312
        gui.slider_size = 40
        gui.choice_button_width = 1460
        gui.choice_button_height = 92
        gui.choice_button_text_size = 38
        gui.slot_button_text_size = 26
        gui.file_slot_cols = 2
        gui.file_slot_rows = 2
