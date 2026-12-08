## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 核心状态变量（Rollback 安全）、全量结构化数据库与辅助接口

################################################################################
## 1. Rollback 安全的全局游戏状态变量（全部使用 default 声明）
################################################################################

default harmony = 100
default res_saya = 0
default res_rin = 0
default res_rion = 0
default res_kanade = 0

default evidence_list = []
default collected_evidence = []
default evidence_new_flag = False
default last_evidence_toast = None

default investigated_hotspots = {}
default bell_puzzle_solved = False
default bell_sequence = []
default bell_hint_tier = 0
default bell_attempts = 0

default synesthesia_solved = []
default synesthesia_hits = 0

default trial1_score = 0
default trial2_score = 0
default last_trial_passed = True

default night_bond_choice = None
default current_chapter_title = "第一幕 · 裂音之夜"
default current_location = "圣塞西莉亚琉璃大礼拜堂"
default current_time_str = "23:45"

## 当周目 NG+ 轮回与剧情进度状态
default current_loop = 1
default ngp_mirror_awakened = False
default tea_party_done = False

## 持久化鉴赏档案与多周目继承状态
default persistent.unlocked_endings = []
default persistent.unlocked_cgs = ["cg_title_main"]
default persistent.unlocked_bgm = []
default persistent.playthrough_count = 0
default persistent.loop_tier = 1
default persistent.unlocked_chapters = ["prologue", "act1"]
default persistent.unlocked_epilogues = []
default persistent.unlocked_diaries = []
default persistent.snow_density = "light"
default persistent.high_contrast_text = False
default persistent.textbox_ornaments = True
default persistent.click_fx = True
default persistent.touch_labels = False
default persistent._pending_loop_tier = 1


################################################################################
## 2. 音骸物证吐司弹窗 Screen（非阻塞式通知）
################################################################################

screen evidence_toast_screen(ev_id):
    zorder 150
    $ _ev = EVIDENCE_DB.get(ev_id)
    if _ev:
        frame at notify_appear:
            xpos 36
            ypos 92
            xsize 520
            padding (20, 14)
            background Frame("images/ui/evidence_card_hover.png", Borders(24, 16, 24, 16))
            hbox:
                spacing 16
                yalign 0.5
                add _ev["icon"]:
                    xsize 72
                    ysize 72
                vbox:
                    spacing 4
                    yalign 0.5
                    text "✦ 收录音骸物证":
                        font gui.interface_bold_font
                        size 17
                        color gui.ice_cyan_color
                    text _ev["name"]:
                        font gui.serif_bold_font
                        size 24
                        color gui.gold_bright_color
                    text _ev["summary"]:
                        size 17
                        color "#D4D8E4"
                        xmaximum 390
        timer 3.4 action Hide("evidence_toast_screen")


################################################################################
## 3. 结构化数据表（init python）
################################################################################

