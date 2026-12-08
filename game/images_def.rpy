## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 全角色、立绘差分(50)、场景背景(20)、事件CG(12)、全身宣传海报(5)与音频常量注册表

init -1 python:
    import renpy.display.image as _img

    def _safe_img(path, label_text="", kind="bg"):
        """Return real asset path when loadable, else a stylized gothic placeholder so engine never crashes."""
        if renpy.loadable(path):
            return path
        if kind == "sprite":
            return Fixed(
                Solid("#10182988", xsize=520, ysize=900),
                Frame("images/ui/panel_dark.png", Borders(36, 36, 36, 36), xsize=520, ysize=900),
                Text(label_text, align=(0.5, 0.5), size=28, color="#7FD8E8", text_align=0.5),
                xsize=520, ysize=900,
            )
        if kind == "promo":
            return Fixed(
                Solid("#0B101EE8", xsize=600, ysize=900),
                Frame("images/ui/panel_dark.png", Borders(36, 36, 36, 36), xsize=600, ysize=900),
                Text("【全身宣传海报占位】\n" + label_text, align=(0.5, 0.5), size=28, color="#F2D48E", text_align=0.5),
                xsize=600, ysize=900,
            )
        if kind == "cg":
            return Fixed(
                "gui/main_menu.png",
                Solid("#07091099"),
                Text("【CG 预览占位】\n" + label_text, align=(0.5, 0.5), size=36, color="#F2D48E", text_align=0.5),
            )
        return Fixed(
            "gui/game_menu.png",
            Solid("#080B1466"),
            Text("【场景占位】\n" + label_text, align=(0.5, 0.45), size=34, color="#D4AF6A", text_align=0.5),
        )

    def _safe_audio(primary, fallback=None):
        """Resolve .ogg or .ogg asset safely with fallback."""
        candidates = [primary]
        if primary.endswith(".ogg"):
            candidates.append(primary[:-4] + ".ogg")
        elif primary.endswith(".ogg"):
            candidates.append(primary[:-4] + ".ogg")
        if fallback:
            candidates.append(fallback)
        for c in candidates:
            if renpy.loadable(c):
                return c
        return primary

    def _ui_banner_path(section_key):
        """Detect optional decorative top banner produced by ui-audio-artisan."""
        candidates = [
            "images/ui/banner_{}.png".format(section_key),
            "images/ui/{}_banner.png".format(section_key),
            "images/ui/header_{}.png".format(section_key),
            "images/ui/header_banner.png",
            "images/ui/banner_ornament.png",
        ]
        for c in candidates:
            if renpy.loadable(c):
                return c
        return None


################################################################################
## 1. 角色定义（Character Definitions）
##    - 对白角色：清晰无衬线体（NotoSansSC）+ 亮暖白 #FBF8F1 + 专属角色名色
##      （全剧本 408 句台词均已自带「」/『』书名引号，故不叠加 what_prefix/what_suffix 以免双括号）
##    - 旁白 narrator：文学宋体衬线（NotoSerifSC + Georgia Italic）+ 月光银蓝 #B8C8DE
################################################################################

define shiori = Character(
    "白鹭 栞",
    image="shiori",
    color="#9CE5FF",
    who_color="#9CE5FF",
    what_color="#FBF8F1",
    what_font=gui.interface_text_font,
    who_outlines=[(2, "#060812E5", 0, 1)],
    what_outlines=[(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)],
    voice_tag="shiori",
)

define saya = Character(
    "月咏 纱夜",
    image="saya",
    color="#F7F1E3",
    who_color="#F7F1E3",
    what_color="#FBF8F1",
    what_font=gui.interface_text_font,
    who_outlines=[(2, "#060812E5", 0, 1)],
    what_outlines=[(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)],
    voice_tag="saya",
)

define rin = Character(
    "黑曜 凛",
    image="rin",
    color="#F4C86A",
    who_color="#F4C86A",
    what_color="#FBF8F1",
    what_font=gui.interface_text_font,
    who_outlines=[(2, "#060812E5", 0, 1)],
    what_outlines=[(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)],
    voice_tag="rin",
)

