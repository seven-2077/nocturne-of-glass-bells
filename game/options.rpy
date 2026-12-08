## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 核心工程配置 options.rpy

## 基础游戏信息 ##############################################################

define config.name = _("琉璃钟楼的终夜审诗")
define config.version = "2.6.0"
define gui.show_name = True

define gui.about = _p("""
《琉璃钟楼的终夜审诗》（Nocturne of Glass Bells）

风雪封山的圣塞西莉亚琉璃钟楼院，在跨夜零点的第十三声主钟裂音之后，时间与乐音一同碎裂。
你——共鸣调律士「白鹭 栞」，将执起银质音叉与声波棱镜，在黎明破晓前走完长廊搜证、视音联觉辨伪与审诗圆桌对质，裁定隐藏在五重旋律背后的真相。

核心系统：
· 长廊自由搜证 & 音骸物证簿
· 视音联觉棱镜（波形辨伪与心律共振）
· 琉璃悬钟五音调律解谜
· 审诗圆桌天平对质与指证异议

字体致谢：Noto Serif SC / Noto Sans SC / Georgia
""")

define build.name = "NocturneOfGlassBells"
define config.save_directory = "nocturne_of_glass_bells"
define config.window_icon = "gui/window_icon.png"


## 音频与混音器配置 ############################################################

define config.has_sound = True
define config.has_music = True
define config.has_voice = True

define config.main_menu_music = "audio/bgm/bgm_title.ogg"
define config.sample_sound = "audio/sfx/sfx_bell_1.ogg"

define config.default_music_volume = 0.72
define config.default_sfx_volume = 0.85
define config.default_voice_volume = 0.90

## 独立雪夜环境音通道（使用独立 ambient 混音器供调律控制台单独调节）
init python:
    renpy.music.register_channel("ambient", mixer="ambient", loop=True, tight=True)

init 999 python:
    if hasattr(_preferences, "volumes") and "ambient" not in _preferences.volumes:
        _preferences.volumes["ambient"] = 0.80
    if hasattr(_preferences, "mute") and "ambient" not in _preferences.mute:
        _preferences.mute["ambient"] = False


## 默认转场与对话框管理 ########################################################

define config.enter_transition = Dissolve(0.28)
define config.exit_transition = Dissolve(0.28)
define config.intra_transition = Dissolve(0.22)
define config.after_load_transition = Dissolve(0.42)
define config.end_game_transition = Dissolve(0.55)

define config.window = "auto"
define config.window_show_transition = Dissolve(0.20)
define config.window_hide_transition = Dissolve(0.20)


## 历史记录与偏好默认设置 ######################################################

define config.history_length = 250
define config.rollback_enabled = True
define config.default_fullscreen = False
## 移动端 20:9/21:9 全面屏与超宽屏留边色（对齐暗夜曜石底色 gui.obsidian_color，替代生硬纯黑）
define config.gl_clear_color = "#0B0E17"

## Android 9+ (API 28+) 运行时开启刘海/挖孔屏短边延伸（消除挖孔侧额外黑边，不影响 16:9 画面比例）
init 999 python:
    if renpy.android:
        try:
            from jnius import autoclass
            from android.runnable import run_on_ui_thread

            @run_on_ui_thread
            def _enable_android_cutout_short_edges():
                BuildVersion = autoclass("android.os.Build$VERSION")
                if BuildVersion.SDK_INT >= 28:
                    PythonSDLActivity = autoclass("org.renpy.android.PythonSDLActivity")
                    LayoutParams = autoclass("android.view.WindowManager$LayoutParams")
                    activity = PythonSDLActivity.mActivity
                    if activity is not None:
                        win = activity.getWindow()
                        lp = win.getAttributes()
                        lp.layoutInDisplayCutoutMode = LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES
                        win.setAttributes(lp)

            _enable_android_cutout_short_edges()
        except Exception:
            pass

default preferences.text_cps = 48
default preferences.afm_time = 14


## 构建打包规则 ################################################################

init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('tools/**', None)
    build.classify('raw_renders/**', None)
    build.classify('raw_bgm_import/**', None)
    build.classify('docs/**', None)
    build.classify('*.txt', None)
    build.classify('*.keystore', None)

    build.documentation('*.html')
    build.documentation('*.txt')
    build.documentation('*.md')