init python:

    def _ensure_persistent_lists():
        if persistent.unlocked_endings is None:
            persistent.unlocked_endings = []
        if persistent.unlocked_cgs is None:
            persistent.unlocked_cgs = ["cg_title_main"]
        elif "cg_title_main" not in persistent.unlocked_cgs:
            persistent.unlocked_cgs = list(persistent.unlocked_cgs) + ["cg_title_main"]
        if persistent.unlocked_bgm is None:
            persistent.unlocked_bgm = []
        if persistent.playthrough_count is None:
            persistent.playthrough_count = 0
        if persistent.loop_tier is None or persistent.loop_tier < 1:
            persistent.loop_tier = 1
        if persistent.unlocked_chapters is None:
            persistent.unlocked_chapters = ["prologue", "act1"]
        else:
            base_chs = list(persistent.unlocked_chapters)
            for _req_ch in ("prologue", "act1"):
                if _req_ch not in base_chs:
                    base_chs.append(_req_ch)
            persistent.unlocked_chapters = base_chs
        if persistent.unlocked_epilogues is None:
            persistent.unlocked_epilogues = []
        if persistent.unlocked_diaries is None:
            persistent.unlocked_diaries = []
        if persistent.snow_density not in ("off", "light", "heavy"):
            persistent.snow_density = "light"
        if persistent.high_contrast_text is None:
            persistent.high_contrast_text = False
        if persistent.textbox_ornaments is None:
            persistent.textbox_ornaments = True
        if persistent._pending_loop_tier not in (1, 2, 3):
            persistent._pending_loop_tier = 1

    def _safe_icon(primary, fallback):
        return primary if renpy.loadable(primary) else fallback

    def _apply_pending_loop_tier():
        pending = getattr(persistent, "_pending_loop_tier", 1)
        store.current_loop = pending if pending in (1, 2, 3) else 1
        persistent._pending_loop_tier = 1

    if _apply_pending_loop_tier not in config.start_callbacks:
        config.start_callbacks.append(_apply_pending_loop_tier)

    _ensure_persistent_lists()

    EVIDENCE_ORDER = [
        "ev_broken_fork",
        "ev_gold_review",
        "ev_wax_score",
        "ev_corridor_glass",
        "ev_burned_roster",
        "ev_brass_pin",
        "ev_charred_chronicle",
        "ev_hizakura_letter",
        "ev_cello_string",
        "ev_zero_manuscript",
        "ev_copper_cylinder",
        "ev_silver_ribbon",
        "ev_foundry_bell_core",
        "ev_mirror_score",
        "ev_outer_sea_seal",
    ]

    EVIDENCE_DB = {
        "ev_broken_fork": {
            "id": "ev_broken_fork",
            "order": 1,
            "name": "断折的纯银基准音叉",
            "category": "声学器物",
            "location": "Act 1 · 地下共鸣密室",
            "icon": "images/items/ev_01.png",
            "summary": "断面呈由内向外震裂的结晶纹，非外力砍折。",
            "description": "刻有「440Hz / A.v.K」的克莱因首席随身纯银音叉。它曾插在冰封玻璃棺上的寒霜之中，断面毫无钝器或利刃撞击痕迹，而是罕见的金属内部声波共振晶裂。",
            "usage": "第一场审诗第3轮（排除普通凶杀）；终夜审诗第2轮（佐证首席共振自封）",
        },
        "ev_gold_review": {
            "id": "ev_gold_review",
            "order": 2,
            "name": "金粉判词拓片",
            "category": "声波奇象",
            "location": "Act 1 · 地下共鸣密室",
            "icon": "images/items/ev_12.png",
            "summary": "「五人之中，有一人正在演奏窃来的心跳。」——实为克拉尼干涉图。",
            "description": "自地下密室玄武岩石壁拓印下的金粉字迹。白鹭栞通过视音症观测发现，每一粒金粉都严格排布在超低频驻波的波节线上，绝非任何人手所能撒写。",
            "usage": "第一场审诗第3轮（证明密室判词乃主钟声波所刻）",
        },
        "ev_wax_score": {
            "id": "ev_wax_score",
            "order": 3,
            "name": "沾染红蜡的《绝响谱》扉页",
            "category": "乐谱证物",
            "location": "Act 1 · 琉璃大礼拜堂",
            "icon": "images/items/ev_03.png",
            "summary": "圣歌队暗红蜜蜡已凝固，0.3mm黑墨改拍印痕压在蜡迹之上。",
            "description": "礼拜堂指挥台上的《七夜绝响谱》首页。表面滴有月咏纱夜常用的暗红蔷薇祈祷蜜蜡；但第三小节从4/4拍改为7/8拍的极细黑色工程钢笔墨迹，精准覆盖在凝固蜡滴边缘之上。",
            "usage": "视音联觉辨伪1（击破纱夜撒谎）；第一场审诗第1轮（证明滴蜡与改拍非同一人）",
        },
        "ev_corridor_glass": {
            "id": "ev_corridor_glass",
            "order": 4,
            "name": "裂纹彩绘玻璃残片",
            "category": "物证碎片",
            "location": "Act 1 · 琉璃共鸣长廊",
            "icon": "images/items/ev_02.png",
            "summary": "子时震落的长廊蓝紫琉璃，断口附着地下密室特有的低温霜花。",
            "description": "第十三声裂音爆发时从共鸣长廊高窗震落的彩绘玻璃。整座学院的暗布声学管道将塔顶主钟与地下密室贯通，唯有熟知管风琴与钟楼拍频换算之人才能算出避开共振的7/8拍。",
            "usage": "第一场审诗第2轮（引出黑曜凛改拍阻止共振的真相）",
        },
        "ev_burned_roster": {
            "id": "ev_burned_roster",
            "order": 5,
            "name": "焦黑的旧乐院名册残页",
            "category": "尘封档案",
            "location": "Act 1 尾声 · 审诗天平暗格",
            "icon": "images/items/ev_06.png",
            "summary": "载有「三年前偏殿失火」掩盖记录，背面被划去的词是「第零声部」。",
            "description": "首场审诗圆桌结束时自天平暗格弹出的古老羊皮纸。正面记录着三年前古谱偏殿失火被强行压下的结案批注；纸背却透出五个十三年前幼童姓氏缩写与「第零声部」四字。",
            "usage": "衔接第二幕古谱阁调查与十三年前原罪之火",
        },
        "ev_brass_pin": {
            "id": "ev_brass_pin",
            "order": 6,
            "name": "焦痕黄铜钟栓",
            "category": "机械遗物",
            "location": "Act 2 · 青铜齿轮钟室",
            "icon": "images/items/ev_04.png",
            "summary": "三年前凛于火场拾得，刻有十三年前纪年与「绯樱」家徽。",
            "description": "黑曜凛秘藏三年的古老机械限位钟栓，表面遍布烟熏焦痕。金属内侧铭刻的铸造年份正指向十三年前冬至夜，紧邻其旁的正是乐院赞助家族「绯樱」的家徽。",
            "usage": "串联三年前偏殿失火与十三年前铸钟原罪的关键物证",
        },
        "ev_charred_chronicle": {
            "id": "ev_charred_chronicle",
            "order": 7,
            "name": "《铸钟残录》残卷",
            "category": "禁忌古谱",
            "location": "Act 2 · 古谱档案阁余烬",
            "icon": "images/items/ev_07.png",
            "summary": "璃音冒死护在怀里的禁卷，揭示「以半身记忆封核化吞噬为回声」。",
            "description": "古谱档案阁大火后，雾岛璃音全身焦灰仍死死护在胸口的古院禁录。残页记载着十三年前「声骸铸钟」失控惨案的唯一解法：需有一人以灵魂频率与半数记忆作楔，方能止住主钟吞噬。",
            "usage": "视音联觉辨伪2（戳穿璃音顶罪谎言）；终夜审诗第3轮",
        },
        "ev_hizakura_letter": {
            "id": "ev_hizakura_letter",
            "order": 8,
            "name": "绯樱家蜡封密信",
            "category": "密函信物",
            "location": "Act 2 · 档案阁暗屉",
            "icon": "images/items/ev_08.png",
            "summary": "以恶毒谎言恐吓绯樱奏：「若中止仪式，五人将立刻心停惨死。」",
            "description": "印有绯樱家暗红火漆的家族密信，一角已被火焰燎焦。信中将十三年前的罪孽美化成庇佑，并以此挟迫绯樱奏毁灭档案阁禁页，否则五位少女将因失去钟魂供养而死。",
            "usage": "视音联觉辨伪3（逼出奏的真相）；终夜审诗第1轮",
        },
        "ev_cello_string": {
            "id": "ev_cello_string",
            "order": 9,
            "name": "崩断的染血大提琴A弦",
            "category": "乐器残痕",
            "location": "Act 2 · 暴雨夜大礼拜堂",
            "icon": "images/items/ev_09.png",
            "summary": "沾着绯樱奏指尖鲜血的断弦，弦芯缠着一缕璃音的淡紫发丝。",
            "description": "暴雨夜绯樱奏失控演奏时崩断的羊肠缠银A弦。细看之下，琴弦螺旋缠绕的微隙中卡着一缕属于雾岛璃音的淡紫银色长发——证明纵火之时两人在档案阁有过拉扯。",
            "usage": "视音联觉辨伪3；终夜审诗第1轮（还原奏纵火与璃音顶罪因果）",
        },
        "ev_zero_manuscript": {
            "id": "ev_zero_manuscript",
            "order": 10,
            "name": "「第零声部」指挥手稿",
            "category": "终极真相",
            "location": "Act 2 · 齿轮钟室悬钟暗格",
            "icon": "images/items/ev_10.png",
            "summary": "夹着四岁幼童涂鸦与首席手批：「当你再次看见话语的颜色，莫独自走回钟里。」",
            "description": "解开五枚琉璃悬钟音律后开启的绝密手稿。内页不仅记录了主钟共鸣核心「第零声部」的波形图谱，更夹着克莱因首席留给幼年白鹭栞的含泪嘱托。",
            "usage": "终夜审诗第3轮核心铁证；True End 必备关键物证",
        },
        "ev_copper_cylinder": {
            "id": "ev_copper_cylinder",
            "order": 11,
            "name": "克莱因首席的留声铜筒",
            "category": "声学遗言",
            "location": "Act 2 · 齿轮钟室悬钟暗格",
            "icon": "images/items/ev_05.png",
            "summary": "以凛的怀表齿轮修复播放，录有子时前十分钟首席自封冰棺的绝笔。",
            "description": "刻着「致无声之冬的醒者」的精密声学铜筒。经黑曜凛以怀表发条修复唱针后，清晰传出了玻璃棺低温阀喷涌与纯银音叉震断的瞬间——首席亲手将自己封冻为阻尼核心，为少女们争取了七日生机。",
            "usage": "终夜审诗第2轮（第一重反转铁证）；True End 必备关键物证",
        },
        "ev_silver_ribbon": {
            "id": "ev_silver_ribbon",
            "order": 12,
            "name": "褪色的幼年黑蕾丝发带",
            "category": "羁绊信物",
            "location": "Act 2 · 深夜月下羁绊",
            "icon": "images/items/ev_11.png",
            "summary": "月咏纱夜珍藏十三年的旧物，内侧银线绣着振翅的小白鹭。",
            "description": "边缘带着轻微火烤焦痕的幼年发带。十三年前冬至夜火海中，年幼的纱夜没能拉住的白鹭栞所遗落之物。触及它的瞬间，尘封十三年的炽热记忆与五人并肩的过往骤然苏醒。",
            "usage": "终夜审诗第3轮（唤醒全部童年记忆）；True End 必备情感钥匙",
        },
        "ev_foundry_bell_core": {
            "id": "ev_foundry_bell_core",
            "order": 13,
            "name": "焦黑铸钟胎芯碎片",
            "category": "二周目隐秘",
            "location": "NG+ · 旧铸钟坊废墟",
            "icon": _safe_icon("images/items/ev_13.png", "images/items/ev_02.png"),
            "summary": "十三年前炉心爆炸遗留的含铅琉璃胎芯，内封着半枚未曾燃尽的幼童音叉微粒。",
            "description": "在二周目重返旧铸钟坊废墟时于熔炉底灰中掘出的半晶化胎芯。截面显现出五道相互缠绕的谐波晶脉——证明十三年前苍穹主钟从未真正吞噬成功，而是被五名幼女的共鸣反相锁死了核心。",
            "usage": "二周目追溯「苍穹赤火」完整因果；解锁 True End+ 的重要凭证",
        },
        "ev_mirror_score": {
            "id": "ev_mirror_score",
            "order": 14,
            "name": "镜面逆写绝响总谱",
            "category": "二周目隐秘",
            "location": "NG+ · 镜面回响圣堂",
            "icon": _safe_icon("images/items/ev_14.png", "images/items/ev_03.png"),
            "summary": "左右镜像反写的《七夜绝响谱》隐藏终章，真正奏法是「五重反向消谐」。",
            "description": "藏在水银镜阵深处的真正总谱。若照正面旧谱演奏只会令少女晶化；唯有从镜面反读，方能发现克莱因首席早年暗自标注的五声部消谐公式——彻底击碎主钟而不必让任何人留守。",
            "usage": "二周目核心辨伪 `syn_04_mirror` 击破镜中之栞执念的关键铁证",
        },
        "ev_outer_sea_seal": {
            "id": "ev_outer_sea_seal",
            "order": 15,
            "name": "外海七钟楼调律者封蜡",
            "category": "续篇伏笔",
            "location": "NG+ · 旧铸钟坊铅封铁匣",
            "icon": _safe_icon("images/items/ev_15.png", "images/items/ev_08.png"),
            "summary": "印有七座环海钟楼纹章的银蓝火漆，致信「第零声部的唤醒者」。",
            "description": "克莱因首席封印在铸钟坊密匣中的远洋来信残件。信封火漆刻着七座散落外海群岛的姊妹钟楼纹章，落款写着：「圣塞西莉亚只是第七座共鸣锚点——若第一声钟碎裂，外海的余响必将在来年冬季苏醒。」",
            "usage": "二周目 True End+ 终极线索；开启 Episode II《外海七钟楼篇》的序章钥匙",
        },
    }

    CHARACTER_ORDER = ["shiori", "saya", "rin", "rion", "kanade"]

    CHARACTER_PROFILES = {
        "shiori": {
            "id": "shiori",
            "name": "白鹭 栞",
            "en_name": "Shiori Shirasagi",
            "age": "17 岁",
            "role": "指挥 / 音叉调律者 / 隐藏「第零声部」",
            "instrument": "纯银音叉 · 指挥棒",
            "color": "#B8E0F6",
            "res_var": None,
            "voice_wave": "澄净琉璃冰蓝（440Hz 清冽泛音・随视音症开启折射棱镜波）",
            "motif": "银质音叉、菱形冰晶瞳光、振翅的白鹭",
            "sprite": "shiori neutral",
            "bio": "拥有「视音症」的银发少女，习惯以冷静理性与旁人保持半步距离。唯有她能看见空气中话语流动的颜色与谎言的锯齿。在追寻第十三声裂音的过程中，她逐渐意识到那双能洞穿声音的眼睛，正是自己留在主钟里的半身在遥遥呼唤。",
            "bond_fragments": [
                (2, "碎响之初", "「声音第一次变成颜色那天，我以为那是上天赐予孤独者的惩罚。现在却明白，那是某个人替我守望黑夜的方式。」"),
                (6, "音叉的重量", "「纱夜祈祷时发梢的微颤、凛调整怀表时的嘴硬、璃音合上旧书的叹息、奏拨响琴弦的热度……原来我都早已刻进心拍里。」"),
                (10, "第零声部的觉悟", "「十三年前我为了留下她们而松开了半个自己；这一次，我要用完整的双手握紧她们，把那座冰冷的钟楼震成漫天破晓。」"),
            ],
        },
        "saya": {
            "id": "saya",
            "name": "月咏 纱夜",
            "en_name": "Saya Tsukuyomi",
            "age": "18 岁",
            "role": "圣歌队首席 · 女高音",
            "instrument": "无伴奏圣咏 · 女高音",
            "color": "#E05A78",
            "res_var": "res_saya",
            "voice_wave": "暗绯天鹅绒长波（虔诚圣洁，隐藏自毁悔恨时转为急促锯齿）",
            "motif": "暗红蔷薇、蜂蜡烛泪、左腕黑蕾丝护腕",
            "sprite": "saya neutral",
            "bio": "犹如月下静默祈祷修女般的圣歌队首席。温柔包容却将十三年前“没能拉住小栞的手”与三年前护不住璃音的悔恨化作漫长赎罪，宁可独自背负偷谱罪名也不愿任何同伴受伤。",
            "bond_fragments": [
                (1, "烛台前的祈愿", "「若上苍非要从圣塞西莉亚取走一份声音才能平息雪雾，那就只取走我的嗓音吧——她们还要去更远的地方歌唱。」"),
                (3, "左腕的烙印", "「黑蕾丝下的烫伤一直在提醒我，犹豫半秒就会失去重要的人。所以这一次，我抢在所有人前面推开了密室的门。」"),
                (5, "不再放开的手", "「栞，你还记得银线白鹭的发带吗？十三年前火海里我松开了手，今夜就算与整座钟楼为敌，我也绝对不会再放开。」"),
            ],
        },
        "rin": {
            "id": "rin",
            "name": "黑曜 凛",
            "en_name": "Rin Kokuyou",
            "age": "17 岁",
            "role": "机械钟表匠 · 管风琴师",
            "instrument": "大礼拜堂管风琴 · 黄铜怀表",
            "color": "#E6B86A",
            "res_var": "res_rin",
            "voice_wave": "精准琥珀金线（节拍严丝合缝，动摇耳红时高频微颤）",
            "motif": "青铜齿轮、0.3mm制图钢笔、黄铜怀表",
            "sprite": "rin neutral",
            "bio": "口冷心热的理性派机械天才。厌恶神棍式的宿命论，三年前从灰烬里捡到焦痕黄铜钟栓后，便用三年深夜独自测绘了整座钟楼的齿轮传力，甚至在第一夜偷改乐谱拍号试图错开主钟共振。",
            "bond_fragments": [
                (1, "机械的诚实", "「齿轮不会撒谎，阻尼也不会凭空消失。可一遇到你们四个毫无逻辑的家伙，我的计算总会多出一拍多余的杂音。」"),
                (3, "三年的测绘", "「每次打开怀表听到滴答声，我都会想起三年前档案阁焦黑的木梁……只要能把共振系数算准，就不会再有任何东西烧成灰。」"),
                (5, "别扭的守望", "「听好了白鹭栞，我可不是为了感动谁才把齿轮图背下来的——我只是单纯讨厌零件残缺的乐团。明天不准一个人冲在前面！」"),
            ],
        },
        "rion": {
            "id": "rion",
            "name": "雾岛 璃音",
            "en_name": "Rion Kirishima",
            "age": "16 岁",
            "role": "古谱档案管理员 · 竖琴手",
            "instrument": "古典踏板竖琴",
            "color": "#C9A6F2",
            "res_var": "res_rion",
            "voice_wave": "薰衣草银月微涟（轻缓如诗，违心顶罪时爆发凄美银白泣音）",
            "motif": "银色新月发夹、羊皮残卷、竖琴余韵",
            "sprite": "rion neutral",
            "bio": "宛如随时会融化在雪雾中的幽静少女，却比任何人都更早看清十三年前《铸钟残录》的残酷真相。她宁可浑身烟灰顶下纵火罪名，也不愿让奏背负骂名，更不愿栞想起自己被铸入钟楼的命运。",
            "bond_fragments": [
                (1, "旧纸页的叹息", "「读懂古谱的人往往最先失去天真。当我从禁柜里翻出那几个幼年姓名时，外面的雪已经落满了整座海崖。」"),
                (3, "灰烬中的谎言", "「如果做一个被大家讨厌的纵火犯，就能换来大家活到天亮……对我来说，这笔交易已经足够温柔了。」"),
                (5, "半个梦的约定", "「白鹭同学，十三年前你在钟声里留了半个梦。等明天的太阳照破雪雾，能把剩下的半个梦，分给璃音一点吗？」"),
            ],
        },
        "kanade": {
            "id": "kanade",
            "name": "绯樱 奏",
            "en_name": "Kanade Hizakura",
            "age": "18 岁",
            "role": "大提琴首席",
            "instrument": "红木大提琴",
            "color": "#FF7A8A",
            "res_var": "res_kanade",
            "voice_wave": "炽热绯樱暖流（明朗高扬，愧疚崩溃时炸裂为灼红崩弦震波）",
            "motif": "黑丝绒蝶结、大提琴断弦、融雪的烛火",
            "sprite": "kanade neutral",
            "bio": "像冬夜壁炉般明媚温暖的大提琴手，总是第一时间用玩笑和热茶融化剑拔弩张的气氛。然而作为「绯樱家」后裔，她在得知家族原罪与恶毒密信胁迫后险些独自崩溃，直到同伴的拥抱重新点燃她的琴音。",
            "bond_fragments": [
                (1, "笑脸下的余温", "「总得有人先把冷掉的空气炒热嘛！只要大提琴的低音还稳稳托在下面，纱夜学姐和凛就不会吵起来啦。」"),
                (3, "血债与密信", "「拆开绯樱家火漆的那晚，我第一次恨透了自己的姓氏……可我更害怕只要停下仪式，明天就会失去你们。」"),
                (5, "重续的新弦", "「缠上绷带也能拉琴！明天我会用全新的A弦，把所有想让小栞哭泣的钟声全都轰得粉碎！」"),
            ],
        },
    }

    ############################################################################
    ## 4. 自由点触搜证场景配置（支持 5 大哥特探索场景）
    ############################################################################

    INVESTIGATION_SCENES = {
        "inv_act1_vault": {
            "title": "地下共鸣密室 · 冰封玻璃棺",
            "bg": "bg_glass_coffin_vault",
            "overlay": "gold_dust_overlay",
            "bgm": "bgm_investigation",
            "subtitle": "克莱因首席封冻于透明玻璃棺内，胸口插着断折的纯银基准音叉。",
            "hotspots": [
                {
                    "id": "vault_coffin",
                    "name": "冰封玻璃棺与断折音叉",
                    "pos": (960, 560),
                    "required": True,
                    "evidence": "ev_broken_fork",
                    "bond": ("rin", 1),
                    "lines": [
                        ("shiori", "thinking", "厚重的晶霜覆满棺盖，纯银音叉恰巧断在共鸣腔正上方……"),
                        ("rin", "serious", "别用看凶案的眼神下结论。看断面——没有任何砍削形变，是金属晶格由内向外瞬间崩断的！"),
                        ("shiori", "surprised", "由内向外共振崩裂……？能在一瞬震断纯银基准音叉的声压，究竟从何而来？"),
                    ],
                },
                {
                    "id": "vault_wall",
                    "name": "石壁上的金粉判词",
                    "pos": (420, 380),
                    "required": True,
                    "evidence": "ev_gold_review",
                    "bond": None,
                    "lines": [
                        ("shiori", "awaken", "「五人之中，有一人正在演奏窃来的心跳。」……微粒在我的视野里竟带着淡淡青蓝色震颤。"),
                        ("shiori", "thinking", "金粉沿着极规整的波节线排列成克拉尼图形。这不是人手涂写，而是超低频声波激荡出的驻波阵！"),
                    ],
                },
                {
                    "id": "vault_valve",
                    "name": "低温共鸣液阀门",
                    "pos": (1490, 540),
                    "required": True,
                    "evidence": None,
                    "bond": ("rin", 1),
                    "lines": [
                        ("rin", "thinking", "这套黄铜低温阀是学院地下管网的总闸——看刻度，阀门是在子时前十分钟由内部手动扳到底的。"),
                        ("shiori", "thinking", "由内部手动开启……也就是说，封死密室温度的人当时就站在玻璃棺旁。"),
                    ],
                },
                {
                    "id": "vault_steps",
                    "name": "石阶边缘的冰尘足迹",
                    "pos": (260, 770),
                    "required": False,
                    "evidence": None,
                    "bond": ("saya", 1),
                    "lines": [
                        ("shiori", "thinking", "门廊石阶上散落着些许融化的雪水与几瓣零落的暗红蔷薇花瓣碎片……"),
                        ("saya", "guilty", "……请不要离冰雾太近，白鹭同学。这里的寒气很伤喉咙。"),
                    ],
                },
            ],
        },
        "inv_act1_chapel": {
            "title": "琉璃大礼拜堂 · 雪雾微光",
            "bg": "bg_chapel_day",
            "overlay": "snow_overlay",
            "bgm": "bgm_investigation",
            "subtitle": "雪雾微光穿过彩绘玫瑰窗，指挥台上的《七夜绝响谱》静静摊开。",
            "hotspots": [
                {
                    "id": "chapel_podium",
                    "name": "指挥台上的《绝响谱》",
                    "pos": (950, 610),
                    "required": True,
                    "evidence": "ev_wax_score",
                    "bond": None,
                    "lines": [
                        ("shiori", "thinking", "首页沾着几滴凝固的暗红蔷薇蜜蜡……等等，第三小节的拍号竟被改成了 7/8 拍？"),
                        ("shiori", "determined", "凑近看的话，0.3 毫米极细黑色钢笔墨迹恰好压在红蜡边缘上方！说明滴蜡在前，改拍在后！"),
                    ],
                },
                {
                    "id": "chapel_candles",
                    "name": "圣坛暗红蔷薇蜡烛",
                    "pos": (520, 520),
                    "required": True,
                    "evidence": None,
                    "bond": ("saya", 1),
                    "lines": [
                        ("saya", "praying", "圣歌队祈祷用的蜜蜡混有蔷薇干瓣，火光比普通白蜡更柔和，只是……昨夜确实少了一支。"),
                        ("kanade", "worried", "纱夜学姐，你左腕的护腕好像比平时系得更紧了呢，不要紧吗？"),
                    ],
                },
                {
                    "id": "chapel_organ",
                    "name": "大管风琴琴凳与制图笔痕",
                    "pos": (1480, 560),
                    "required": True,
                    "evidence": None,
                    "bond": ("rin", 1),
                    "lines": [
                        ("rin", "annoyed", "看管风琴琴凳干嘛？我只是校准了低音音栓的气压而已，毫无可疑之处。"),
                        ("shiori", "thinking", "（琴凳边缘的谱架抽屉里，整整齐齐码着一整排 0.3mm 黑色机械制图钢笔……）"),
                    ],
                },
                {
                    "id": "chapel_rose_window",
                    "name": "裂出细纹的彩绘玫瑰窗",
                    "pos": (960, 240),
                    "required": False,
                    "evidence": None,
                    "bond": ("rion", 1),
                    "lines": [
                        ("rion", "neutral", "圣塞西莉亚的彩窗并非普通玻璃，而是含铅吹制的共鸣琉璃。主钟一旦失调，整座礼拜堂都会替它颤抖。"),
                    ],
                },
            ],
        },
        "inv_act1_corridor": {
            "title": "琉璃共鸣长廊 · 彩绘玻璃",
            "bg": "bg_corridor_glass",
            "overlay": "snow_overlay",
            "bgm": "bgm_mystery_corridor",
            "subtitle": "连接礼拜堂与中庭的拱形长廊，地上散落着子时震碎的彩窗碎片。",
            "hotspots": [
                {
                    "id": "corridor_shards",
                    "name": "地面彩绘玻璃残片",
                    "pos": (760, 740),
                    "required": True,
                    "evidence": "ev_corridor_glass",
                    "bond": None,
                    "lines": [
                        ("shiori", "surprised", "碎片边缘竟然凝着一层蓝白色的低温霜晶！可长廊昨晚并没有开窗……"),
                        ("rin", "thinking", "这是声学暗管倒灌上来的地下冷雾。证明塔顶主钟、长廊与地下密室原本就是同一具共鸣腔体。"),
                    ],
                },
                {
                    "id": "corridor_pipes",
                    "name": "穹顶黄铜共鸣导声管",
                    "pos": (980, 230),
                    "required": True,
                    "evidence": None,
                    "bond": ("rin", 1),
                    "lines": [
                        ("shiori", "thinking", "抬头看去，穹顶两侧延伸着精密的黄铜声管，将主钟的余波精确引导向礼拜堂与地下。"),
                    ],
                },
                {
                    "id": "corridor_courtyard_door",
                    "name": "通往中庭的雪雾铁门",
                    "pos": (1530, 500),
                    "required": True,
                    "evidence": None,
                    "bond": ("saya", 1),
                    "lines": [
                        ("shiori", "neutral", "门轴上的雪被人近期推开过，门外隐约还能听见微弱的圣咏低吟……"),
                    ],
                },
                {
                    "id": "corridor_plaque",
                    "name": "十三年前的旧铜铭牌",
                    "pos": (330, 480),
                    "required": False,
                    "evidence": None,
                    "bond": ("rion", 1),
                    "lines": [
                        ("rion", "mysterious_smile", "铭牌上只写着十三年前「迁址重修」，可建筑地基石材明明比那还要古老得多呢。"),
                    ],
                },
            ],
        },
        "inv_act2_archive": {
            "title": "古谱档案阁 · 余烬与焚毁现场",
            "bg": "bg_archive_fire",
            "overlay": "shard_float_overlay",
            "bgm": "bgm_investigation",
            "subtitle": "火舌熄灭后的圆形档案阁弥漫着焦烟，螺旋书架倾颓在灰烬之中。",
            "hotspots": [
                {
                    "id": "archive_chronicle",
                    "name": "璃音死死护住的焦黑古卷",
                    "pos": (840, 690),
                    "required": True,
                    "evidence": "ev_charred_chronicle",
                    "bond": ("rion", 1),
                    "lines": [
                        ("shiori", "sad", "《铸钟残录》……封皮虽被烤得卷曲，内页最关键的「声骸铸钟」记述却完好无损。"),
                        ("shiori", "determined", "璃音冒死把这本书抱在怀里抢出来，怎么可能是放火焚毁档案阁的元凶？"),
                    ],
                },
                {
                    "id": "archive_drawer",
                    "name": "倾倒的黄铜暗屉与密信",
                    "pos": (1390, 620),
                    "required": True,
                    "evidence": "ev_hizakura_letter",
                    "bond": None,
                    "lines": [
                        ("shiori", "surprised", "暗屉夹层里滑出一封火漆破损的信件……火漆上印着「绯樱」双瓣家徽！"),
                        ("shiori", "thinking", "信纸上残存着「十三年前秘辛不可外泄，中断仪式五人皆死」的胁迫字句——难道奏她……！"),
                    ],
                },
                {
                    "id": "archive_ashes",
                    "name": "书架底座的扑火痕与手套灰",
                    "pos": (470, 560),
                    "required": True,
                    "evidence": None,
                    "bond": ("rion", 1),
                    "lines": [
                        ("rin", "serious", "起火点在东侧底层禁柜。空气里只有松节油和旧纸焦味，没有任何人故意大面积泼洒灯油的残迹。"),
                    ],
                },
                {
                    "id": "archive_pages",
                    "name": "散落的烫金手稿碎片",
                    "pos": (1560, 780),
                    "required": False,
                    "evidence": None,
                    "bond": ("kanade", 1),
                    "lines": [
                        ("shiori", "sad", "灰烬边上还有几片撕裂的练琴日程纸，角落写着奏惯用的加油涂鸦……"),
                    ],
                },
            ],
        },
        "inv_act2_clockwork": {
            "title": "青铜齿轮钟室 · 悬吊琉璃钟",
            "bg": "bg_clockwork_room",
            "overlay": "gold_dust_overlay",
            "bgm": "bgm_investigation",
            "subtitle": "巨型青铜齿轮彼此咬合，五枚色泽各异的琉璃悬钟悬吊于半空。",
            "hotspots": [
                {
                    "id": "clock_pin",
                    "name": "齿轮咬合处取出的钟栓",
                    "pos": (420, 620),
                    "required": True,
                    "evidence": "ev_brass_pin",
                    "bond": ("rin", 1),
                    "lines": [
                        ("rin", "vulnerable", "这就是三年前我在旧偏殿灰烬里捡到的焦痕黄铜钟栓。上面刻着十三年前的年份，和绯樱家徽。"),
                        ("rin", "serious", "三年前我就知道有人想烧掉过去，所以这三年里，我把这里的每一颗齿轮齿数都记进了脑子里。"),
                    ],
                },
                {
                    "id": "clock_tablet",
                    "name": "《五钟谐振铭》青铜石碑",
                    "pos": (1490, 560),
                    "required": True,
                    "evidence": None,
                    "bond": None,
                    "lines": [
                        ("shiori", "thinking", "碑文刻着五枚悬钟的敲击秘诀：「先以赤樱镇深海之底，再召苍霜定无声之核；薰月悬于苍霜与琥珀之隙，绯蔷终归最高处的星穹。」"),
                    ],
                },
                {
                    "id": "clock_bells",
                    "name": "悬吊半空的五枚琉璃钟",
                    "pos": (960, 290),
                    "required": True,
                    "evidence": None,
                    "bond": None,
                    "lines": [
                        ("shiori", "awaken", "苍霜、绯蔷、琥珀、薰月、赤樱……每枚钟身都流淌着与我们五人声线完全一致的光晕。"),
                    ],
                },
                {
                    "id": "clock_stairs",
                    "name": "通往顶层主钟的铁梯",
                    "pos": (230, 420),
                    "required": False,
                    "evidence": None,
                    "bond": ("rin", 1),
                    "lines": [
                        ("rin", "neutral", "再往上就是苍穹琉璃主钟的露天塔顶。要想解开这里的密匣，得先完成五钟调律。"),
                    ],
                },
            ],
        },
        "inv_ngp_foundry": {
            "title": "旧铸钟坊废墟 · 十三年前焦痕炉心",
            "bg": "bg_bell_foundry_ruin",
            "overlay": "shard_float_overlay",
            "bgm": "bgm_mystery_corridor",
            "subtitle": "被学院彻底封锁十三年的原罪之地，熔炉残骸中仍回荡着极微弱的幼年脉冲。",
            "hotspots": [
                {
                    "id": "foundry_crucible",
                    "name": "坍塌的青铜熔钟炉心",
                    "pos": (950, 610),
                    "required": True,
                    "evidence": "ev_foundry_bell_core",
                    "bond": ("rin", 1),
                    "lines": [
                        ("shiori", "awaken", "在冷透的青铜灰渣最深处……竟有一块亮着冰蓝色流光的琉璃胎芯。"),
                        ("rin", "serious", "看晶体内部的五重螺旋纹——十三年前这里不是单向吞噬，而是五个孩子的共鸣同时锁死了熔炉！"),
                    ],
                },
                {
                    "id": "foundry_seal_box",
                    "name": "嵌在石柱暗格中的铅封铁匣",
                    "pos": (1480, 560),
                    "required": True,
                    "evidence": "ev_outer_sea_seal",
                    "bond": ("saya", 1),
                    "lines": [
                        ("saya", "surprised", "这个印记……我在克莱因首席书房的航海图角落见过一次。七座沿着外海群岛分布的钟楼……"),
                        ("shiori", "thinking", "「外海七钟楼调律者封蜡」……原来圣塞西莉亚的苍穹主钟，甚至不是这世上唯一的一口琉璃钟？"),
                    ],
                },
                {
                    "id": "foundry_steps",
                    "name": "刻有五个幼童名字缩写的石阶",
                    "pos": (430, 660),
                    "required": True,
                    "evidence": None,
                    "bond": ("rion", 1),
                    "lines": [
                        ("rion", "crying", "那是四岁的白鹭同学在开炉前，用发卡偷偷在石缝里划下的五个记号……原来哪怕在最害怕的时候，你也在想着帮大家记住名字。"),
                    ],
                },
                {
                    "id": "foundry_skylight",
                    "name": "通往海崖雪雾的残破高窗",
                    "pos": (960, 240),
                    "required": False,
                    "evidence": None,
                    "bond": ("kanade", 1),
                    "lines": [
                        ("kanade", "gentle", "风从海面上吹进来的时候，这里已经闻不到烟熏味了。等这一切彻底结束，我们一起回港口看真正的日出吧！"),
                    ],
                },
            ],
        },
        "inv_ngp_mirror": {
            "title": "镜面回响圣堂 · 第零声部镜阵",
            "bg": "bg_mirror_sanctum",
            "overlay": "gold_dust_overlay",
            "bgm": "bgm_synesthesia",
            "subtitle": "立于主钟核心背后的水银镜面圣堂，每一面镜中都映出十三年前未曾消散的回声。",
            "hotspots": [
                {
                    "id": "mirror_lectern",
                    "name": "水银镜阵中央的倒置谱架",
                    "pos": (960, 580),
                    "required": True,
                    "evidence": "ev_mirror_score",
                    "bond": None,
                    "lines": [
                        ("shiori", "surprised", "谱架上的乐谱是完全左右反写的……可透过背后的水银镜去看，竟是一份截然不同的《五重反向消谐总谱》！"),
                        ("shiori", "determined", "原来克莱因首席早就推演出了「既打碎主钟，又无需任何人化作守钟人」的真正终章！"),
                    ],
                },
                {
                    "id": "mirror_inscription",
                    "name": "镌刻「第七声钟鸣」的银镜框",
                    "pos": (420, 390),
                    "required": True,
                    "evidence": None,
                    "bond": ("saya", 1),
                    "lines": [
                        ("shiori", "thinking", "镜框底部用拉丁小字刻着：『七钟同脉，海崖为第一响；破晓之后，尚余六声沉眠雾海。』"),
                    ],
                },
                {
                    "id": "mirror_mercury_pool",
                    "name": "倒映幼年记忆的静止水银池",
                    "pos": (1490, 660),
                    "required": True,
                    "evidence": None,
                    "bond": ("rion", 1),
                    "lines": [
                        ("shiori", "holding_fork", "当我把银音叉轻触水银面，镜影里走出了另一个自己——她的眼神不再只有冰冷，而是藏着十三年不敢诉说的孤独。"),
                    ],
                },
                {
                    "id": "mirror_star_dome",
                    "name": "折射双月星象的琉璃镜顶",
                    "pos": (960, 230),
                    "required": False,
                    "evidence": None,
                    "bond": ("rin", 1),
                    "lines": [
                        ("rin", "thinking", "整座水银镜阵其实是一个声学反射聚焦器——把五道人声折射向苍穹主钟正中心的唯一节点。"),
                    ],
                },
            ],
        },
    }

    ############################################################################
    ## 5. 视音联觉声波辨伪数据库（3 场完整脚本）
    ############################################################################

    SYNESTHESIA_CASES = {
        "syn_01_saya": {
            "id": "syn_01_saya",
            "title": "第一重伪音 · 月咏纱夜",
            "bg": "bg_courtyard_snow",
            "target_id": "saya",
            "target_name": "月咏 纱夜",
            "sprite_calm": "saya neutral",
            "sprite_shaken": "saya guilty",
            "lie_idx": 2,
            "valid_evidence": ["ev_wax_score"],
            "hint_wrong_wave": "这句证词的声波起伏自然，没有高频裂纹震颤。再仔细观察四句波形中最尖锐扭曲的那一条。",
            "hint_wrong_ev": "仅凭这件物证无法否定她的不在场宣称——想想在礼拜堂指挥台上发现的【暗红蔷薇蜡迹与乐谱】。",
            "statements": [
                {
                    "text": "「子时之前，我确实依照惯例在礼拜堂为七日合奏点燃了暗红蔷薇祈祷蜡烛。」",
                    "color_label": "澄净冰蓝・平滑正弦波",
                    "color_hex": "#7FD8E8",
                    "mode": "calm",
                    "freq": 1.4,
                    "amp": 0.42,
                    "jitter": 0.02,
                    "insight": "波峰圆润平稳，没有半点杂音。她确实在礼拜堂点过祈祷蜡烛。",
                },
                {
                    "text": "「克莱因首席缺席彩排时，我心中隐隐觉得不安，于是独自留下来整理圣咏声部。」",
                    "color_label": "柔和浅金・微幅缓波",
                    "color_hex": "#E6C87A",
                    "mode": "calm",
                    "freq": 1.8,
                    "amp": 0.48,
                    "jitter": 0.05,
                    "insight": "暖金色带着轻微叹息般的起伏，那份担忧是发自肺腑的。",
                },
                {
                    "text": "「在第十三声钟鸣响起之前，我从未踏出过礼拜堂半步，更没有碰过首席的乐谱。」",
                    "color_label": "暗绯锯齿裂音・高频剧烈震颤",
                    "color_hex": "#E8385C",
                    "mode": "lie_jagged",
                    "freq": 5.6,
                    "amp": 0.92,
                    "jitter": 0.85,
                    "insight": "好刺眼的暗绯锯齿！波形在「从未碰过乐谱」那半句剧烈崩裂！",
                },
                {
                    "text": "「如果主钟降下灾厄，身为圣歌队首席的我理应承担祈祷不诚之责。」",
                    "color_label": "沉郁深紫・低沉长波",
                    "color_hex": "#9F7CE0",
                    "mode": "tremor",
                    "freq": 1.0,
                    "amp": 0.55,
                    "jitter": 0.10,
                    "insight": "沉重却无锯齿，她是真心想一个人把所有罪名扛在肩上。",
                },
            ],
            "success_lines": [
                ("shiori", "determined", "纱夜学姐，你的声音撕裂成暗绯色了——你不仅离开过礼拜堂，而且亲手碰过首席的《七夜绝响谱》！"),
                ("shiori", "determined", "指挥台乐谱扉页上滴落的，正是圣歌队专用的暗红蔷薇蜜蜡！而且你袖口上还沾着一星未融的地下密室冰尘！"),
                ("saya", "surprised", "……！连融化前那一瞬的蜡迹，都没能瞒过你的眼睛吗，栞……"),
                ("saya", "guilty", "如果背负污名能让今夜的钟声停下，我宁愿成为大家眼中的罪人。"),
            ],
        },
        "syn_02_rion": {
            "id": "syn_02_rion",
            "title": "第二重伪音 · 雾岛璃音",
            "bg": "bg_archive_fire",
            "target_id": "rion",
            "target_name": "雾岛 璃音",
            "sprite_calm": "rion resolved",
            "sprite_shaken": "rion crying",
            "lie_idx": 1,
            "valid_evidence": ["ev_charred_chronicle"],
            "hint_wrong_wave": "这句虽然凄婉微颤，却没有违心顶罪时的银白尖刺裂波。请继续对比第二句的异常振颤！",
            "hint_wrong_ev": "想要揭穿「她想烧毁一切」的谎言，只要指出她在火海中拼命护在胸口的东西是什么就够了！",
            "statements": [
                {
                    "text": "「这间档案阁收藏着乐院几百年来所有见不得光的禁忌乐史，包括十三年前的那一页。」",
                    "color_label": "澄净冰蓝・稳定清波",
                    "color_hex": "#7FD8E8",
                    "mode": "calm",
                    "freq": 1.5,
                    "amp": 0.40,
                    "jitter": 0.03,
                    "insight": "平直澄澈的冰蓝色。档案阁中确实藏着十三年前被抹去的秘史。",
                },
                {
                    "text": "「是我亲手泼了灯油点着书架！我痛恨这里的一切，我想把所有罪孽连同大家一起烧成灰烬！」",
                    "color_label": "银白泣音裂波・极度违心剧烈锯齿",
                    "color_hex": "#EAF6FF",
                    "mode": "lie_weeping",
                    "freq": 6.4,
                    "amp": 0.96,
                    "jitter": 0.92,
                    "insight": "右眼阵阵刺痛……没有半点恶意的深红，只有令人心碎的银白泣音在疯狂撕扯！她在替别人顶罪！",
                },
                {
                    "text": "「只要我承认自己是判词里的人，审诗圆桌就会在明天结束，大家就不必再互相怀疑。」",
                    "color_label": "哀婉薰衣草紫・低垂长波",
                    "color_hex": "#C9A6F2",
                    "mode": "tremor",
                    "freq": 1.2,
                    "amp": 0.50,
                    "jitter": 0.12,
                    "insight": "悲伤却无比坦诚……她甘愿把自己当作替罪羊献给圆桌。",
                },
                {
                    "text": "「白鹭同学，请不要再用那种眼神看着我了……知道得越多，就越痛苦。」",
                    "color_label": "颤抖淡蓝・脆弱微澜",
                    "color_hex": "#9CC8F0",
                    "mode": "tremor",
                    "freq": 1.6,
                    "amp": 0.44,
                    "jitter": 0.15,
                    "insight": "细弱的微颤里藏着对我的担忧——她究竟在害怕我想起什么？",
                },
            ],
            "success_lines": [
                ("shiori", "determined", "你在撒谎，璃音！你的声音里没有半分恨意，反而在一寸一寸地替自己流泪！"),
                ("shiori", "determined", "如果真想把乐史烧成灰烬，你又怎么会不顾一切冲进浓烟，用身体死死护住这本最核心的《铸钟残录》？！"),
                ("rion", "surprised", "白鹭同学……连银白色的违心泣音，你都看得如此分明么……"),
                ("rion", "crying", "求你……别再往深处听了。有些记忆一旦敲响，碎掉的会是你自己……"),
            ],
        },
        "syn_03_kanade": {
            "id": "syn_03_kanade",
            "title": "第三重伪音 · 绯樱奏",
            "bg": "bg_chapel_night",
            "target_id": "kanade",
            "target_name": "绯樱 奏",
            "sprite_calm": "kanade worried",
            "sprite_shaken": "kanade broken_crying",
            "lie_idx": 3,
            "valid_evidence": ["ev_cello_string", "ev_hizakura_letter"],
            "hint_wrong_wave": "前面几句虽然满是强撑与压抑，但真正炸裂出灼红断弦波形的，是她在极力撇清自己与东翼走廊关系的最后一句！",
            "hint_wrong_ev": "还差一点！出示在暴雨夜捡到的【染血大提琴A弦】或火场残余的【绯樱家蜡封密信】都能击溃她的伪装。",
            "statements": [
                {
                    "text": "「我只是觉得这雨下得太吵了，想用大提琴把外面的雷声盖过去而已，真的没事啦！」",
                    "color_label": "强撑暖橙・微颤急波",
                    "color_hex": "#F0A060",
                    "mode": "tremor",
                    "freq": 2.0,
                    "amp": 0.52,
                    "jitter": 0.14,
                    "insight": "虽然在故作坚强地掩饰崩溃，但这并不是核心的谎言。",
                },
                {
                    "text": "「璃音怎么可能是纵火犯嘛！她连蜡烛灯芯剪太长都会害怕烫到手啊！」",
                    "color_label": "澄澈翠绿・炽热真波",
                    "color_hex": "#62D8A0",
                    "mode": "calm",
                    "freq": 1.9,
                    "amp": 0.62,
                    "jitter": 0.04,
                    "insight": "耀眼又滚烫的翠绿真音。她是真心把璃音和我们视作最想守护的同伴。",
                },
                {
                    "text": "「绯樱家只是乐院的普通资助人，我从小就只是喜欢拉琴才考进来的……」",
                    "color_label": "灰暗微颤・压抑沉波",
                    "color_hex": "#A890A0",
                    "mode": "tremor",
                    "freq": 1.3,
                    "amp": 0.46,
                    "jitter": 0.18,
                    "insight": "晦暗而痛苦的自我欺骗，她不敢承认家族加诸在她身上的沉重枷锁。",
                },
                {
                    "text": "「我发誓，档案阁着火的时候我一直在琴房练琴，连东翼那条走廊都没靠近过半步！」",
                    "color_label": "灼红崩裂波・如断弦炸裂的高频刺痛",
                    "color_hex": "#FF3B50",
                    "mode": "lie_shatter",
                    "freq": 7.0,
                    "amp": 0.98,
                    "jitter": 0.95,
                    "insight": "整片空气仿佛随着这句话炸裂成灼红色锯齿！她在隐瞒自己当时就在档案阁现场！",
                },
            ],
            "success_lines": [
                ("shiori", "sad", "别再逞强了，奏……你的声音已经像你手里的琴弦一样彻底崩断了。"),
                ("shiori", "determined", "在档案阁暗屉里留下的绯樱家密信，还有这根缠着璃音淡紫发丝的染血大提琴弦——当时冲进档案阁火场拉扯的人，就是你吧！"),
                ("kanade", "broken_crying", "呜……对不起、对不起小栞！！信上说只要我不烧掉那些古谱、只要仪式中断，我们五个人就会当场停止心跳……"),
                ("shiori", "sad", "（我紧紧抱住颤抖不止的她）家族的罪孽从来不属于你，奏。今后由我们五个人一起扛下来。"),
            ],
        },
        "syn_04_mirror": {
            "id": "syn_04_mirror",
            "title": "第四重伪音（二周目核心） · 镜中之栞",
            "bg": "bg_mirror_sanctum",
            "target_id": "mirror_shiori",
            "target_name": "镜中之栞",
            "sprite_calm": "shiori cold_glare",
            "sprite_shaken": "shiori crying",
            "lie_idx": 2,
            "valid_evidence": ["ev_mirror_score", "ev_silver_ribbon"],
            "hint_wrong_wave": "前两句与第四句虽然冰冷锋利，却都是十三年前的真实回忆；真正被她用执念强行筑成谎言的，是第三句「注定只能由你一个人独自偿还」！",
            "hint_wrong_ev": "击破镜中之栞自我孤立谎言的钥匙，是镜阵中发现的【镜面逆写绝响总谱】或见证五人童年羁绊的【褪色的幼年黑蕾丝发带】！",
            "statements": [
                {
                    "text": "「十三年前冬至夜火海之中，是四岁的你主动握住银音叉，把半身灵魂铸进了主钟。」",
                    "color_label": "冷冽霜蓝・冰晶直波",
                    "color_hex": "#9CE4FF",
                    "mode": "calm",
                    "freq": 1.6,
                    "amp": 0.44,
                    "jitter": 0.03,
                    "insight": "没有丝毫动摇的冰蓝色——那是十三年前不可更改的事实。",
                },
                {
                    "text": "「每一次你看见他人话语的颜色与裂纹，本质上都是我在主钟核心深处替你发出共振。」",
                    "color_label": "幽蓝回响・双频干涉波",
                    "color_hex": "#7FD8E8",
                    "mode": "tremor",
                    "freq": 2.1,
                    "amp": 0.50,
                    "jitter": 0.08,
                    "insight": "视音症的真正由来……她确实陪伴着我度过了十三个孤单的冬天。",
                },
                {
                    "text": "「所以这笔借来的心跳之债，无论经过多少次轮回，都注定只能由你一个人独自留在钟里偿还！」",
                    "color_label": "银蓝高频裂音・孤立执念剧烈震颤",
                    "color_hex": "#EAF6FF",
                    "mode": "lie_weeping",
                    "freq": 7.4,
                    "amp": 0.98,
                    "jitter": 0.96,
                    "insight": "强烈的银蓝锯齿撕开了整个镜阵！她在撒谎——她明明比谁都渴望走出镜子、回到大家身边，却害怕同伴再受一点伤！",
                },
                {
                    "text": "「我只是……不想再看到她们四个人在你面前倒下第二次而已。」",
                    "color_label": "微颤浅蓝・隐忍泪音",
                    "color_hex": "#B8E0F6",
                    "mode": "tremor",
                    "freq": 1.3,
                    "amp": 0.40,
                    "jitter": 0.16,
                    "insight": "这才是她所有强硬伪装背后，最柔软、最令人心疼的真心。",
                },
            ],
            "success_lines": [
                ("shiori", "holding_fork", "别再骗自己了——也别再骗我了，另一个我。"),
                ("shiori", "determined", "你看这份【镜面逆写绝响总谱】，还有这条她们从未丢弃的【褪色的幼年黑蕾丝发带】！克莱因首席早已证明过五声部反向消谐可以彻底解放主钟——我们一个都不需要留守！"),
                ("shiori", "crying", "镜面那端的少女终于松开了冰冷的指尖，隔着水银镜波轻轻抱住我，泣不成声地低语：『这一次……终于不再是只有我们两个人的冬天了。』"),
            ],
        },
    }

    ############################################################################
    ## 6. 审诗圆桌质证矩阵（2 场共 7 轮完整交互）
    ############################################################################

    TRIAL_ROUNDS = {
        "trial_act1": {
            "id": "trial_act1",
            "title": "第一场审诗圆桌 · 《被玷污的绝响谱与密室疑云》",
            "bgm": "bgm_trial_debate",
            "rounds": [
                {
                    "round_title": "第 1 轮 · 破除「纱夜涂改乐谱」定论",
                    "speaker": "rin",
                    "speaker_name": "黑曜 凛",
                    "sprite_expr": "serious",
                    "prompt": "找出黑曜凛推论中的时间顺序破绽，以音骸物证反驳！",
                    "weak_idx": 2,
                    "valid_evidence": ["ev_wax_score"],
                    "allow_suspect_pick": [],
                    "objection_title": "此音失调！黑墨压在红蜡之上！",
                    "hint": "重点看凛断言「滴蜡与涂改乐谱属于同一个人」的证词——仔细回想《绝响谱》扉页墨迹与红蜡的上下叠压关系。",
                    "statements": [
                        {
                            "text": "「昨夜子时前后，只有月咏纱夜离开过中庭并携带有圣歌队的暗红蔷薇蜜蜡。」",
                            "keyword": "携带暗红蔷薇蜜蜡",
                            "press_lines": [
                                ("shiori", "thinking", "凛，这只能说明纱夜学姐昨晚去过指挥台附近吧？"),
                                ("rin", "smirk", "哼，光有蜡迹当然还不够——接着听第三句，那才是决定性的物理证据。"),
                            ],
                        },
                        {
                            "text": "「今天清晨我们在大礼拜堂指挥台上，同时发现了蜡迹和被人为涂改的《绝响谱》。」",
                            "keyword": "同时发现蜡迹与涂改",
                            "press_lines": [
                                ("saya", "guilty", "……那确实是我常点的蜡烛，我无话可辩。"),
                                ("shiori", "determined", "等一下——「同时发现」并不代表这两件事是在同一时间发生的！"),
                            ],
                        },
                        {
                            "text": "「既然蜡油和改拍的笔迹都在同一页纸上，偷改乐谱破坏合奏的元凶必然就是月咏纱夜！」",
                            "keyword": "蜡油和改拍都在同一页",
                            "press_lines": [
                                ("rin", "serious", "怎么，难道同一个页面上还会先后溜进来两个做贼的人不成？拿出物证来推翻时间线啊！"),
                            ],
                        },
                    ],
                    "success_lines": [
                        ("shiori", "determined", "恰恰相反，凛！只要观察这页【沾染红蜡的《绝响谱》扉页】，就能发现决定性的先后关系！"),
                        ("shiori", "determined", "看第三小节边缘——极细的黑墨笔迹严丝合缝地【压在已经彻底凝固的暗红蜡滴上方】！"),
                        ("saya", "surprised", "墨迹压在蜡油上面……？！"),
                        ("shiori", "determined", "没错！纱夜学姐滴下红蜡离开后，另有第二个人潜入礼拜堂，将 4/4 拍改成了 7/8 拍！"),
                    ],
                },
                {
                    "round_title": "第 2 轮 · 揪出真正的改谱者",
                    "speaker": "kanade",
                    "speaker_name": "绯樱 奏",
                    "sprite_expr": "worried",
                    "prompt": "结合声学贯通原理与制图钢笔特征，揪出真正修改拍号的人！",
                    "weak_idx": 1,
                    "valid_evidence": ["ev_corridor_glass"],
                    "allow_suspect_pick": [
                        {"id": "suspect_rin", "name": "指认嫌犯：黑曜 凛", "desc": "精通机械转速与拍频换算、随身携带 0.3mm 工程钢笔的管风琴师。"},
                    ],
                    "objection_title": "此音失调！只有你能算出 7/8 拍错频！",
                    "hint": "出示长廊拾得的【裂纹彩绘玻璃残片】证明声学管道贯通，或者直接切换到【指认角色】指认携带 0.3mm 制图钢笔并懂声学换算的「黑曜 凛」！",
                    "statements": [
                        {
                            "text": "「可是除了纱夜学姐，谁会在半夜专门潜进大礼拜堂去改动那么细小的拍号呢？」",
                            "keyword": "半夜潜进改动拍号",
                            "press_lines": [
                                ("kanade", "worried", "而且改的不是涂黑整页，而是工工整整地把 4/4 改成 7/8 拍……"),
                            ],
                        },
                        {
                            "text": "「那种像随手写错数字一样的 7/8 拍，大概只是谁恶意破坏演出的恶作剧吧！」",
                            "keyword": "像随手写错的 7/8 拍",
                            "press_lines": [
                                ("shiori", "thinking", "不，7/8 拍绝对不是随手写错——那是经过精密拍频计算、专门用来错开主钟共振频率的节拍！"),
                                ("rin", "surprised", "……！你连这都算出来了？"),
                            ],
                        },
                        {
                            "text": "「况且管风琴和地下的主钟隔着那么多石墙，改个节拍怎么可能影响到大钟呢？」",
                            "keyword": "隔着石墙不可能影响",
                            "press_lines": [
                                ("shiori", "determined", "整座学院的暗布声管其实上下贯通！我有【裂纹彩绘玻璃残片】可以证明这一点！"),
                            ],
                        },
                    ],
                    "success_lines": [
                        ("shiori", "determined", "整座学院本就是一架巨大乐器——长廊震落的【裂纹彩绘玻璃残片】边缘竟凝着地下密室的低温霜晶，正是声学暗管贯通的铁证！"),
                        ("shiori", "determined", "而用 0.3mm 工程钢笔在几分钟内算出 7/8 拍错频、企图以此阻断主钟共振的人——就是你，黑曜凛！"),
                        ("rin", "blush", "啧……真是一点不可爱。没错，是我改的！"),
                        ("rin", "serious", "那又怎样！我只是算出子时主钟共振阈值已经危险到极点，想靠破坏拍频救下所有人而已！"),
                    ],
                },
                {
                    "round_title": "第 3 轮 · 推翻「五人现场谋杀首席」假说",
                    "speaker": "saya",
                    "speaker_name": "月咏 纱夜",
                    "sprite_expr": "sad",
                    "prompt": "以地下密室的声学异常物证，推翻「普通凶杀与人手刻字」的推断！",
                    "weak_idx": 1,
                    "valid_evidence": ["ev_broken_fork", "ev_gold_review"],
                    "allow_suspect_pick": [],
                    "objection_title": "此音失调！那根本不是凶杀现场！",
                    "hint": "地下密室里的【断折的纯银基准音叉】呈内部共振晶裂，【金粉判词拓片】呈克拉尼驻波几何图——出示其中任一物证即可击破！",
                    "statements": [
                        {
                            "text": "「我本想偷走《绝响谱》中止仪式，可我推开密室门时，首席已经倒在冷雾里了。」",
                            "keyword": "推开门时已经倒在冷雾里",
                            "press_lines": [
                                ("rion", "weak", "如果纱夜姐姐和凛姐姐都不是真凶，难道真的有第六个人闯进了密封的学院……？"),
                            ],
                        },
                        {
                            "text": "「难道是某个躲在暗处的凶手趁夜折断了首席的音叉，又在石壁上撒下金粉挑衅我们？」",
                            "keyword": "凶手折断音叉并撒下金粉",
                            "press_lines": [
                                ("shiori", "determined", "请看清楚——折断纯银音叉的断面，和石壁金粉的排列方式，根本就不是人类双手能做到的！"),
                            ],
                        },
                        {
                            "text": "「如果连凶手手法都解释不清，审诗天平就会判定我们所有人共同有罪吧……」",
                            "keyword": "审诗天平判定有罪",
                            "press_lines": [
                                ("shiori", "determined", "天平不会因误判而落锤——让我们把密室真正的「声学异常」摊在圆桌上吧！"),
                            ],
                        },
                    ],
                    "reward_evidence": "ev_burned_roster",
                    "success_lines": [
                        ("shiori", "determined", "请看这枚【断折的纯银基准音叉】与【金粉判词拓片】！"),
                        ("shiori", "determined", "音叉断面呈现由内向外炸裂的共振晶纹；石壁金粉更是严格遵循超低频驻波排布的克拉尼图形——地下密室根本不是人为凶杀，而是某种庞大声学力量引发的异变！"),
                        ("bell_decree", "——第一场审诗未指认伪音者，然真音已鸣。天平暗格，启。"),
                        ("shiori", "surprised", "天平底座弹出了什么……这是一张记录着三年前旧偏殿火灾、还写着「第零声部」的【焦黑的旧乐院名册残页】！"),
                    ],
                },
            ],
        },
        "trial_act3": {
            "id": "trial_act3",
            "title": "终夜审诗圆桌 · 《第零声部的宿命》",
            "bgm": "bgm_trial_debate",
            "rounds": [
                {
                    "round_title": "第 1 轮 · 剥落古谱阁火场假面",
                    "speaker": "rion",
                    "speaker_name": "雾岛 璃音",
                    "sprite_expr": "crying",
                    "prompt": "当着钟楼律令的回声，拿出铁证彻底洗清璃音的纵火顶罪并还原因果！",
                    "weak_idx": 1,
                    "valid_evidence": ["ev_hizakura_letter", "ev_cello_string"],
                    "allow_suspect_pick": [],
                    "objection_title": "此音失调！那场火背后是一封恶毒密信！",
                    "hint": "出示【绯樱家蜡封密信】或【崩断的染血大提琴A弦】，证明奏是受家族威胁冲动点火，而璃音则是为救卷并替同伴顶罪！",
                    "statements": [
                        {
                            "text": "「律令的回声要求审诗必须交出破坏乐院的叛徒……而古谱档案阁是我烧的。」",
                            "keyword": "档案阁是我烧的",
                            "press_lines": [
                                ("kanade", "broken_crying", "别再说了璃音！明明是我——！"),
                                ("shiori", "determined", "交给我来证明吧，奏。璃音绝对不是叛徒，你们两人都只是为了守护同伴！"),
                            ],
                        },
                        {
                            "text": "「没有任何家族阴谋，也没有人受威胁……一切全凭我一己私怨纵火，请立刻裁决我！」",
                            "keyword": "没有任何家族阴谋与威胁",
                            "press_lines": [
                                ("shiori", "determined", "你在说谎，璃音！我手中正握着档案阁灰烬里留下的真凶痕迹与胁迫铁证！"),
                            ],
                        },
                    ],
                    "success_lines": [
                        ("shiori", "determined", "看看这封【绯樱家蜡封密信】和这根缠着淡紫发丝的【崩断的染血大提琴A弦】！"),
                        ("shiori", "determined", "真正因受到家族恶意谎言挟迫而失措点火的是奏；而冲进火海抢救《铸钟残录》、又忍着灼伤替大家顶罪的正是你，璃音！你们没有一个人怀抱恶意！"),
                        ("kanade", "gentle", "小栞……谢谢你。这一次，我不会再逃了。"),
                    ],
                },
                {
                    "round_title": "第 2 轮 · 第一重反转《玻璃棺中的守门人》",
                    "speaker": "rin",
                    "speaker_name": "黑曜 凛",
                    "sprite_expr": "thinking",
                    "prompt": "揭示第一夜子时究竟是谁启动低温阀封冻了克莱因首席！",
                    "weak_idx": 1,
                    "valid_evidence": ["ev_copper_cylinder", "ev_broken_fork"],
                    "allow_suspect_pick": [
                        {"id": "reason_klein_self", "name": "核心推理：冰封首席的正是克莱因首席自己！", "desc": "以留声铜筒遗言与内部扳动的低温阀为据，揭露她十三年守门人的自我牺牲。"},
                    ],
                    "objection_title": "此音失调！首席不是被害人，她是守门人！",
                    "hint": "播放于齿轮钟室暗格取得的【克莱因首席的留声铜筒】（或【断折的纯银基准音叉】），或直接提交核心推理「冰封首席的正是克莱因首席自己」！",
                    "statements": [
                        {
                            "text": "「既然纱夜、璃音、奏和我全都没杀害首席……那子时密室的低温阀究竟是谁扳下的？」",
                            "keyword": "低温阀究竟是谁扳下的",
                            "press_lines": [
                                ("rin", "serious", "我在悬钟密匣里找到的铜筒，用怀表发条已经彻底修复了唱针——正等着你在圆桌上奏响呢，栞。"),
                            ],
                        },
                        {
                            "text": "「难道在这座雪雾封山的钟楼里，真的潜伏着第六位看不见的暗杀者把她冻进了棺材？」",
                            "keyword": "第六位暗杀者冻进棺材",
                            "press_lines": [
                                ("shiori", "determined", "根本没有第六位暗杀者！请听清这枚铜筒里十三年守门人留下的最后声音！"),
                            ],
                        },
                    ],
                    "success_lines": [
                        ("shiori", "determined", "听一听吧——这就是刚刚由凛修复的【克莱因首席的留声铜筒】！"),
                        ("klein", "（铜筒传出冰霜喷涌与银叉断响）『主钟残响已越过临界……但我绝不会让你们五个孩子在今夜化作琉璃。请原谅我自私地冻住自己，用第十三声裂音替你们劈出七日审诗的生路……』"),
                        ("saya", "crying", "首席她……十三年来一直独自用生命压制着主钟……？！"),
                        ("shiori", "sad", "真正的音乐不属于冰冷的琉璃，它只属于鲜活跳动的心脏——这就是首席留给我们最后的守望。"),
                    ],
                },
                {
                    "round_title": "第 3 轮 · 第二重反转《第零声部与窃来的心跳》",
                    "speaker": "mirror_shiori",
                    "speaker_name": "镜中之栞",
                    "sprite_expr": "awaken",
                    "prompt": "直面主钟凝聚的幻影质问，揭开「窃来的心跳」与十三年前的终极真相！",
                    "weak_idx": 1,
                    "valid_evidence": ["ev_zero_manuscript", "ev_charred_chronicle", "ev_silver_ribbon"],
                    "allow_suspect_pick": [],
                    "objection_title": "此音失调！那心跳不是窃贼的罪证，是归还给生的奇迹！",
                    "hint": "出示【「第零声部」指挥手稿】、【《铸钟残录》残卷】或【褪色的幼年黑蕾丝发带】，唤醒十三年前苍穹赤火中半身献祭的记忆！",
                    "statements": [
                        {
                            "text": "「你们找出了守门人，可壁上的金粉判词依旧在此——『五人之中，有一人正在演奏窃来的心跳』。」",
                            "keyword": "演奏窃来的心跳",
                            "press_lines": [
                                ("mirror_shiori", "你右眼那颗菱形冰晶为什么在发烫？因为你比谁都清楚，这判词究竟是谁刻上去的。"),
                            ],
                        },
                        {
                            "text": "「交出那个混进圣塞西莉亚的冒牌货吧！否则在子时到来之前，你们五人全都会化作永恒晶体！」",
                            "keyword": "交出那个冒牌货",
                            "press_lines": [
                                ("shiori", "awaken", "……我终于全都想起来了。没有什么冒牌货——因为这金粉判词，原本就是另一个我写下的！"),
                            ],
                        },
                    ],
                    "success_lines": [
                        ("shiori", "awaken", "看清楚这份【「第零声部」指挥手稿】、这本【《铸钟残录》】，还有这条【褪色的幼年黑蕾丝发带】吧！"),
                        ("shiori", "awaken", "十三年前的苍穹赤火之中，四岁的我为了不让纱夜、凛、璃音、奏死在铸钟仪式的吞噬里，将自己的半数记忆与「第零声部」频率注入主钟，从死神手中『窃回』了五个人十三年的心跳！"),
                        ("rion", "crying", "原来那个把半个梦留在钟楼里的小女孩……一直以来都是白鹭同学你自己啊……！"),
                        ("mirror_shiori", "没错。借贷回声的十三年期限已至——要么把「第零声部」还回来，要么来钟楼顶端面对主钟的终局吧！"),
                    ],
                },
                {
                    "round_title": "第 4 轮 · 破局宣言与终夜终审",
                    "speaker": "mirror_shiori",
                    "speaker_name": "镜中之栞",
                    "sprite_expr": "determined",
                    "prompt": "迎战最终的律令回声，宣告五人乐团绝不向旧宿命屈服的答卷！",
                    "weak_idx": 0,
                    "valid_evidence": ["ev_zero_manuscript", "ev_silver_ribbon", "ev_copper_cylinder"],
                    "allow_suspect_pick": [
                        {"id": "reason_fifth_chord", "name": "破局宣言：我们绝不归还任何人的心跳！", "desc": "以五人共鸣之名撕碎旧谱宿命，登上钟楼顶端迎战苍穹琉璃主钟！"},
                    ],
                    "objection_title": "此音不屈！五人的心跳属于未来！",
                    "hint": "选择【提交破局宣言】或出示【「第零声部」指挥手稿】/【褪色的幼年黑蕾丝发带】/【留声铜筒】迎战主钟！",
                    "statements": [
                        {
                            "text": "「归还第零声部，抑或顺从古老《绝响谱》献祭——在暴风雪停息前，你们注定只能择一屈服！」",
                            "keyword": "注定只能择一屈服",
                            "press_lines": [
                                ("saya", "cold_glare", "决不允许她再被夺走一次。"),
                                ("kanade", "angry", "就是啊！管什么旧乐谱，我们五个人一起上！"),
                            ],
                        },
                    ],
                    "success_lines": [
                        ("shiori", "determined", "无论是独留一人守钟，还是按照旧谱献祭——这两种答案，我统统拒绝！"),
                        ("shiori", "awaken", "走吧，大家！登上钟楼顶端，用属于我们五人真正的心跳，亲手把苍穹琉璃主钟震碎！"),
                    ],
                },
            ],
        },
    }

    ############################################################################
    ## 7. 鉴赏室数据库：CG (12)、全身海报 (5)、BGM (8)、结局墙 (5)、里侧手记 (5)、章节注册表
    ############################################################################

    CG_GALLERY_LIST = [
        {"id": "cg_title_main", "title": "主视觉 · 终夜琉璃之召", "chapter": "序幕 / 标题", "unlock_hint": "初始解锁", "img": "cg_title_main", "path": "images/cg/cg_title_main.png"},
        {"id": "cg_01_glass_coffin", "title": "CG01 · 冰棺中的守门人", "chapter": "Act 1 · 地下密室", "unlock_hint": "推开地下共鸣密室之门", "img": "cg_01_glass_coffin", "path": "images/cg/cg_01_glass_coffin.png"},
        {"id": "cg_02_saya_prayer", "title": "CG02 · 血蜡与月下圣咏", "chapter": "Act 1 · 中庭夜遇", "unlock_hint": "在雪雾中庭撞见祈祷的月咏纱夜", "img": "cg_02_saya_prayer", "path": "images/cg/cg_02_saya_prayer.png"},
        {"id": "cg_03_rin_clockwork", "title": "CG03 · 齿轮与悬钟的调律", "chapter": "Act 2 · 齿轮钟室", "unlock_hint": "与黑曜凛共同潜入青铜齿轮钟室", "img": "cg_03_rin_clockwork", "path": "images/cg/cg_03_rin_clockwork.png"},
        {"id": "cg_04_trial_clash", "title": "CG04 · 审诗圆桌的光纹交锋", "chapter": "Act 3 · 终夜审诗", "unlock_hint": "步入最终审诗圆桌对质", "img": "cg_04_trial_clash", "path": "images/cg/cg_04_trial_clash.png"},
        {"id": "cg_05_rion_flames", "title": "CG05 · 余烬中的决绝护卷", "chapter": "Act 2 · 档案阁火灾", "unlock_hint": "见证雾岛璃音护卷顶罪的名场面", "img": "cg_05_rion_flames", "path": "images/cg/cg_05_rion_flames.png"},
        {"id": "cg_06_kanade_cello", "title": "CG06 · 暴雨夜的断弦崩泣", "chapter": "Act 2 · 暴雨礼拜堂", "unlock_hint": "揭开绯樱奏家族密信后的崩弦告白", "img": "cg_06_kanade_cello", "path": "images/cg/cg_06_kanade_cello.png"},
        {"id": "cg_07_true_dawn", "title": "CG07 · 破晓的第五和弦", "chapter": "True End · 终幕", "unlock_hint": "达成 True End《破晓的第五和弦》", "img": "cg_07_true_dawn", "path": "images/cg/cg_07_true_dawn.png"},
        {"id": "cg_08_bad_doll", "title": "CG08 · 琉璃棺中的永恒安魂曲", "chapter": "Bad End B · 终幕", "unlock_hint": "在终局选择顺从《七夜绝响谱》", "img": "cg_08_bad_doll", "path": "images/cg/cg_08_bad_doll.png"},
        {"id": "cg_09_mirror_duet", "title": "CG09 · 镜面双影的二重奏", "chapter": "NG+ · 镜面回响圣堂", "unlock_hint": "二周目于镜面圣堂击破《syn_04_mirror》", "img": "cg_09_mirror_duet", "path": "images/cg/cg_09_mirror_duet.png"},
        {"id": "cg_10_foundry_memory", "title": "CG10 · 铸钟炉火中的四岁白鹭", "chapter": "NG+ · 旧铸钟坊回忆", "unlock_hint": "二周目直面十三年前苍穹赤火全貌", "img": "cg_10_foundry_memory", "path": "images/cg/cg_10_foundry_memory.png"},
        {"id": "cg_11_epilogue_concert", "title": "CG11 · 终夜之外的重逢音乐会", "chapter": "True End+ / 后日谈", "unlock_hint": "达成二周目 True End+ 或完成全部后日谈", "img": "cg_11_epilogue_concert", "path": "images/cg/cg_11_epilogue_concert.png"},
        {"id": "cg_12_tea_parlor_warmth", "title": "CG12 · 温室暖灯与玫瑰茶会", "chapter": "NG+ · 黑蔷薇茶会", "unlock_hint": "进入二周目黑蔷薇温室茶会幕间", "img": "cg_12_tea_parlor_warmth", "path": "images/cg/cg_12_tea_parlor_warmth.png"},
        {"id": "cg_13_midnight_staircase", "title": "CG13 · 午夜螺旋阶梯的对峙", "chapter": "Act 1–2 · 钟塔阶梯", "unlock_hint": "在午夜螺旋阶梯直面尘封疑云", "img": "cg_13_midnight_staircase", "path": "images/cg/cg_13_midnight_staircase.png"},
        {"id": "cg_14_forbidden_score", "title": "CG14 · 烛火古书阁的封印乐谱", "chapter": "Act 2 · 古谱档案阁", "unlock_hint": "在古书阁深处启封禁忌手稿", "img": "cg_14_forbidden_score", "path": "images/cg/cg_14_forbidden_score.png"},
        {"id": "cg_15_rooftop_snow_duet", "title": "CG15 · 钟楼露台的雪夜合奏", "chapter": "幕间 · 雪夜二重奏", "unlock_hint": "于钟楼雪夜露台与搭档合奏共鸣", "img": "cg_15_rooftop_snow_duet", "path": "images/cg/cg_15_rooftop_snow_duet.png"},
        {"id": "cg_16_stained_glass_verdict", "title": "CG16 · 彩窗穹顶下的终极指证", "chapter": "Act 3 · 审诗圆桌高潮", "unlock_hint": "在彩窗穹顶之下揭破终极谎言", "img": "cg_16_stained_glass_verdict", "path": "images/cg/cg_16_stained_glass_verdict.png"},
        {"id": "cg_17_shiori_moonlight_solo", "title": "CG17 · 月下琉璃露台的审诗者", "chapter": "序幕 / 特别视觉", "unlock_hint": "见证月下琉璃露台上的银发审诗者", "img": "cg_17_shiori_moonlight_solo", "path": "images/cg/cg_17_shiori_moonlight_solo.png"},
        {"id": "cg_18_starlight_library_duet", "title": "CG18 · 星辉古阁的暮色二重奏", "chapter": "特别画廊 / 暮色古谱阁", "unlock_hint": "在彩窗古书阁的金色台灯与星辉尘埃下与纱夜共研古谱", "img": "cg_18_starlight_library_duet", "path": "images/cg/cg_18_starlight_library_duet.png"},
        {"id": "cg_19_winter_chapel_sunbeam", "title": "CG19 · 冬日圣堂的虹彩晨光", "chapter": "特别画廊 / 管风琴圣堂", "unlock_hint": "于虹彩晨光倾泻的大管风琴前见证凛与奏的明朗笑颜", "img": "cg_19_winter_chapel_sunbeam", "path": "images/cg/cg_19_winter_chapel_sunbeam.png"},
        {"id": "cg_20_rooftop_aurora_promise", "title": "CG20 · 钟楼雪巅的极光之约", "chapter": "特别画廊 / 钟楼雪顶", "unlock_hint": "在碧蓝极光与琉璃风铃辉映的雪夜钟顶与璃音许下约定", "img": "cg_20_rooftop_aurora_promise", "path": "images/cg/cg_20_rooftop_aurora_promise.png"},
        {"id": "cg_21_five_girls_concert_hall", "title": "CG21 · 金色圣殿的五重协奏", "chapter": "特别画廊 / 终幕音乐厅", "unlock_hint": "在璀璨金色室内乐厅聆听五位少女携手奏响的黎明协奏", "img": "cg_21_five_girls_concert_hall", "path": "images/cg/cg_21_five_girls_concert_hall.png"},
        {"id": "cg_22_spring_thaw_courtyard", "title": "CG22 · 初樱融雪的钟楼中庭", "chapter": "特别画廊 / 春晓中庭", "unlock_hint": "静望冬雪初融、第一缕樱瓣掠过晨曦琉璃钟楼的希望之晨", "img": "cg_22_spring_thaw_courtyard", "path": "images/cg/cg_22_spring_thaw_courtyard.png"},
        {"id": "cg_23_stained_glass_waltz", "title": "CG23 · 彩窗穹顶的月光华尔兹", "chapter": "画集特典 / 琉璃圣殿", "unlock_hint": "彩绘玻璃穹顶下在月光与星尘中旋舞的华尔兹", "img": "cg_23_stained_glass_waltz", "path": "images/cg/cg_23_stained_glass_waltz.png"},
        {"id": "cg_24_candlelight_sheet_music", "title": "CG24 · 烛光古谱与银叉共鸣", "chapter": "画集特典 / 乐团誓约", "unlock_hint": "烛光乐谱之上五位少女携手共握银音叉的誓约瞬间", "img": "cg_24_candlelight_sheet_music", "path": "images/cg/cg_24_candlelight_sheet_music.png"},
        {"id": "cg_25_snowy_bridge_lanterns", "title": "CG25 · 雪夜铁桥与万千琉璃灯", "chapter": "画集特典 / 冬夜远景", "unlock_hint": "大雪纷飞的铁桥与升入星空的万千琉璃提灯", "img": "cg_25_snowy_bridge_lanterns", "path": "images/cg/cg_25_snowy_bridge_lanterns.png"},
        {"id": "cg_26_kanade_sunset_violin", "title": "CG26 · 金色晚霞下的独奏小提琴", "chapter": "画集特典 / 绯樱独奏", "unlock_hint": "金色晚霞倾泻的彩窗前绯樱奏沉醉独奏小提琴", "img": "cg_26_kanade_sunset_violin", "path": "images/cg/cg_26_kanade_sunset_violin.png"},
        {"id": "cg_27_shiori_mirror_reflection", "title": "CG27 · 水镜双生的琉璃倒影", "chapter": "画集特典 / 镜影诗篇", "unlock_hint": "琉璃水面镜影中双生白鹭栞跨越时光的静谧凝视", "img": "cg_27_shiori_mirror_reflection", "path": "images/cg/cg_27_shiori_mirror_reflection.png"},
    ]

    PROMO_POSTERS_LIST = [
        {
            "id": "promo_shiori",
            "char_id": "shiori",
            "name": "白鹭 栞",
            "en_title": "SHIORI SHIRASAGI · THE ZEROTH VOICE",
            "subtitle": "银叉调律者 / 第零声部",
            "img": "promo_shiori",
            "path": "images/promo/promo_shiori.png",
            "color": "#B8E0F6",
            "palette_note": "主色调：月霜银白 × 午夜墨蓝 × 冰晶菱光",
            "curator_comment": "在零下二十度的海崖极寒中执起 440Hz 纯银音叉的银发指挥者。右眼深处的菱形结晶既是捕捉世间谎言的棱镜，也是十三年前被留在钟楼里的半身星辉。",
        },
        {
            "id": "promo_saya",
            "char_id": "saya",
            "name": "月咏 纱夜",
            "en_title": "SAYA TSUKUYOMI · CRIMSON CANTICLE",
            "subtitle": "圣歌队首席 / 女高音",
            "img": "promo_saya",
            "path": "images/promo/promo_saya.png",
            "color": "#E05A78",
            "palette_note": "主色调：乌黑姬发 × 暗绯蔷薇 × 鎏金蕾丝",
            "curator_comment": "圣洁黑金修院礼服下隐藏着左腕旧伤的温柔守望者。她像月下摇曳的蔷薇蜜蜡般燃尽自己照亮同伴，直到再次握紧那双差点在火海里失落的手。",
        },
        {
            "id": "promo_rin",
            "char_id": "rin",
            "name": "黑曜 凛",
            "en_title": "RIN KOKUYOU · CLOCKWORK ORGANIST",
            "subtitle": "机械钟表匠 / 管风琴师",
            "img": "promo_rin",
            "path": "images/promo/promo_rin.png",
            "color": "#E6B86A",
            "palette_note": "主色调：烟灰紫短发 × 墨黑马甲 × 琥珀青铜金",
            "curator_comment": "腰悬黄铜怀表、以精准齿轮算尽共振节拍的傲娇机械师。她用冷硬的物理公式包裹对失去的恐惧，却总在最关键的半拍为你拨响管风琴。",
        },
        {
            "id": "promo_rion",
            "char_id": "rion",
            "name": "雾岛 璃音",
            "en_title": "RION KIRISHIMA · CRESCENT ARCHIVIST",
            "subtitle": "古谱档案管理员 / 竖琴手",
            "img": "promo_rion",
            "path": "images/promo/promo_rion.png",
            "color": "#C9A6F2",
            "palette_note": "主色调：淡紫银双尾 × 象牙蕾丝 × 银月星辉",
            "curator_comment": "宛如会消融在雪雾里的幽静人偶，怀抱着千年禁卷却藏着最狠绝的温柔。哪怕全身被黑灰灼伤，也要将真相护在心口直到黎明来临。",
        },
        {
            "id": "promo_kanade",
            "char_id": "kanade",
            "name": "绯樱 奏",
            "en_title": "KANADE HIZAKURA · FLAMING CELLIST",
            "subtitle": "大提琴首席 / 融雪烛火",
            "img": "promo_kanade",
            "path": "images/promo/promo_kanade.png",
            "color": "#FF7A8A",
            "palette_note": "主色调：酒红挑染长卷 × 绯绒金穗 × 翠绿晶瞳",
            "curator_comment": "像雪夜壁炉般炽烈明朗的大提琴手。即便背负着家族沉重的原罪密信与崩断琴弦的鲜血，她依然能笑着重新绷紧新弦，把绝望轰成漫天金屑。",
        },
    ]

    DIARIES_ORDER = ["diary_klein", "diary_saya", "diary_rin", "diary_rion", "diary_kanade"]

    BACKSTAGE_DIARIES_DB = {
        "diary_klein": {
            "id": "diary_klein",
            "author": "阿斯特蕾亚·冯·克莱因",
            "title": "《第七夜前的冻结手记》",
            "color": "#D8DCE8",
            "unlock_hint": "通过任一主线结局或开启二周目（NG+）即可解锁",
            "content": "十二月二十一日，距离「无声之冬」第一夜子时仅剩四十分钟。地下室的低温共鸣液早已过了有效期限，我听见苍穹主钟在百米之上发出了第十二万次贪婪的嗡鸣。\n\n十三年了。自那场烧毁旧铸钟坊的苍穹赤火以来，我一直以为自己只是一个苟延残喘的看守。每次看见白鹭栞右眼那抹冰蓝色星光时，我总会在深夜躲进水银镜阵里落泪——那孩子才四岁啊，她甚至还没弄懂什么叫作永远遗忘，就已经把一半的人生锁进钟里换取另外四个孩子活下来。\n\n今天我在铜筒里录下了最后一句话。只要我主动扳下低温阀、把断折的纯银音叉插回胸前作为阻尼楔，主钟就会被迫降格为七日审诗。亲爱的姑娘们，不要害怕彼此试探时迸出的裂纹。真正的和弦，正诞生于撕破谎言之后仍紧紧握在一起的五双手之间。",
        },
        "diary_saya": {
            "id": "diary_saya",
            "author": "月咏 纱夜",
            "title": "《黑蕾丝与暗红蔷薇的忏悔录》",
            "color": "#E05A78",
            "unlock_hint": "达成 Normal End / True End 或完成纱夜羁绊线解锁",
            "content": "左腕上的黑蕾丝护腕，每次换洗时我都会刻意多绕一圈。三年前偏殿起火的那一晚，灼热木梁擦过手臂时的疼痛，远远不及十三年前那场更遥远的噩梦。\n\n在很长一段时间里，我其实记不清小栞当年的脸。梦里永远只有漫天暗红火灰、灼烫的铁门，以及从我幼小掌心里滑脱的一截黑蕾丝发带。每次听见圣歌队女孩子们齐声祈祷，我总觉得神明一定听得出我嗓音深处那道无法愈合的愧疚杂音。\n\n所以第一夜听到首席说《绝响谱》或许会再次需要代价时，我几乎没有犹豫就吹熄了祭坛的蔷薇蜡烛。如果必须有一个罪人站在审诗圆桌中央被千夫所指，那么让我来就好。幸好——在我想再次独自转身之前，白鹭栞隔着雪雾准确地听出了我的伪音。",
        },
        "diary_rin": {
            "id": "diary_rin",
            "author": "黑曜 凛",
            "title": "《第 104 次齿轮测绘备忘》",
            "color": "#E6B86A",
            "unlock_hint": "解开五钟调律并在二周目探索或达成 True End+ 解锁",
            "content": "这群毫无危机感的笨蛋大概永远不会知道，这三年来我每晚十一点半偷偷溜进齿轮钟室，到底校准过多少次主轴游丝。\n\n从三年前在灰烬堆里摸到那枚还带着余温的焦痕黄铜钟栓开始，我就彻底不再相信什么「天籁圣音」的鬼话了。能把铸铁融出那种光泽的火，绝对不是烛台倒塌。整座圣塞西莉亚就是一架精确到秒的巨型共鸣机关，而我能做的，就是把它的每一枚齿轮咬合比全都背到滚瓜烂熟。\n\n第一夜把 4/4 改成 7/8 拍的时候，钢笔尖都在抖——倒不是怕被发现，而是第一次算完阻尼曲线后发现如果不这样做，她们四个全都会死。啧，别以为我会承认自己在担心谁啊。不过……白鹭栞拿着银音叉站在圆桌前的时候，确实比我预估的可靠了那么一点点。",
        },
        "diary_rion": {
            "id": "diary_rion",
            "author": "雾岛 璃音",
            "title": "《尘封书脊间的半场雪梦》",
            "color": "#C9A6F2",
            "unlock_hint": "完成璃音相关调查与辩论，或达成 True End+ 解锁",
            "content": "古谱档案阁的空气里总是飘着陈旧羊皮纸和松节油的味道。大家总觉得我体质太弱、风一吹就会病倒，其实是因为三年前第一次偷看到《铸钟残录》残页的那晚，我的心跳就一直像是借来的一样轻。\n\n书上写着「第零声部」以半身记忆为楔，替五个孩子续了十三年。当我第一次在新生典礼上看见银发蓝瞳的白鹭同学、看到她右眼偶尔掠过的疲惫，我就瞬间明白她为什么永远站在离大家半步远的地方了——因为连她自己都不知道，她一直在用自己的视线替我们承受主钟的重量。\n\n火光窜起来的时候，我冲进去抱住《铸钟残录》，其实心里暗自祈祷着：只要我认下所有罪名，明天审诗结束，大家就能停下来了吧？可白鹭同学还是哭着拆穿了我的银白泣音。谢谢你没有让我一个人变成谎言里的灰烬。",
        },
        "diary_kanade": {
            "id": "diary_kanade",
            "author": "绯樱 奏",
            "title": "《灰烬之上重新绷紧的 A 弦》",
            "color": "#FF7A8A",
            "unlock_hint": "完成奏的崩溃告白线或达成 True End+ 解锁",
            "content": "拆开那封盖着绯樱家双瓣火漆的密信时，外面的风雪刚好把琴房窗户敲得啪啪响。我攥着信纸在地上坐了整整两个小时，手指冷得连弓杆都抓不稳。\n\n从小到大我都最喜欢「绯樱」这个名字了。我以为家族捐助乐院是因为大家热爱音乐，以为我只要多练琴、多笑一笑、多帮纱夜学姐和凛泡几杯热可可，大家就能一直快快乐乐地拉琴到毕业。可信纸上却明明白白写着十三年前铸钟的血债，甚至拿「中止仪式五人皆死」来逼我闭嘴。\n\n我在档案阁划燃火柴那一秒钟，脑子里全是空白的——我只想把那张吃人的古谱烧掉！直到璃音扑过来抱住书架、直到我的大提琴弦在暴雨夜崩断划破指尖……幸好小栞没有松开手。家族的旧账就让它留在灰烬里吧，明天的琴声，只属于我们五个人。",
        },
    }

    CHAPTER_REGISTRY = [
        {
            "id": "prologue",
            "title": "序章 · 无声之冬的第十三声",
            "subtitle": "海崖雪雾封锁，视音症少女听见跨越十三年的心跳回响。",
            "tag": "EPISODE I · LOOP 1",
            "label": "start",
            "loop_req": 1,
            "color": "#B8E0F6",
        },
        {
            "id": "act1",
            "title": "第一幕 · 裂音之夜",
            "subtitle": "地下冰封玻璃棺、金粉判词与第一场审诗圆桌交锋。",
            "tag": "ACT I",
            "label": "act1_start",
            "loop_req": 1,
            "color": "#E05A78",
        },
        {
            "id": "act2",
            "title": "第二幕 · 回声碎裂",
            "subtitle": "档案阁余烬顶罪、五钟音律调律与暴雨夜的崩弦告白。",
            "tag": "ACT II",
            "label": "act2_start",
            "loop_req": 1,
            "color": "#C9A6F2",
        },
        {
            "id": "act2_bonds",
            "title": "幕间 · 深夜雪月独处羁绊",
            "subtitle": "暴风雪前夜，叩响四位少女寝室门扉的贴心倾诉与信物归还。",
            "tag": "BOND HUB",
            "label": "act2_bonds_hub",
            "loop_req": 1,
            "color": "#FF7A8A",
        },
        {
            "id": "act3",
            "title": "第三幕 · 终夜审诗与终局",
            "subtitle": "留声铜筒遗言、镜中之栞现身与苍穹主钟顶端的决战。",
            "tag": "ACT III",
            "label": "act3_start",
            "loop_req": 1,
            "color": "#E6B86A",
        },
        {
            "id": "ngp_tea_parlor",
            "title": "二周目幕间 · 黑蔷薇茶会与制琴工坊",
            "subtitle": "带着轮回记忆重返暖意沙龙与制琴工坊，捕捉一周目遗落的温柔日常。",
            "tag": "NG+ LOOP 2",
            "label": "ngp_tea_parlor_start",
            "loop_req": 2,
            "color": "#F2D48E",
        },
        {
            "id": "ngp_foundry_mirror",
            "title": "二周目核心 · 旧铸钟坊与镜面圣堂",
            "subtitle": "推开尘封十三年的铸钟坊废墟，直面镜中之栞第四重联觉辨伪！",
            "tag": "NG+ CORE",
            "label": "ngp_foundry_mirror_start",
            "loop_req": 2,
            "color": "#7CE8FF",
        },
        {
            "id": "ngp_true_beyond",
            "title": "二周目终章 · 终夜之外的第七声钟鸣",
            "subtitle": "奏响镜面逆写五重消谐总谱，迎向全员无憾、外海启航的 True End+。",
            "tag": "TRUE END+",
            "label": "ending_true_ngp_beyond",
            "loop_req": 2,
            "color": "#7FD8E8",
        },
        {
            "id": "epilogues_collection",
            "title": "后日谈合集 · 四少女晨曦归港",
            "subtitle": "雪雾散尽后的音乐会筹备、水压管风琴重调与五人海港漫步。",
            "tag": "EPILOGUES",
            "label": "epilogue_hub",
            "loop_req": 2,
            "color": "#D4AF6A",
        },
        {
            "id": "ep2_outer_sea",
            "title": "后续衍生 · Episode II：外海七钟楼篇",
            "subtitle": "封蜡所指的另外六座海上孤岛钟楼正于深冬苏醒——敬请期待下一乐章。",
            "tag": "COMING SOON",
            "label": None,
            "loop_req": 99,
            "coming_soon": True,
            "color": "#8E98AC",
        },
    ]

    BGM_TRACKS_LIST = [
        {"file": _safe_audio("audio/bgm/bgm_intro_overture.ogg", "audio/bgm/bgm_title.ogg"), "title": "00. 序幕 · 琉璃钟楼开幕诗篇", "meta": "C# Minor · 76 BPM", "desc": "Flow Music 呈献的开屏抒情哥特弦乐与琉璃钟声开幕序曲。"},
        {"file": "audio/bgm/bgm_title.ogg", "title": "01. 终夜序曲 · 琉璃钟楼之夜", "meta": "D Minor · 72 BPM", "desc": "琉璃八音盒、钢琴与圣堂管风琴交织的宿命主题。"},
        {"file": "audio/bgm/bgm_daily_snow.ogg", "title": "02. 落雪回廊 · 寂静白昼", "meta": "F Major · 80 BPM", "desc": "寒冬落雪下暂时宁静的学院日常与淡淡怀想。"},
        {"file": "audio/bgm/bgm_mystery_corridor.ogg", "title": "03. 共鸣长廊 · 裂痕回响", "meta": "C Minor · 76 BPM", "desc": "低沉大提琴与零星玻璃谐音勾勒的未知疑云。"},
        {"file": "audio/bgm/bgm_investigation.ogg", "title": "04. 音叉搜证 · 时钟刻度", "meta": "A Minor · 96 BPM", "desc": "精准机械节拍与拨弦引领的现场勘查与推演。"},
        {"file": "audio/bgm/bgm_trial_debate.ogg", "title": "05. 审诗圆桌 · 锋芒对质", "meta": "E Minor · 116 BPM", "desc": "巴洛克管风琴、定音鼓与急促弦乐驱动的辩论高潮。"},
        {"file": "audio/bgm/bgm_synesthesia.ogg", "title": "06. 视音联觉 · 棱镜波纹", "meta": "F# Minor · 64 BPM", "desc": "空灵玻璃泛音与漂浮弦乐构筑的声波精神视界。"},
        {"file": "audio/bgm/bgm_tragedy_confession.ogg", "title": "07. 冰封自白 · 迟来的挽歌", "meta": "G Minor · 66 BPM", "desc": "深沉钢琴独奏与悲恸大提琴倾诉的往事与悔恨。"},
        {"file": "audio/bgm/bgm_dawn_true.ogg", "title": "08. 破晓第五和弦 · 黄金黎明", "meta": "D Major · 84 BPM", "desc": "雪霁天晴时分响彻圣塞西莉亚穹顶的希望终曲。"},
        {"file": _safe_audio("audio/bgm/bgm_tea_parlor.ogg", "audio/bgm/bgm_daily_snow.ogg"), "title": "09. 温室茶会 · 暖灯蔷薇", "meta": "G Major · 82 BPM", "desc": "炉火暖灯与红茶氤氲中流淌的温馨巴洛克室内乐小品。"},
        {"file": _safe_audio("audio/bgm/bgm_trial_climax.ogg", "audio/bgm/bgm_trial_debate.ogg"), "title": "10. 真相击碎 · 终极指证", "meta": "E Minor · 132 BPM", "desc": "终极真相击碎谎言瞬间的狂风骤雨式交响与圣咏冲刺。"},
        {"file": _safe_audio("audio/bgm/bgm_moonlight_bond.ogg", "audio/bgm/bgm_daily_snow.ogg"), "title": "11. 月下心律 · 少女羁绊", "meta": "Ab Major · 70 BPM", "desc": "月光洒落露台之际五位少女彼此共鸣的温柔竖琴与钢琴二重奏。"},
    ]

    ENDINGS_ORDER = ["true_ngp_beyond", "true_dawn", "normal_keeper", "bad_13th_crack", "bad_requiem"]

    ENDINGS_DB = {
        "true_ngp_beyond": {
            "id": "true_ngp_beyond",
            "badge": "TRUE END+",
            "color": "#7CE8FF",
            "title": "《终夜之外・外海的第七声钟鸣》",
            "subtitle": "逆转轮回、与镜中之栞和解，奏响无人留守的破晓重逢音乐会",
            "unlock_hint": "二周目（NG+）集齐铸钟胎芯/镜面逆写总谱/外海封蜡，击破第四重辨伪《syn_04_mirror》，达成完整破晓。",
            "epilogue": "镜面圣堂中的「另一个白鹭栞」终于收回十三年孤寂的泪水，随五重反向消谐总谱化作暖流融回完整灵魂。重逢音乐会落幕后，众人登上清晨雪港的木船，望向封蜡所指的外海六座沉睡钟楼——属于她们的全新航程才刚开启。",
        },
        "true_dawn": {
            "id": "true_dawn",
            "badge": "TRUE END",
            "color": "#7FD8E8",
            "title": "《破晓的第五和弦》",
            "subtitle": "震碎十三年的冰雪牢笼，迎向黄金破晓",
            "unlock_hint": "条件：全院共鸣>20、收集>=10件音骸（含第零声部手稿/留声铜筒/黑蕾丝发带）、解开五钟谜题、四女总共鸣>=12，并于钟楼顶端选择合奏「第五和弦」。",
            "epilogue": "五道迥然不同却彼此托付的声线在狂风之巅相融。苍穹琉璃主钟轰然化作万千彩虹光屑，十三年的雪雾随之散尽，地下玻璃棺的坚冰在朝阳下化为温柔水珠。",
        },
        "normal_keeper": {
            "id": "normal_keeper",
            "badge": "NORMAL END",
            "color": "#F2D48E",
            "title": "《无声雪雾的守钟人》",
            "subtitle": "独自步入银色光环，静候海岸传来的四重和弦",
            "unlock_hint": "条件：通过两场审诗圆桌但未达成 True End 全条件，或终局选择独自步入主钟归还「第零声部」。",
            "epilogue": "克莱因首席获救，四位同伴得以在黎明前离开海崖。每一个冬至夜里，遥远海岸总会随风传来高音、管风琴、竖琴与大提琴的温暖回声——静静呼唤着玻璃幕后的银发守钟人。",
        },
        "bad_13th_crack": {
            "id": "bad_13th_crack",
            "badge": "BAD END A",
            "color": "#E05A78",
            "title": "《第十三声裂音》",
            "subtitle": "猜忌撕碎最后的共鸣防线，钟声定格永恒冬夜",
            "unlock_hint": "条件：审诗圆桌期间全院共鸣度耗竭跌入危境，导致审判天平彻底倾覆。",
            "epilogue": "当信任化作利刃反刺彼此，审诗天平轰然砸落。主钟提前奏响毁灭性的第十三声裂音，碎裂的彩绘玻璃化作暴雨，将所有呼喊永远封入无声之冬。",
        },
        "bad_requiem": {
            "id": "bad_requiem",
            "badge": "BAD END B",
            "color": "#C9A6F2",
            "title": "《琉璃棺中的安魂曲》",
            "subtitle": "一音不差奏毕旧谱，凝固成最圣洁的晶体人偶",
            "unlock_hint": "条件：终局在主钟残响压迫下，选择顺从古老《七夜绝响谱》完成献祭仪式。",
            "epilogue": "没有挣扎，也没有痛苦。五位少女端坐于烛火礼拜堂中，带着安详微笑奏完最后一个音符——冰蓝晶体沿着指尖静静爬上眉梢，凝固了永恒的死寂乐章。",
        },
    }

    ############################################################################
    ## 8. 引擎安全的公共辅助函数（供剧本和系统模块调用）
    ############################################################################

    def add_evidence(ev_id, silent=False):
        """Safely grant an evidence item (rollback-safe copy-on-write)."""
        if ev_id not in EVIDENCE_DB:
            return False
        if ev_id in store.evidence_list:
            return False
        new_list = list(store.evidence_list) + [ev_id]
        store.evidence_list = new_list
        store.collected_evidence = list(new_list)
        store.evidence_new_flag = True
        store.last_evidence_toast = ev_id
        if not silent:
            renpy.play(audio.sfx_evidence_get, channel="sound")
            renpy.show_screen("evidence_toast_screen", ev_id=ev_id)
        return True

    def has_evidence(ev_id):
        return ev_id in store.evidence_list

    def add_bond(char_id, amount=1, silent=False):
        """Increase resonance bond for saya/rin/rion/kanade (0~10)."""
        mapping = {
            "saya": ("res_saya", "月咏 纱夜"),
            "rin": ("res_rin", "黑曜 凛"),
            "rion": ("res_rion", "雾岛 璃音"),
            "kanade": ("res_kanade", "绯樱 奏"),
        }
        if char_id not in mapping:
            return 0
        attr, cname = mapping[char_id]
        cur = getattr(store, attr, 0)
        nxt = max(0, min(10, cur + int(amount)))
        setattr(store, attr, nxt)
        if not silent and amount > 0:
            renpy.notify("♪ {} 心律共鸣 +{}".format(cname, amount))
        return nxt

    def change_harmony(delta):
        """Adjust conservatory harmony value cleanly within [0, 100]."""
        nxt = max(0, min(100, int(store.harmony) + int(delta)))
        store.harmony = nxt
        return nxt

    def get_harmony_color(val=None):
        v = store.harmony if val is None else val
        if v >= 60:
            return "#7FD8E8"
        elif v >= 30:
            return "#F2D48E"
        return "#E84868"

    def total_resonance():
        return int(store.res_saya + store.res_rin + store.res_rion + store.res_kanade)

    def check_true_end_eligible():
        """Return (eligible_bool, breakdown_dict) for True End《破晓的第五和弦》."""
        has_keys = all(
            k in store.evidence_list
            for k in ("ev_zero_manuscript", "ev_copper_cylinder", "ev_silver_ribbon")
        )
        min_res = min(store.res_saya, store.res_rin, store.res_rion, store.res_kanade)
        tot_res = total_resonance()
        ev_count = len(store.evidence_list)
        conds = {
            "harmony_ok": store.harmony > 20,
            "evidence_count_ok": ev_count >= 10,
            "key_evidence_ok": has_keys,
            "bell_puzzle_ok": bool(store.bell_puzzle_solved),
            "resonance_ok": (tot_res >= 12 and min_res >= 2),
        }
        return all(conds.values()), conds

    def check_true_ngp_eligible():
        """Return (eligible_bool, breakdown_dict) for NG+ True End+."""
        te_ok, te_conds = check_true_end_eligible()
        has_ngp_keys = all(
            k in store.evidence_list
            for k in ("ev_foundry_bell_core", "ev_mirror_score", "ev_outer_sea_seal")
        )
        conds = dict(te_conds)
        conds["loop2_active"] = (int(store.current_loop) >= 2)
        conds["mirror_syn_ok"] = bool(store.ngp_mirror_awakened) or ("syn_04_mirror" in store.synesthesia_solved)
        conds["ngp_evidence_ok"] = has_ngp_keys
        return (te_ok and conds["loop2_active"] and conds["mirror_syn_ok"] and conds["ngp_evidence_ok"]), conds

    def unlock_cg(cg_id):
        _ensure_persistent_lists()
        if cg_id and cg_id not in persistent.unlocked_cgs:
            persistent.unlocked_cgs = list(persistent.unlocked_cgs) + [cg_id]
            renpy.save_persistent()

    def unlock_chapter(ch_id):
        _ensure_persistent_lists()
        if ch_id and ch_id not in persistent.unlocked_chapters:
            persistent.unlocked_chapters = list(persistent.unlocked_chapters) + [ch_id]
            renpy.save_persistent()

    def unlock_diary(diary_id):
        _ensure_persistent_lists()
        if diary_id in BACKSTAGE_DIARIES_DB and diary_id not in persistent.unlocked_diaries:
            persistent.unlocked_diaries = list(persistent.unlocked_diaries) + [diary_id]
            renpy.save_persistent()

    def unlock_epilogue(ep_id):
        _ensure_persistent_lists()
        if ep_id and ep_id not in persistent.unlocked_epilogues:
            persistent.unlocked_epilogues = list(persistent.unlocked_epilogues) + [ep_id]
            renpy.save_persistent()

    def start_loop(loop_num=2):
        """Enter Loop N (1/2/3), updating current_loop & persistent tier safely."""
        _ensure_persistent_lists()
        tier = max(1, min(3, int(loop_num)))
        store.current_loop = tier
        if tier > persistent.loop_tier:
            persistent.loop_tier = tier
        if tier >= 2:
            for ch in ("prologue", "act1", "act2", "act2_bonds", "act3", "ngp_tea_parlor", "ngp_foundry_mirror", "epilogues_collection"):
                unlock_chapter(ch)
        if tier >= 3:
            unlock_chapter("ngp_true_beyond")
        renpy.save_persistent()
        return tier

    def unlock_ending(end_id):
        _ensure_persistent_lists()
        if end_id in ENDINGS_DB:
            if end_id not in persistent.unlocked_endings:
                persistent.unlocked_endings = list(persistent.unlocked_endings) + [end_id]
            persistent.playthrough_count = int(persistent.playthrough_count or 0) + 1
            if persistent.loop_tier < 2:
                persistent.loop_tier = 2
            for ch in ("prologue", "act1", "act2", "act2_bonds", "act3", "ngp_tea_parlor", "ngp_foundry_mirror", "epilogues_collection"):
                if ch not in persistent.unlocked_chapters:
                    persistent.unlocked_chapters = list(persistent.unlocked_chapters) + [ch]
            if "diary_klein" not in persistent.unlocked_diaries:
                persistent.unlocked_diaries = list(persistent.unlocked_diaries) + ["diary_klein"]
            if end_id in ("normal_keeper", "true_dawn", "true_ngp_beyond"):
                for _d in ("diary_saya",):
                    if _d not in persistent.unlocked_diaries:
                        persistent.unlocked_diaries = list(persistent.unlocked_diaries) + [_d]
            if end_id == "true_dawn":
                for _d in ("diary_rin", "diary_rion", "diary_kanade"):
                    if _d not in persistent.unlocked_diaries:
                        persistent.unlocked_diaries = list(persistent.unlocked_diaries) + [_d]
            if end_id == "true_ngp_beyond":
                persistent.loop_tier = 3
                if "ngp_true_beyond" not in persistent.unlocked_chapters:
                    persistent.unlocked_chapters = list(persistent.unlocked_chapters) + ["ngp_true_beyond"]
                for _d in DIARIES_ORDER:
                    if _d not in persistent.unlocked_diaries:
                        persistent.unlocked_diaries = list(persistent.unlocked_diaries) + [_d]
            renpy.save_persistent()

    def unlock_all_ngp_debug():
        """Tester / player convenience unlock for Loop 3, all chapters, and all backstage diaries."""
        _ensure_persistent_lists()
        persistent.loop_tier = 3
        if persistent.playthrough_count < 1:
            persistent.playthrough_count = 1
        persistent.unlocked_chapters = [
            c["id"] for c in CHAPTER_REGISTRY if not c.get("coming_soon")
        ]
        persistent.unlocked_diaries = list(DIARIES_ORDER)
        renpy.save_persistent()
        renpy.notify("✦ 已解锁全部二/三周目轮回章节与里侧手记！")

    def set_scene_meta(location=None, time_str=None, chapter_title=None):
        """Update top-left HUD location/time and save slot chapter title."""
        if location is not None:
            store.current_location = location
        if time_str is not None:
            store.current_time_str = time_str
        if chapter_title is not None:
            store.current_chapter_title = chapter_title
            store.save_name = chapter_title

    def _is_hotspot_checked(scene_key, hs_id):
        return hs_id in store.investigated_hotspots.get(scene_key, [])

    def _mark_hotspot_checked(scene_key, hs_id):
        cur_map = dict(store.investigated_hotspots)
        cur_list = list(cur_map.get(scene_key, []))
        if hs_id not in cur_list:
            cur_list.append(hs_id)
        cur_map[scene_key] = cur_list
        store.investigated_hotspots = cur_map

    def _count_scene_progress(scene_key):
        sc = INVESTIGATION_SCENES.get(scene_key)
        if not sc:
            return 0, 0, 0, 0
        checked = set(store.investigated_hotspots.get(scene_key, []))
        hs_list = sc["hotspots"]
        req_total = sum(1 for h in hs_list if h.get("required", True))
        req_done = sum(1 for h in hs_list if h.get("required", True) and h["id"] in checked)
        all_total = len(hs_list)
        all_done = sum(1 for h in hs_list if h["id"] in checked)
        return req_done, req_total, all_done, all_total

    def _play_dialogue_sequence(lines, stage_pos="right"):
        """Play a list of (who, text) or (who, expr, text) tuples with expressive sprites."""
        sprite_chars = ("shiori", "saya", "rin", "rion", "kanade")
        shown_tags = []
        for entry in lines:
            if len(entry) == 2:
                who_id, text_line = entry
                expr = None
            else:
                who_id, expr, text_line = entry

            if who_id == "mirror_shiori":
                # Mirror Shiori manifests as a haunting cyan echo opposite Shiori
                renpy.show("shiori awaken", tag="mirror_echo", at_list=[pos_right])
                if "mirror_echo" not in shown_tags:
                    shown_tags.append("mirror_echo")
            elif who_id in sprite_chars and expr:
                pos_tf = pos_left if who_id == "shiori" else (pos_right if stage_pos == "right" else pos_center)
                renpy.show("{} {}".format(who_id, expr), at_list=[pos_tf])
                if who_id not in shown_tags:
                    shown_tags.append(who_id)

            char_obj = getattr(store, who_id, store.narrator)
            renpy.say(char_obj, text_line)

        for tag in shown_tags:
            renpy.hide(tag)