define rion = Character(
    "雾岛 璃音",
    image="rion",
    color="#C9B2FF",
    who_color="#C9B2FF",
    what_color="#FBF8F1",
    what_font=gui.interface_text_font,
    who_outlines=[(2, "#060812E5", 0, 1)],
    what_outlines=[(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)],
    voice_tag="rion",
)

define kanade = Character(
    "绯樱 奏",
    image="kanade",
    color="#FF9E94",
    who_color="#FF9E94",
    what_color="#FBF8F1",
    what_font=gui.interface_text_font,
    who_outlines=[(2, "#060812E5", 0, 1)],
    what_outlines=[(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)],
    voice_tag="kanade",
)

define klein = Character(
    "克莱因首席",
    color="#D8C7A0",
    who_color="#D8C7A0",
    what_color="#FBF8F1",
    what_font=gui.interface_text_font,
    who_outlines=[(2, "#060812E5", 0, 1)],
    what_outlines=[(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)],
    voice_tag="klein",
)
define astrea = klein

define mirror_shiori = Character(
    "镜中之栞",
    color="#A9C6E8",
    who_color="#A9C6E8",
    what_color="#FBF8F1",
    what_font=gui.interface_text_font,
    who_outlines=[(2, "#060812E5", 0, 1)],
    what_outlines=[(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)],
    voice_tag="mirror_shiori",
)
define echo = mirror_shiori

define bell_decree = Character(
    "【钟楼律令】",
    color="#F2D48E",
    who_color="#F2D48E",
    what_color="#F5E8C8",
    who_outlines=[(2, "#060812E5", 0, 1)],
    what_outlines=[(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)],
)

define narrator = Character(
    None,
    what_color="#B8C8DE",
    what_font=gui.latin_serif_italic_font,
    what_outlines=[(2, "#060812CC", 0, 1), (4, "#06081266", 0, 2)],
)


################################################################################
## 2. 场景背景注册（20 张 1920x1080 背景，同时支持 bg_xxx 与 bg xxx 两种写法）
################################################################################

image bg black = Solid("#05070D")
image bg_black = Solid("#05070D")
image white_flash = Solid("#EAF7FC")

## 基础主线 12 张背景
image bg_chapel_night = _safe_img("images/bg/bg_chapel_night.png", "琉璃大礼拜堂・子夜烛火", "bg")
image bg chapel_night = "bg_chapel_night"

image bg_chapel_day = _safe_img("images/bg/bg_chapel_day.png", "琉璃大礼拜堂・雪雾微光", "bg")
image bg chapel_day = "bg_chapel_day"

image bg_corridor_glass = _safe_img("images/bg/bg_corridor_glass.png", "琉璃共鸣长廊・彩绘玻璃", "bg")
image bg corridor_glass = "bg_corridor_glass"

image bg_courtyard_snow = _safe_img("images/bg/bg_courtyard_snow.png", "雪雾修院中庭・枯玫瑰与石像", "bg")
image bg courtyard_snow = "bg_courtyard_snow"

image bg_clockwork_room = _safe_img("images/bg/bg_clockwork_room.png", "青铜齿轮钟室・悬吊琉璃钟", "bg")
image bg clockwork_room = "bg_clockwork_room"

image bg_archive_library = _safe_img("images/bg/bg_archive_library.png", "古谱档案阁・螺旋书架与烛台", "bg")
image bg archive_library = "bg_archive_library"

image bg_archive_fire = _safe_img("images/bg/bg_archive_fire.png", "古谱档案阁・余烬与焚毁现场", "bg")
image bg archive_fire = "bg_archive_fire"

image bg_glass_coffin_vault = _safe_img("images/bg/bg_glass_coffin_vault.png", "地下共鸣密室・冰封玻璃棺", "bg")
image bg glass_coffin_vault = "bg_glass_coffin_vault"

image bg_roundtable_trial = _safe_img("images/bg/bg_roundtable_trial.png", "审诗圆桌审判厅・哥特穹顶与天平", "bg")
image bg roundtable_trial = "bg_roundtable_trial"

image bg_dorm_night = _safe_img("images/bg/bg_dorm_night.png", "少女寝室・蕾丝窗帘与雪夜月光", "bg")
image bg dorm_night = "bg_dorm_night"

image bg_belfry_top = _safe_img("images/bg/bg_belfry_top.png", "钟楼顶端・巨型琉璃主钟与暴风雪", "bg")
image bg belfry_top = "bg_belfry_top"

image bg_cliff_dawn = _safe_img("images/bg/bg_cliff_dawn.png", "破晓海崖・云开见日与碎裂琉璃光尘", "bg")
image bg cliff_dawn = "bg_cliff_dawn"

## 升维扩建新增 8 张哥特与多周目背景（总计 20 张）
image bg_stained_balcony = _safe_img("images/bg/bg_stained_balcony.png", "彩色琉璃观雪露台・月下海崖", "bg")
image bg stained_balcony = "bg_stained_balcony"

image bg_underground_organ = _safe_img("images/bg/bg_underground_organ.png", "地下巨型水压管风琴厅・共鸣水池", "bg")
image bg underground_organ = "bg_underground_organ"

image bg_tea_parlor = _safe_img("images/bg/bg_tea_parlor.png", "黑蔷薇红茶沙龙・壁炉暖光", "bg")
image bg tea_parlor = "bg_tea_parlor"

image bg_violin_atelier = _safe_img("images/bg/bg_violin_atelier.png", "旧日制琴工坊・松香与木屑", "bg")
image bg violin_atelier = "bg_violin_atelier"

image bg_bell_foundry_ruin = _safe_img("images/bg/bg_bell_foundry_ruin.png", "旧铸钟坊废墟・十三年前焦痕炉心", "bg")
image bg bell_foundry_ruin = "bg_bell_foundry_ruin"

image bg_mirror_sanctum = _safe_img("images/bg/bg_mirror_sanctum.png", "镜面回响圣堂・水银镜阵与星象穹顶", "bg")
image bg mirror_sanctum = "bg_mirror_sanctum"

image bg_snow_harbor_pier = _safe_img("images/bg/bg_snow_harbor_pier.png", "蚀声海崖雪港旧栈桥・断缆雾灯", "bg")
image bg snow_harbor_pier = "bg_snow_harbor_pier"

image bg_dawn_courtyard = _safe_img("images/bg/bg_dawn_courtyard.png", "晨曦融雪修院中庭・破晓重聚", "bg")
image bg dawn_courtyard = "bg_dawn_courtyard"


################################################################################
## 3. 事件 CG 注册（12 张 1920x1080，同时支持 cg_xxx 与 cg xxx）
################################################################################

image cg_title_main = _safe_img("images/cg/cg_title_main.png", "终夜琉璃之召", "cg")
image cg title_main = "cg_title_main"

image cg_01_glass_coffin = _safe_img("images/cg/cg_01_glass_coffin.png", "CG01・冰棺中的守门人", "cg")
image cg 01_glass_coffin = "cg_01_glass_coffin"

image cg_02_saya_prayer = _safe_img("images/cg/cg_02_saya_prayer.png", "CG02・血蜡与月下圣咏", "cg")
image cg 02_saya_prayer = "cg_02_saya_prayer"

image cg_03_rin_clockwork = _safe_img("images/cg/cg_03_rin_clockwork.png", "CG03・齿轮与悬钟的调律", "cg")
image cg 03_rin_clockwork = "cg_03_rin_clockwork"

image cg_04_trial_clash = _safe_img("images/cg/cg_04_trial_clash.png", "CG04・审诗圆桌的光纹交锋", "cg")
image cg 04_trial_clash = "cg_04_trial_clash"

image cg_05_rion_flames = _safe_img("images/cg/cg_05_rion_flames.png", "CG05・余烬中的决绝护卷", "cg")
image cg 05_rion_flames = "cg_05_rion_flames"

image cg_06_kanade_cello = _safe_img("images/cg/cg_06_kanade_cello.png", "CG06・暴雨夜的断弦崩泣", "cg")
image cg 06_kanade_cello = "cg_06_kanade_cello"

image cg_07_true_dawn = _safe_img("images/cg/cg_07_true_dawn.png", "CG07・破晓的第五和弦", "cg")
image cg 07_true_dawn = "cg_07_true_dawn"

image cg_08_bad_doll = _safe_img("images/cg/cg_08_bad_doll.png", "CG08・琉璃棺中的永恒安魂曲", "cg")
image cg 08_bad_doll = "cg_08_bad_doll"

## 新增 3 张多周目电影级 CG
image cg_09_mirror_duet = _safe_img("images/cg/cg_09_mirror_duet.png", "CG09・镜面双影的二重奏", "cg")
image cg 09_mirror_duet = "cg_09_mirror_duet"

image cg_10_foundry_memory = _safe_img("images/cg/cg_10_foundry_memory.png", "CG10・铸钟炉火中的四岁白鹭", "cg")
image cg 10_foundry_memory = "cg_10_foundry_memory"

image cg_11_epilogue_concert = _safe_img("images/cg/cg_11_epilogue_concert.png", "CG11・终夜之外的重逢音乐会", "cg")
image cg 11_epilogue_concert = "cg_11_epilogue_concert"

## 新增扩展 CG（v2.2 全部 6 张，画师落盘前由 _safe_img 自动兜底）
image cg_12_tea_parlor_warmth = _safe_img("images/cg/cg_12_tea_parlor_warmth.png", "CG12・温室暖灯与玫瑰茶会", "cg")
image cg 12_tea_parlor_warmth = "cg_12_tea_parlor_warmth"

image cg_13_midnight_staircase = _safe_img("images/cg/cg_13_midnight_staircase.png", "CG13・午夜螺旋阶梯的对峙", "cg")
image cg 13_midnight_staircase = "cg_13_midnight_staircase"

image cg_14_forbidden_score = _safe_img("images/cg/cg_14_forbidden_score.png", "CG14・烛火古书阁的封印乐谱", "cg")
image cg 14_forbidden_score = "cg_14_forbidden_score"

image cg_15_rooftop_snow_duet = _safe_img("images/cg/cg_15_rooftop_snow_duet.png", "CG15・钟楼露台的雪夜合奏", "cg")
image cg 15_rooftop_snow_duet = "cg_15_rooftop_snow_duet"

image cg_16_stained_glass_verdict = _safe_img("images/cg/cg_16_stained_glass_verdict.png", "CG16・彩窗穹顶下的终极指证", "cg")
image cg 16_stained_glass_verdict = "cg_16_stained_glass_verdict"

image cg_17_shiori_moonlight_solo = _safe_img("images/cg/cg_17_shiori_moonlight_solo.png", "CG17・月下琉璃露台的审诗者", "cg")
image cg 17_shiori_moonlight_solo = "cg_17_shiori_moonlight_solo"

## 新增扩展 CG（v2.3 Krea2 极致光影 5 张，同时用于主菜单动态壁纸轮播）
image cg_18_starlight_library_duet = _safe_img("images/cg/cg_18_starlight_library_duet.png", "CG18・星辉古阁的暮色二重奏", "cg")
image cg 18_starlight_library_duet = "cg_18_starlight_library_duet"

image cg_19_winter_chapel_sunbeam = _safe_img("images/cg/cg_19_winter_chapel_sunbeam.png", "CG19・冬日圣堂的虹彩晨光", "cg")
image cg 19_winter_chapel_sunbeam = "cg_19_winter_chapel_sunbeam"

image cg_20_rooftop_aurora_promise = _safe_img("images/cg/cg_20_rooftop_aurora_promise.png", "CG20・钟楼雪巅的极光之约", "cg")
image cg 20_rooftop_aurora_promise = "cg_20_rooftop_aurora_promise"

image cg_21_five_girls_concert_hall = _safe_img("images/cg/cg_21_five_girls_concert_hall.png", "CG21・金色圣殿的五重协奏", "cg")
image cg 21_five_girls_concert_hall = "cg_21_five_girls_concert_hall"

image cg_22_spring_thaw_courtyard = _safe_img("images/cg/cg_22_spring_thaw_courtyard.png", "CG22・初樱融雪的钟楼中庭", "cg")
image cg 22_spring_thaw_courtyard = "cg_22_spring_thaw_courtyard"

image cg_23_stained_glass_waltz = _safe_img("images/cg/cg_23_stained_glass_waltz.png", "CG23・彩窗穹顶的月光华尔兹", "cg")
image cg 23_stained_glass_waltz = "cg_23_stained_glass_waltz"

image cg_24_candlelight_sheet_music = _safe_img("images/cg/cg_24_candlelight_sheet_music.png", "CG24・烛光古谱与银叉共鸣", "cg")
image cg 24_candlelight_sheet_music = "cg_24_candlelight_sheet_music"

image cg_25_snowy_bridge_lanterns = _safe_img("images/cg/cg_25_snowy_bridge_lanterns.png", "CG25・雪夜铁桥与万千琉璃灯", "cg")
image cg 25_snowy_bridge_lanterns = "cg_25_snowy_bridge_lanterns"

image cg_26_kanade_sunset_violin = _safe_img("images/cg/cg_26_kanade_sunset_violin.png", "CG26・金色晚霞下的独奏小提琴", "cg")
image cg 26_kanade_sunset_violin = "cg_26_kanade_sunset_violin"

image cg_27_shiori_mirror_reflection = _safe_img("images/cg/cg_27_shiori_mirror_reflection.png", "CG27・水镜双生的琉璃倒影", "cg")
image cg 27_shiori_mirror_reflection = "cg_27_shiori_mirror_reflection"


################################################################################
## 4. 五位少女全身宣传立绘海报注册（5 张）
################################################################################

image promo_shiori = _safe_img("images/promo/promo_shiori.png", "白鹭 栞\n第零声部・银叉调律者", "promo")
image promo_saya = _safe_img("images/promo/promo_saya.png", "月咏 纱夜\n暗绯蔷薇・圣歌队首席", "promo")
image promo_rin = _safe_img("images/promo/promo_rin.png", "黑曜 凛\n琥珀齿轮・管风琴与怀表匠", "promo")
image promo_rion = _safe_img("images/promo/promo_rion.png", "雾岛 璃音\n银月残卷・古谱守望者", "promo")
image promo_kanade = _safe_img("images/promo/promo_kanade.png", "绯樱 奏\n炽樱断弦・大提琴首席", "promo")


################################################################################
## 5. 五位少女 50 张立绘表情差分注册
################################################################################

## 5.1 白鹭 栞 shiori (7 + 5 = 12 张)
image shiori neutral = _safe_img("images/sprites/shiori/shiori_neutral.png", "白鹭 栞\nneutral", "sprite")
image shiori thinking = _safe_img("images/sprites/shiori/shiori_thinking.png", "白鹭 栞\nthinking", "sprite")
image shiori surprised = _safe_img("images/sprites/shiori/shiori_surprised.png", "白鹭 栞\nsurprised", "sprite")
image shiori determined = _safe_img("images/sprites/shiori/shiori_determined.png", "白鹭 栞\ndetermined", "sprite")
image shiori sad = _safe_img("images/sprites/shiori/shiori_sad.png", "白鹭 栞\nsad", "sprite")
image shiori blush = _safe_img("images/sprites/shiori/shiori_blush.png", "白鹭 栞\nblush", "sprite")
image shiori awaken = _safe_img("images/sprites/shiori/shiori_awaken.png", "白鹭 栞\nawaken", "sprite")
image shiori smile = _safe_img("images/sprites/shiori/shiori_smile.png", "白鹭 栞\nsmile", "sprite")
image shiori crying = _safe_img("images/sprites/shiori/shiori_crying.png", "白鹭 栞\ncrying", "sprite")
image shiori cold_glare = _safe_img("images/sprites/shiori/shiori_cold_glare.png", "白鹭 栞\ncold_glare", "sprite")
image shiori holding_fork = _safe_img("images/sprites/shiori/shiori_holding_fork.png", "白鹭 栞\nholding_fork", "sprite")
image shiori gothic_cloak = _safe_img("images/sprites/shiori/shiori_gothic_cloak.png", "白鹭 栞\ngothic_cloak", "sprite")

## 5.2 月咏 纱夜 saya (10)
image saya neutral = _safe_img("images/sprites/saya/saya_neutral.png", "月咏 纱夜\nneutral", "sprite")
image saya gentle_smile = _safe_img("images/sprites/saya/saya_gentle_smile.png", "月咏 纱夜\ngentle_smile", "sprite")
image saya praying = _safe_img("images/sprites/saya/saya_praying.png", "月咏 纱夜\npraying", "sprite")
image saya surprised = _safe_img("images/sprites/saya/saya_surprised.png", "月咏 纱夜\nsurprised", "sprite")
image saya cold_glare = _safe_img("images/sprites/saya/saya_cold_glare.png", "月咏 纱夜\ncold_glare", "sprite")
image saya sad = _safe_img("images/sprites/saya/saya_sad.png", "月咏 纱夜\nsad", "sprite")
image saya crying = _safe_img("images/sprites/saya/saya_crying.png", "月咏 纱夜\ncrying", "sprite")
image saya blush = _safe_img("images/sprites/saya/saya_blush.png", "月咏 纱夜\nblush", "sprite")
image saya guilty = _safe_img("images/sprites/saya/saya_guilty.png", "月咏 纱夜\nguilty", "sprite")
image saya shadow = _safe_img("images/sprites/saya/saya_shadow.png", "月咏 纱夜\nshadow", "sprite")

## 5.3 黑曜 凛 rin (10)
image rin neutral = _safe_img("images/sprites/rin/rin_neutral.png", "黑曜 凛\nneutral", "sprite")
image rin smirk = _safe_img("images/sprites/rin/rin_smirk.png", "黑曜 凛\nsmirk", "sprite")
image rin annoyed = _safe_img("images/sprites/rin/rin_annoyed.png", "黑曜 凛\nannoyed", "sprite")
image rin surprised = _safe_img("images/sprites/rin/rin_surprised.png", "黑曜 凛\nsurprised", "sprite")
image rin thinking = _safe_img("images/sprites/rin/rin_thinking.png", "黑曜 凛\nthinking", "sprite")
image rin serious = _safe_img("images/sprites/rin/rin_serious.png", "黑曜 凛\nserious", "sprite")
image rin blush = _safe_img("images/sprites/rin/rin_blush.png", "黑曜 凛\nblush", "sprite")
image rin vulnerable = _safe_img("images/sprites/rin/rin_vulnerable.png", "黑曜 凛\nvulnerable", "sprite")
image rin angry = _safe_img("images/sprites/rin/rin_angry.png", "黑曜 凛\nangry", "sprite")
image rin soft_smile = _safe_img("images/sprites/rin/rin_soft_smile.png", "黑曜 凛\nsoft_smile", "sprite")

## 5.4 雾岛 璃音 rion (9)
image rion neutral = _safe_img("images/sprites/rion/rion_neutral.png", "雾岛 璃音\nneutral", "sprite")
image rion mysterious_smile = _safe_img("images/sprites/rion/rion_mysterious_smile.png", "雾岛 璃音\nmysterious_smile", "sprite")
image rion reading = _safe_img("images/sprites/rion/rion_reading.png", "雾岛 璃音\nreading", "sprite")
image rion surprised = _safe_img("images/sprites/rion/rion_surprised.png", "雾岛 璃音\nsurprised", "sprite")
image rion fear = _safe_img("images/sprites/rion/rion_fear.png", "雾岛 璃音\nfear", "sprite")
image rion crying = _safe_img("images/sprites/rion/rion_crying.png", "雾岛 璃音\ncrying", "sprite")
image rion weak = _safe_img("images/sprites/rion/rion_weak.png", "雾岛 璃音\nweak", "sprite")
image rion blush = _safe_img("images/sprites/rion/rion_blush.png", "雾岛 璃音\nblush", "sprite")
image rion resolved = _safe_img("images/sprites/rion/rion_resolved.png", "雾岛 璃音\nresolved", "sprite")

## 5.5 绯樱 奏 kanade (9)
image kanade neutral = _safe_img("images/sprites/kanade/kanade_neutral.png", "绯樱 奏\nneutral", "sprite")
image kanade bright_smile = _safe_img("images/sprites/kanade/kanade_bright_smile.png", "绯樱 奏\nbright_smile", "sprite")
image kanade playful = _safe_img("images/sprites/kanade/kanade_playful.png", "绯樱 奏\nplayful", "sprite")
image kanade surprised = _safe_img("images/sprites/kanade/kanade_surprised.png", "绯樱 奏\nsurprised", "sprite")
image kanade worried = _safe_img("images/sprites/kanade/kanade_worried.png", "绯樱 奏\nworried", "sprite")
image kanade angry = _safe_img("images/sprites/kanade/kanade_angry.png", "绯樱 奏\nangry", "sprite")
image kanade broken_crying = _safe_img("images/sprites/kanade/kanade_broken_crying.png", "绯樱 奏\nbroken_crying", "sprite")
image kanade blush = _safe_img("images/sprites/kanade/kanade_blush.png", "绯樱 奏\nblush", "sprite")
image kanade gentle = _safe_img("images/sprites/kanade/kanade_gentle.png", "绯樱 奏\ngentle", "sprite")


################################################################################
## 6. 音频常量注册（8 首 BGM + 21 组 SFX，兼顾物理 .ogg 文件名与资产清单别名）
################################################################################

## BGM 物理文件常量
define audio.bgm_intro_overture = _safe_audio("audio/bgm/bgm_intro_overture.ogg", "audio/bgm/bgm_title.ogg")
define audio.bgm_title = _safe_audio("audio/bgm/bgm_title.ogg")
define audio.bgm_daily_snow = _safe_audio("audio/bgm/bgm_daily_snow.ogg", "audio/bgm/bgm_title.ogg")
define audio.bgm_mystery_corridor = _safe_audio("audio/bgm/bgm_mystery_corridor.ogg", "audio/bgm/bgm_title.ogg")
define audio.bgm_investigation = _safe_audio("audio/bgm/bgm_investigation.ogg", "audio/bgm/bgm_title.ogg")
define audio.bgm_trial_debate = _safe_audio("audio/bgm/bgm_trial_debate.ogg", "audio/bgm/bgm_title.ogg")
define audio.bgm_synesthesia = _safe_audio("audio/bgm/bgm_synesthesia.ogg", "audio/bgm/bgm_title.ogg")
define audio.bgm_tragedy_confession = _safe_audio("audio/bgm/bgm_tragedy_confession.ogg", "audio/bgm/bgm_title.ogg")
define audio.bgm_dawn_true = _safe_audio("audio/bgm/bgm_dawn_true.ogg", "audio/bgm/bgm_title.ogg")
define audio.bgm_tea_parlor = _safe_audio("audio/bgm/bgm_tea_parlor.ogg", "audio/bgm/bgm_daily_snow.ogg")
define audio.bgm_trial_climax = _safe_audio("audio/bgm/bgm_trial_climax.ogg", "audio/bgm/bgm_trial_debate.ogg")
define audio.bgm_moonlight_bond = _safe_audio("audio/bgm/bgm_moonlight_bond.ogg", "audio/bgm/bgm_daily_snow.ogg")

## BGM 叙事清单别名
define audio.bgm_title_nocturne = audio.bgm_title
define audio.bgm_chapel_mystery = audio.bgm_mystery_corridor
define audio.bgm_investigation_clockwork = audio.bgm_investigation
define audio.bgm_synesthesia_pulse = audio.bgm_synesthesia
define audio.bgm_roundtable_trial = audio.bgm_trial_debate
define audio.bgm_crisis_flames = audio.bgm_tragedy_confession
define audio.bgm_bond_snowlight = audio.bgm_daily_snow
define audio.bgm_true_dawn = audio.bgm_dawn_true
define audio.bgm_bad_requiem = audio.bgm_tragedy_confession

## SFX 物理文件常量
define audio.sfx_bell_1 = _safe_audio("audio/sfx/sfx_bell_1.ogg")
define audio.sfx_bell_2 = _safe_audio("audio/sfx/sfx_bell_2.ogg")
define audio.sfx_bell_3 = _safe_audio("audio/sfx/sfx_bell_3.ogg")
define audio.sfx_bell_4 = _safe_audio("audio/sfx/sfx_bell_4.ogg")
define audio.sfx_bell_5 = _safe_audio("audio/sfx/sfx_bell_5.ogg")
define audio.sfx_clock_13 = _safe_audio("audio/sfx/sfx_clock_13.ogg")
define audio.sfx_objection = _safe_audio("audio/sfx/sfx_objection.ogg")
define audio.sfx_glass_shatter = _safe_audio("audio/sfx/sfx_glass_shatter.ogg")
define audio.sfx_prism_activate = _safe_audio("audio/sfx/sfx_prism_activate.ogg")
define audio.sfx_evidence_get = _safe_audio("audio/sfx/sfx_evidence_get.ogg")
define audio.sfx_page_turn = _safe_audio("audio/sfx/sfx_page_turn.ogg")
define audio.sfx_heartbeat = _safe_audio("audio/sfx/sfx_heartbeat.ogg")
define audio.sfx_gavel = _safe_audio("audio/sfx/sfx_gavel.ogg")
define audio.sfx_ui_hover = _safe_audio("audio/sfx/sfx_ui_hover.ogg")
define audio.sfx_ui_click = _safe_audio("audio/sfx/sfx_ui_click.ogg")
define audio.sfx_ui_confirm = _safe_audio("audio/sfx/sfx_ui_confirm.ogg")
define audio.sfx_ui_back = _safe_audio("audio/sfx/sfx_ui_back.ogg")
define audio.sfx_ui_page = _safe_audio("audio/sfx/sfx_ui_page.ogg")
define audio.sfx_ui_save = _safe_audio("audio/sfx/sfx_ui_save.ogg")
define audio.sfx_ui_load = _safe_audio("audio/sfx/sfx_ui_load.ogg")
define audio.sfx_ui_tab = _safe_audio("audio/sfx/sfx_ui_tab.ogg")
define audio.sfx_ui_slider = _safe_audio("audio/sfx/sfx_ui_slider.ogg")
define audio.sfx_ui_toggle = _safe_audio("audio/sfx/sfx_ui_toggle.ogg")
define audio.sfx_ui_choice = _safe_audio("audio/sfx/sfx_ui_choice.ogg")
define audio.sfx_ui_music_play = _safe_audio("audio/sfx/sfx_ui_music_play.ogg")
define audio.sfx_ui_gallery = _safe_audio("audio/sfx/sfx_ui_gallery.ogg")
define audio.sfx_ui_notify = _safe_audio("audio/sfx/sfx_ui_notify.ogg")
define audio.sfx_bell_correct = _safe_audio("audio/sfx/sfx_bell_correct.ogg")
define audio.sfx_bell_wrong = _safe_audio("audio/sfx/sfx_bell_wrong.ogg")
define audio.sfx_snow_wind = _safe_audio("audio/sfx/sfx_snow_wind.ogg")

## SFX 叙事清单别名与拓展音效
define audio.sfx_bell_note_c4 = audio.sfx_bell_1
define audio.sfx_bell_note_d4 = audio.sfx_bell_2
define audio.sfx_bell_note_e4 = audio.sfx_bell_3
define audio.sfx_bell_note_g4 = audio.sfx_bell_4
define audio.sfx_bell_note_a4 = audio.sfx_bell_5
define audio.sfx_bell_toll = audio.sfx_clock_13
define audio.sfx_bell_13th_crack = audio.sfx_clock_13
define audio.sfx_fork_ring = audio.sfx_prism_activate
define audio.sfx_synesthesia_glitch = audio.sfx_bell_wrong
define audio.sfx_evidence_present = audio.sfx_objection
define audio.sfx_scale_drop = audio.sfx_gavel
define audio.sfx_clock_tick = audio.sfx_gavel
define audio.sfx_fire_crackle = _safe_audio("audio/sfx/sfx_fire_crackle.ogg", "audio/sfx/sfx_clock_13.ogg")
define audio.sfx_cello_snap = _safe_audio("audio/sfx/sfx_cello_snap.ogg", "audio/sfx/sfx_glass_shatter.ogg")
define audio.sfx_cylinder_play = _safe_audio("audio/sfx/sfx_cylinder_play.ogg", "audio/sfx/sfx_prism_activate.ogg")
define audio.sfx_wind_blizzard = audio.sfx_snow_wind
