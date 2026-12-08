## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 第一幕：裂音之夜（Act I: The Night of the Thirteenth Fracture）

label act1_start:
    stop music fadeout 0.8
    scene bg_black with curtain_night
    $ unlock_chapter("act1")
    $ set_scene_meta(location="琉璃大礼拜堂", time_str="23:45", chapter_title="第一幕 · 裂音之夜")

    centered "{size=+10}{color=#F2D48E}第一幕 · 裂音之夜{/color}{/size}\n\n{color=#B8E0F6}Act I : The Night of the Thirteenth Fracture{/color}"
    pause 0.5

    play music bgm_mystery_corridor fadein 1.5 if_changed
    scene bg_chapel_night with curtain_night
    show gold_dust_overlay

    "推开黑橡木大门的刹那，暖金色的烛海便涌进了冰冷的视野。"
    "琉璃大礼拜堂高耸的肋状石拱直抵深蓝穹顶，百支象牙白蜡烛沿着黑曜石通道次第燃起，将四周覆霜的彩绘玻璃照得如梦似幻。空气里浮动着松香、蜂蜡与旧羊皮纸混合的微苦芬芳。"
    "四位受选的少女早已候在指挥台前，此刻齐齐朝我望来。"

    show kanade bright_smile at enter_left, speaking_focus

    voice "audio/voice/kanade/v0005_kanade.ogg"
    kanade "「呀——终于来啦，小栞！我差点以为你在中庭被雪雾冻成冰雕了呢！」"

    "率先迎上来的是大提琴首席——绯樱奏。她将酒红挑染粉棕的长卷发高高束成一侧马尾，黑色的丝绒蝴蝶结随着轻快的脚步晃动，碧绿如琉璃般的眼瞳亮得像捧在掌心的炉火。"
    "在我的「视音症」视野里，她的话语化作一团温暖炽烈的橙红光晕，连廊下渗进来的寒气似乎都被逼退了半寸。"

    show kanade playful at pos_left
    voice "audio/voice/kanade/v0006_kanade.ogg"
    kanade "「快过来烤烤烛火，你的指尖一定冻僵了吧？要是等会儿子时彩排拿不稳银音叉，某位毒舌管风琴师可又要挑刺咯。」"

    show kanade neutral at pos_left, dimmed_idle
    show rin annoyed at enter_right, speaking_focus

    voice "audio/voice/rin/v0007_rin.ogg"
    rin "「哼。把迟到归咎于气温，真是典型缺乏时间观念的感性发言。」"

    "站在管风琴阶梯旁冷声开口的，是机械钟表匠兼管风琴师——黑曜凛。冷灰紫色的利落短发一侧垂着细长编发，青铜齿轮发卡在烛光下泛着冷硬光泽。她修长的手指正把玩着一枚叮当作响的黄铜怀表。"

    show rin smirk at pos_right, speaking_focus
    voice "audio/voice/rin/v0008_rin.ogg"
    rin "「距离子时只剩十四分二十二秒。白鹭栞，你虽不是乐器演奏者，却负责为五人定音校准——若连准时都做不到，这出《七夜绝响谱》趁早拆了当柴火烧算了。」"

    "她的话语在空中拉出笔直冷冽的琥珀金线，刻薄却毫无恶意的毛刺，反而隐约透着一丝……紧绷到极致的焦躁？"

    show rin neutral at pos_right, dimmed_idle
    show kanade angry at pos_left, speaking_focus
    voice "audio/voice/kanade/v0009_kanade.ogg"
    kanade "「喂喂，小凛，小栞明明提前一刻钟就到了好吗！你这人怎么连钟楼的发条都没你绷得紧呀！」"

    show kanade worried at pos_left, dimmed_idle
    show saya gentle_smile at enter_center, speaking_focus

    voice "audio/voice/saya/v0010_saya.ogg"
    saya "「好了，奏、凛，子时将近，在主钟圣殿之下还是莫要争执吧。」"

    "宛如月光拂过水面般柔缓的嗓音，瞬间抚平了礼拜堂里的火药味。"
    "月咏纱夜——圣歌队首席女高音。及腰的乌黑长直发垂落黑金礼服之上，发间别着暗红蔷薇金丝发饰，披着半透明的黑纱斗篷，仿佛从古老圣画中步出的修女。"

    show saya neutral at pos_center, speaking_focus
    voice "audio/voice/saya/v0011_saya.ogg"
    saya "「栞，一路穿过雪雾辛苦了。今晚的寒气比往年都要重……来，我替你温了一杯接骨木花茶。」"

    "她递来瓷杯时，左手下意识轻轻收了收。宽大的蕾丝袖口之下，一道紧密缠绕在左腕上的黑色蕾丝护腕一闪而过。她的声波是丝绒般沉静优雅的暗绯色，可在尾音落下的一瞬，波纹底部却极轻微地沉了一下。"

    hide kanade with dissolve
    hide rin with dissolve
    show saya gentle_smile at pos_left, dimmed_idle
    show rion reading at enter_right, speaking_focus

    voice "audio/voice/rion/v0012_rion.ogg"
    rion "「……雪雾不是变重了。是钟楼醒了。」"

    "一直静立在烛台阴影边缘的少女轻声呢喃。雾岛璃音——古谱档案阁的管理员兼竖琴手，今年刚满十六岁。淡紫银色的微卷双低马尾垂在象牙白丝绒裙摆旁，怀里始终抱着一本泛黄的羊皮古谱。"

    show rion mysterious_smile at pos_right, speaking_focus
    voice "audio/voice/rion/v0013_rion.ogg"
    rion "「十三年一次的无声之冬，风会把海浪吞掉，只留下玻璃共鸣的声音。你们听……主钟还没有敲响，彩绘玻璃却已经在发抖了。」"

    "她清冷如诗的语调在空气中散作淡紫色的薄雾微澜。我顺着她的目光望向礼拜堂正前方的红木指挥台——那上面空空荡荡，只摆着一本翻开的暗红色《七夜绝响谱》。"

    show shiori thinking at enter_center, speaking_focus
    voice "audio/voice/shiori/v0014_shiori.ogg"
    shiori "「说起来……克莱因首席还没有到吗？平日里的合奏彩排，她从未比我们晚过一分钟。」"

    show rion neutral at pos_right, dimmed_idle
    show saya praying at pos_left, speaking_focus
    voice "audio/voice/saya/v0015_saya.ogg"
    saya "「晚祷之后我曾去过首席的调音室，门扉虚掩，桌上的银色基准音叉也不见踪影。或许首席正在地下共鸣密室做最后的低温调律……」"

    "纱夜双手合十轻声解释。可就在她说出「地下共鸣密室」几个字时，我右眼里的暗绯色光波忽然泛起一圈极细的涟漪。"
    "几乎同时，另一侧的绯樱奏也微微攥紧了丝绒裙摆，翠绿的眼眸掠过一丝难以言喻的惶然。"

    menu:
        "在子时钟响前的片刻静默里，我的目光停留在……"

        "关切地轻声询问月咏纱夜的左腕与神色":
            $ add_bond("saya", 1)
            show shiori neutral at pos_center
            voice "audio/voice/shiori/v0016_shiori.ogg"
            shiori "「纱夜学姐，你的脸色好像有些苍白……是刚才在外廊吹到冷风了吗？」"
            show saya surprised at pos_left, speaking_focus
            voice "audio/voice/saya/v0017_saya.ogg"
            saya "「哎？……啊，谢谢你的关心，栞。」"
            show saya blush at pos_left
            voice "audio/voice/saya/v0018_saya.ogg"
            saya "「只是觉得今夜的烛火烧得有些太静了。你总是这样，明明不怎么说话，却比谁都敏锐呢。」"
            "她微垂眼睫，手指无意识地覆上左腕的黑蕾丝护腕，空气里飘来一缕淡而温柔的蔷薇蜜蜡香气。"

        "走近黑曜凛，询问她怀表测算的钟楼异样":
            $ add_bond("rin", 1)
            hide saya with dissolve
            show rin thinking at pos_left, speaking_focus
            voice "audio/voice/shiori/v0019_shiori.ogg"
            shiori "「凛，你从刚才开始就一直盯着怀表。塔顶主钟的机械走时……出偏差了吗？」"
            show rin surprised at pos_left
            voice "audio/voice/rin/v0020_rin.ogg"
            rin "「呵，倒也不全是摆设嘛，白鹭栞。」"
            show rin smirk at pos_left
            voice "audio/voice/rin/v0021_rin.ogg"
            rin "「这三天海崖气压骤降，管风琴的低音风箱产生了零点四赫兹的漂移。克莱因首席若是还按旧谱强行起拍，整座塔的玻璃都得跟着共振哀鸣。」"
            "她嘴角挑起一抹冷傲的弧度，收起怀表时却微微皱紧了眉，琥珀色眼眸深处藏着隐晦的忧虑。"

        "向雾岛璃音低声讨教《七夜绝响谱》的古史":
            $ add_bond("rion", 1)
            show shiori neutral at pos_center
            voice "audio/voice/shiori/v0022_shiori.ogg"
            shiori "「璃音，你刚才说玻璃在发抖……古谱档案阁里，对『无声之冬』还有别的记载吗？」"
            show rion surprised at pos_right, speaking_focus
            voice "audio/voice/rion/v0023_rion.ogg"
            rion "「白鹭同学……真的想知道吗？」"
            show rion weak at pos_right
            voice "audio/voice/rion/v0024_rion.ogg"
            rion "「古籍上写着，圣塞西莉亚的琉璃钟从来不是为了祈福而铸的。每敲响十二声，是给生者的报时；可若是哪一夜响起了多余的声响……便是钟楼在点名了。」"
            "她轻轻合上羊皮书页，淡紫色的瞳仁像一汪静得发寒的深潭，望得我心底骤然一紧。"

        "接过绯樱奏递来的暖意，笑着安抚她的紧张":
            $ add_bond("kanade", 1)
            hide saya with dissolve
            show kanade neutral at pos_left, speaking_focus
            voice "audio/voice/shiori/v0025_shiori.ogg"
            shiori "「奏，你的指尖好像比我还凉。大提琴首席也会在彩排前紧张吗？」"
            show kanade surprised at pos_left
            voice "audio/voice/kanade/v0026_kanade.ogg"
            kanade "「哇啊——被小栞发现啦？哈哈哈，怎么可能嘛！」"
            show kanade blush at pos_left
            voice "audio/voice/kanade/v0027_kanade.ogg"
            kanade "「只是……今天风雪太大了，总觉得外面黑漆漆的像要把整座学院吞掉一样。有小栞在旁边，我安心多啦！」"
            "她用力拍了拍我的肩，灿烂的笑容下却藏着一闪即逝的慌乱颤音，让我心头升起一丝说不清的不安。"

    hide shiori with dissolve
    hide saya with dissolve
    hide rin with dissolve
    hide rion with dissolve
    hide kanade with dissolve

    ## --- 子时异变：第十三声裂音 ---
    $ set_scene_meta(location="琉璃大礼拜堂", time_str="00:00", chapter_title="第一幕 · 裂音之夜")
    stop music fadeout 1.2

    "就在此时——"
    "头顶百米之上的苍穹琉璃主钟，开始缓缓摆动。"

    play sound sfx_gavel
    "沉重而清越的琉璃钟鸣，隔着厚重的玄武岩穹顶震荡而下。每一声都仿佛冰凉的潮水，漫过礼拜堂的石柱与烛台。"
    "一声、两声、三声……"
    "我们五人屏息仰望高耸的彩绘玫瑰窗，在心中默数着午夜的降临。"
    "十声、十一声、第十二声——"

    "最后一缕浑厚的余音本该归于雪夜的寂静。"
    "然而，就在第十二声尚未消散的刹那，我的右眼骤然如同被烧红的银针刺穿！"

    play sound sfx_clock_13
    with flash_crimson
    with vpunch

    "——咚咔！！！！！"

    play sound sfx_glass_shatter
    show shard_float_overlay
    with flash_glass
    with hpunch

    "第十三声！！"
    "那根本不是报时的钟鸣！那是一道仿佛整座琉璃苍穹被生生撕裂的狂暴不协和裂音！"
    "高窗上的彩绘玻璃发出凄厉的悲鸣，数枚冰蓝色的碎琉璃如锋利冰雨般震落在地；百支白烛在同一瞬剧烈俯身，几乎齐齐熄灭！"

    play music bgm_tragedy_confession fadein 0.5 if_changed
    show kanade surprised at enter_left, shake_hit
    voice "audio/voice/kanade/v0028_kanade.ogg"
    kanade "「呀啊——！怎么回事！？主钟……刚才敲了十三声！？」"

    show rin serious at enter_right, shake_hit
    voice "audio/voice/rin/v0029_rin.ogg"
    rin "「不可能！主钟的擒纵轮设计死了十二齿极限！机械结构绝对不可能多撞出第十三下——除非有极高能量的低频共振从地下直接反冲上了塔顶！」"

    show saya surprised at enter_center, speaking_focus
    voice "audio/voice/saya/v0030_saya.ogg"
    saya "「地下……！？不好，克莱因首席还在地下共鸣密室！」"

    show rion fear at pos_far_right, tremor_anxious
    voice "audio/voice/rion/v0031_rion.ogg"
    rion "「来了……『点名』的钟声，真的响了……」"

    "我的右眼剧烈刺痛，空气中满是猩红与冰蓝交织的断裂光纹，所有光丝全都像失控的箭矢一样，直直指向礼拜堂祭坛后方通往地底的螺旋石阶！"

    show shiori determined at pos_far_left, speaking_focus
    voice "audio/voice/shiori/v0032_shiori.ogg"
    shiori "「快去地下密室！刚才那股裂音的源头——就在下面！」"

    hide shard_float_overlay
    hide shiori
    hide saya
    hide rin
    hide rion
    hide kanade
    scene bg_black with curtain_night

    ## --- 发现冰封玻璃棺（CG01） ---
    $ set_scene_meta(location="地下共鸣密室", time_str="00:08", chapter_title="第一幕 · 裂音之夜")
    play sound sfx_snow_wind

    "顺着潮湿阴冷的玄武岩阶梯一路疾奔，刺骨的寒气便如潮水般迎面扑来。"
    "地下共鸣密室那扇沉重的青铜雕花门竟然虚掩着一条窄缝，缕缕泛着幽蓝冷光的极寒冰雾正从门缝中缓缓溢出，仿佛某种沉睡千年的巨兽吐出的呼吸。"
    "我与纱夜合力推开石门——"

    $ unlock_cg("cg_01_glass_coffin")
    scene cg_01_glass_coffin with flash_glass
    show snow_overlay

    play sound sfx_heartbeat
    pause 0.8

    "那一瞬间，五位少女的呼吸仿佛齐齐冻僵在了胸腔里。"
    "圆形的黑色玄武岩密室中央，那口本应只用于存放古老乐器的「共鸣玻璃棺」此刻冰霜密布，幽蓝色的雾气在透明棺体周围如丝绸般翻涌。"
    "而躺在玻璃棺之中、双目安详紧闭、周身凝满晶莹冰霜的人——"

    voice "audio/voice/kanade/v0033_kanade.ogg"
    kanade "「克、克莱因首席……！？为什么首席会躺在玻璃棺里面！？」"
    voice "audio/voice/saya/v0034_saya.ogg"
    saya "「首席大人！您醒一醒……！」"

    "纱夜几乎失态地扑到石台边缘，却在指尖触及棺盖的刹那被冻得猛地缩回手——玻璃棺表面覆盖着厚厚的超低温冰晶，密封严丝合缝，首席苍白的胸膛毫无起伏，宛如被永恒的时间定格，生死未卜。"
    "更令人毛骨悚然的是——在首席心口正上方，插着她从不离身的那枚纯银基准音叉。"
    "那枚坚硬无比的纯银音叉，此刻竟诡异地断成了两截！"

    voice "audio/voice/rin/v0035_rin.ogg"
    rin "「别乱碰！这层低温霜不是自然结冰，是地下管道的液化冷媒全阀泄漏导致的……还有，你们看那面石壁！」"

    "顺着凛颤抖的指尖望去，密室弧形的黑色玄武岩墙壁上，一行泛着诡谲冷金色微光的粉末字迹赫然浮现在幽暗之中——"

    bell_decree "『五人之中，有一人正在演奏窃来的心跳。』"

    play sound sfx_gavel
    with vpunch

    voice "audio/voice/rion/v0036_rion.ogg"
    rion "「……『窃来的心跳』……」"
    voice "audio/voice/kanade/v0037_kanade.ogg"
    kanade "「这、这到底是谁写的恶作剧！？快去叫外面的教职员和警卫啊！我要去铁桥那边求援——」"

    play sound sfx_clock_13
    with flash_glass

    "话音未落，整座钟楼外围传来数声沉闷如雷的巨响！厚重的钢缆冰封断裂声自海崖方向远远传来，随后，一道非人非神、宛如千百枚琉璃钟共振合成的宏大声音，穿透每一块砖石回荡在所有人耳畔——"

    bell_decree "『无声之冬，律令既成。十三裂音已鸣，铁桥与索道彻底封锁。』"
    bell_decree "『二十四小时后，审诗天平将于审判厅降临。五位乐师必须于审诗圆桌之上指认窃律之伪音——若裁决失衡，第七夜终曲将吞噬全院之声。』"

    hide snow_overlay
    scene bg_glass_coffin_vault with dissolve
    play music bgm_investigation fadein 1.2 if_changed

    show kanade worried at enter_left, speaking_focus
    voice "audio/voice/kanade/v0038_kanade.ogg"
    kanade "「骗人的吧……我们被彻底关死在这座钟楼里了！？而且首席生死未卜，墙上还写着五人之中有人……」"

    show rin serious at enter_right, speaking_focus
    voice "audio/voice/rin/v0039_rin.ogg"
    rin "「冷静点，绯樱奏。大喊大叫解决不了低温阀，也打不开冰封的铁桥。」"
    show rin thinking at pos_right
    voice "audio/voice/rin/v0040_rin.ogg"
    rin "「既然这鬼地方摆明了逼我们查清楚『谁动了手脚』，那坐以待毙只会任人宰割。白鹭栞——你那双古怪的眼睛，刚才不是一直盯着石壁上的金粉吗？」"

    show shiori determined at enter_center, speaking_focus
    voice "audio/voice/shiori/v0041_shiori.ogg"
    shiori "「嗯。我的右眼告诉我……这间密室里留下的痕迹，并不像表面看起来那么简单。」"
    voice "audio/voice/shiori/v0042_shiori.ogg"
    shiori "「在审诗圆桌开启之前，我们必须把密室、大礼拜堂和琉璃共鸣长廊彻底搜查一遍。绝不能在毫无证据的情况下互相猜忌！」"

    show saya neutral at pos_far_left
    voice "audio/voice/saya/v0043_saya.ogg"
    saya "「……栞说得对。为了查明真相、也为了救出克莱因首席，请让我们分头确认各处的异样吧。」"

    hide shiori
    hide kanade
    hide rin
    hide saya

    ## --- 自由搜证阶段（三大现场依次探索） ---
    $ set_scene_meta(location="地下共鸣密室 · 现场搜证", time_str="00:25", chapter_title="第一幕 · 裂音之夜")
    "先从最核心的第一现场——地下共鸣密室开始。玻璃棺上的断折音叉、石壁的金粉判词，一定隐藏着第一夜子时的秘密。"

    call run_investigation("inv_act1_vault")

    scene bg_glass_coffin_vault with dissolve
    show shiori thinking at enter_center
    voice "audio/voice/shiori/v0044_shiori.ogg"
    shiori "「断折音叉的内部共振晶裂，还有严格排布在声波波节上的克拉尼金粉图……这些绝非普通人力能够伪造。」"
    voice "audio/voice/shiori/v0045_shiori.ogg"
    shiori "「既然如此，子时前后大礼拜堂的乐谱和乐器一定也留下了关键线索。去大礼拜堂看看吧。」"
    hide shiori with dissolve

    $ set_scene_meta(location="琉璃大礼拜堂 · 日间搜证", time_str="08:30", chapter_title="第一幕 · 裂音之夜")
    scene bg_chapel_day with curtain_night
    "漫长而无人敢合眼的第一夜终于熬至晨昏莫辨的灰白时刻。雪雾依旧死死糊住高窗，让白昼也透着墓穴般的清冷。"
    "礼拜堂指挥台上，那本《七夜绝响谱》还静静敞开在冷光之下。"

    call run_investigation("inv_act1_chapel")

    scene bg_chapel_day with dissolve
    show shiori surprised at enter_center
    voice "audio/voice/shiori/v0046_shiori.ogg"
    shiori "「沾着圣歌队暗红蔷薇蜜蜡的《绝响谱》，竟然还有人用极细的黑色钢笔把拍号从四四拍改成了八七拍……而且，黑墨分明压在凝固红蜡的边缘之上！」"
    show shiori thinking at pos_center
    voice "audio/voice/shiori/v0047_shiori.ogg"
    shiori "「也就是说，昨晚至少有不止一个人动过乐谱。再去连接密室与礼拜堂的琉璃共鸣长廊确认昨晚震落的痕迹吧。」"
    hide shiori with dissolve

    $ set_scene_meta(location="琉璃共鸣长廊 · 现场搜证", time_str="10:15", chapter_title="第一幕 · 裂音之夜")
    scene bg_corridor_glass with curtain_night
    "长廊地面铺满彩绘琉璃的碎屑，每踩一步都发出细碎清脆的呜咽。凛正蹲在墙根处测量着什么，璃音则靠在窗棂边凝望雪雾。"

    call run_investigation("inv_act1_corridor")

    scene bg_corridor_glass with dissolve
    show shiori determined at enter_center
    voice "audio/voice/shiori/v0048_shiori.ogg"
    shiori "「连廊高窗的碎玻璃上竟凝结着地下密室特有的低温霜花——整座钟楼的声学管道果然上下贯通。」"
    voice "audio/voice/shiori/v0049_shiori.ogg"
    shiori "「但是……从刚才开始，月咏纱夜学姐就不见了踪影。她去哪儿了？」"

    show kanade worried at enter_right, speaking_focus
    voice "audio/voice/kanade/v0050_kanade.ogg"
    kanade "「啊，我刚才好像看见纱夜抱着什么东西，一个人往雪雾中庭走去了。外面那么冷，她连披风都没系好呢……」"

    voice "audio/voice/shiori/v0051_shiori.ogg"
    shiori "「雪雾中庭……我去看看她。」"
    hide shiori with dissolve
    hide kanade with dissolve

    ## --- 中庭撞见月咏纱夜（CG02） + 第一次视音联觉辨伪 ---
    $ set_scene_meta(location="雪雾修院中庭", time_str="14:40", chapter_title="第一幕 · 裂音之夜")
    play music bgm_daily_snow fadein 1.2 if_changed
    $ unlock_cg("cg_02_saya_prayer")
    scene cg_02_saya_prayer with curtain_night
    show snow_overlay

    "推开中庭铁门，飘摇的雪雾仿佛隔绝了人世的喧嚣。"
    "在覆满白霜的枯玫瑰拱门之下，月咏纱夜竟不顾严寒，静静跪坐在苍白的石阶前。她双目轻阖，纤细的十指将一份暗红蜡泪斑驳的乐谱副本死死按在胸口，唇间溢出极轻、极哀伤的无伴奏圣咏。"
    "漫天细雪落在她乌黑的发梢与暗红蔷薇发饰上，宛如一尊即将随雪融化的圣母雕像。可当我走近两步，却敏锐地看见——她那截黑纱斗篷的袖角，正沾着几粒绝不属于中庭积雪的、泛着幽蓝冷光的密室冰尘。"

    voice "audio/voice/shiori/v0052_shiori.ogg"
    shiori "「纱夜学姐……在这么冷的地方跪着，会冻伤的。」"

    hide snow_overlay
    scene bg_courtyard_snow with dissolve
    show snow_overlay
    show saya surprised at enter_center, speaking_focus

    voice "audio/voice/saya/v0053_saya.ogg"
    saya "「……栞？你怎么到这里来了？」"
    "她迅速合拢斗篷，将怀里的乐谱收进身侧，瞬间恢复了往日那副圣洁从容的微笑。"
    show saya gentle_smile at pos_center
    voice "audio/voice/saya/v0054_saya.ogg"
    saya "「无需担心。我只是习惯在风雪最盛时为乐院祈祷，祈愿克莱因首席能安然度过此劫。」"

    show shiori thinking at enter_left, speaking_focus
    show saya neutral at pos_right, dimmed_idle
    voice "audio/voice/shiori/v0055_shiori.ogg"
    shiori "「学姐，我已经去过地下密室和大礼拜堂了。指挥台上的《七夜绝响谱》扉页滴着暗红蔷薇蜜蜡……那是圣歌队首席专用的祈祷蜡烛。」"
    voice "audio/voice/shiori/v0056_shiori.ogg"
    shiori "「昨晚子时前后，学姐究竟去过哪里？」"

    show saya cold_glare at pos_right, speaking_focus
    voice "audio/voice/saya/v0057_saya.ogg"
    saya "「……栞，你是在怀疑我吗？」"
    "她深绯色的眼瞳骤然冷了下来，十字星光般的高光在阴沉天色下透出令人屏息的威严。紧接着，她又缓缓垂下眼帘，语气重新变得滴水不漏，仿佛在念诵一段早就准备好的祷词。"

    show saya praying at pos_right
    voice "audio/voice/saya/v0058_saya.ogg"
    saya "「好吧，既然你问起，我便如实相告——」"
    voice "audio/voice/saya/v0059_saya.ogg"
    saya "「昨晚子时前，我确实在礼拜堂点燃了祈祷蜡烛，也因忧心首席缺席而独自整理圣咏声部。但是，在第十三声钟鸣响起之前，我从未踏出过礼拜堂半步，更没有碰过首席的乐谱。」"

    play sound sfx_prism_activate
    with flash_glass
    show shiori awaken at pos_left, speaking_focus

    "——刺痛！"
    "右眼中的菱形水晶高光骤然灼热，空气里的声音在一瞬间被拆解成无数条剧烈翻涌的彩色光带！"
    "纱夜温柔平稳的祷词之中，有一句话猛地炸开了暗绯色的锯齿裂纹——那不是恶意，而是某种近乎窒息的隐瞒与自毁！"

    voice "audio/voice/shiori/v0060_shiori.ogg"
    shiori "「不对……你的声音裂开了，纱夜学姐！请让我看清你藏在祷词底下的真意！」"

    hide snow_overlay
    call run_synesthesia("syn_01_saya")

    ## --- 辨伪后纱夜的复杂神情 ---
    scene bg_courtyard_snow with dissolve
    show snow_overlay
    play music bgm_mystery_corridor fadein 1.0 if_changed

    show saya guilty at pos_right, speaking_focus
    show shiori determined at pos_left, dimmed_idle

    voice "audio/voice/saya/v0061_saya.ogg"
    saya "「……真是可怕的眼睛啊，栞。」"
    "她微微颤抖着垂下双肩，左腕的黑蕾丝护腕被指尖攥得发白。良久，她缓缓抬起头，深绯色眼眸被低垂的刘海投下一片幽暗的阴影。"

    show saya shadow at pos_right, speaking_focus
    voice "audio/voice/saya/v0062_saya.ogg"
    saya "「是，我撒了谎。昨晚子时前，我确实带着红蜡溜进过地下密室，也确实碰了《绝响谱》。可我所做的一切，自有我必须背负的理由。」"

    show shiori sad at pos_left, speaking_focus
    show saya sad at pos_right, dimmed_idle
    voice "audio/voice/shiori/v0063_shiori.ogg"
    shiori "「学姐，为什么要独自瞒着我们？你刚才的声音里明明满是痛苦，根本不是害人的恶意——」"

    show saya sad at pos_right, speaking_focus
    voice "audio/voice/saya/v0064_saya.ogg"
    saya "「……有些罪孽，知道的人越少越好。如果背负污名能让今夜的审诗就此止步、让你们平安活到天亮，我甘愿成为那个被指认的罪人。」"

    play sound sfx_clock_13
    with vpunch

    "——铛！！"
    "沉闷的律令钟声骤然响彻整座海崖！中庭上方的灰白雪雾竟化作无数金色光粒，强行将我们引向礼拜堂深处从未开启过的黑曜石双开门——「审诗圆桌审判厅」。"

    bell_decree "『二十四小时已届。五位受选乐师，即刻入席审诗圆桌！』"

    hide snow_overlay
    hide shiori
    hide saya
    scene bg_black with curtain_night

    ## --- 第一场审诗圆桌（Trial 1） ---
    $ set_scene_meta(location="审诗圆桌审判厅", time_str="18:00", chapter_title="第一幕 · 首场审诗圆桌")
    play music bgm_trial_debate fadein 1.0 if_changed

    $ unlock_cg("cg_04_trial_clash")
    scene cg_04_trial_clash with trial_swipe
    pause 0.7

    "穹顶彩绘玻璃透下幽冷的深蓝天光，十二座青铜烛台熊熊燃起。巨大的黄金审诗天平悬于黑曜石圆桌正中，微小的气流便令天平发出令人胆寒的金属低吟。"
    "五位少女各占一席。烛火剧烈摇曳，映照出每一张既熟悉又仿佛藏着秘密的脸庞。"

    scene bg_roundtable_trial with prism_dissolve
    show gold_dust_overlay

    show rin serious at enter_right, speaking_focus
    voice "audio/voice/rin/v0065_rin.ogg"
    rin "「好了，没时间搞什么温情互慰了。律令已经启动，如果不找出动了乐谱和密室手脚的人，我们五个全得留在这座鬼钟楼里陪葬。」"
    show rin smirk at pos_right
    voice "audio/voice/rin/v0066_rin.ogg"
    rin "「既然如此，我就先挑明吧——指挥台上《绝响谱》扉页滴着暗红蔷薇蜜蜡，那是月咏纱夜的专属祈祷蜡。而且昨晚有人在地下通道口见过黑纱斗篷的背影。」"

    show kanade surprised at enter_left, speaking_focus
    show rin neutral at pos_right, dimmed_idle
    voice "audio/voice/kanade/v0067_kanade.ogg"
    kanade "「等等，小凛！纱夜怎么可能去破坏合奏、甚至伤害克莱因首席！？这其中一定有误会啊！」"

    show saya guilty at enter_center, speaking_focus
    show kanade worried at pos_left, dimmed_idle
    voice "audio/voice/saya/v0068_saya.ogg"
    saya "「……不必替我辩解了，奏。我确实动过乐谱，也确实去过地下密室。」"

    show rion weak at pos_far_right
    voice "audio/voice/rion/v0069_rion.ogg"
    rion "「纱夜学姐……你连辩解都放弃了吗……？」"

    show shiori determined at pos_far_left, speaking_focus
    voice "audio/voice/shiori/v0070_shiori.ogg"
    shiori "「不！事情绝不是这么简单！」"
    "我猛地拍案起身，胸口的银色音叉胸针在烛火下折射出锐利寒光。"
    voice "audio/voice/shiori/v0071_shiori.ogg"
    shiori "「纱夜学姐在隐瞒真相，凛的指控也漏掉了最致命的矛盾！如果现在草率定罪，我们就会彻底掉进这座钟楼设下的陷阱——审诗圆桌，现在由我来揭开第一层伪音！」"

    hide shiori
    hide saya
    hide rin
    hide rion
    hide kanade
    hide gold_dust_overlay

    call run_trial("trial_act1")

    if _return == "failed" or not last_trial_passed:
        jump ending_bad_a

    ## --- 第一场审诗落幕：三年前「抹痕之火」悬念爆发 ---
    $ set_scene_meta(location="审诗圆桌审判厅", time_str="19:20", chapter_title="第一幕 · 尾声")
    scene bg_roundtable_trial with flash_glass
    play music bgm_mystery_corridor fadein 1.2 if_changed

    show rin blush at enter_right, speaking_focus
    voice "audio/voice/rin/v0072_rin.ogg"
    rin "「啧……真被你这双怪物眼睛看穿了。没错，是我用零点三毫米的制图钢笔把四四拍改成了八七拍！」"
    show rin vulnerable at pos_right
    voice "audio/voice/rin/v0073_rin.ogg"
    rin "「我花三年算遍了这座钟楼的齿轮传力比……只要我们按原谱齐奏，主钟就会产生毁灭性的共振！我改慢半拍，只是不想眼睁睁看着大家被那口破钟吞掉而已……」"

    show saya sad at enter_left, speaking_focus
    show rin neutral at pos_right, dimmed_idle
    voice "audio/voice/saya/v0074_saya.ogg"
    saya "「原来如此……凛，你也察觉到了乐院的异常。」"
    show saya guilty at pos_left
    voice "audio/voice/saya/v0075_saya.ogg"
    saya "「其实我昨夜潜入地下密室，也是因为近来察觉克莱因首席的指尖冷得像冰，我怀疑《绝响谱》藏着需要活人献祭的代价……我想偷走总谱烧掉，替大家扛下罪责。可当我推开门时，首席大人就已经封冻在玻璃棺里了……」"

    show kanade surprised at enter_center, speaking_focus
    show saya sad at pos_left, dimmed_idle
    voice "audio/voice/kanade/v0076_kanade.ogg"
    kanade "「那……既然纱夜是想偷谱救人，小凛是想改拍阻止共振，而且音叉是从内部震裂、金粉也不是人手写的——那到底是谁制造了这一切啊！？」"

    "就在五人面面相觑之际，悬浮在圆桌正中的巨型审诗天平骤然剧烈震颤！"

    play sound sfx_gavel
    with vpunch
    play sound sfx_page_turn

    "咔哒——！"
    "天平底座那枚尘封已久的黄铜暗格竟在剧震中自行弹开，一片边缘焦黑、散发着陈年烟熏气味的泛黄羊皮纸悠悠飘落在了圆桌中央！"

    show rion fear at pos_far_right, shake_hit
    voice "audio/voice/rion/v0077_rion.ogg"
    rion "「啊……！那是……三年前旧钟楼偏殿火灾的……名册残页！？」"

    show shiori surprised at pos_far_left, speaking_focus
    "我拾起那张焦黑的残页——正是刚刚归档的《焦黑的旧乐院名册残页》。"
    "正面赫然记录着官方强行压下的结案批注：《三年前深冬・旧钟楼偏殿失火，仅毁部分旧谱，无人员伤亡，永久封存》。"
    "然而当我翻转纸背，凑近烛火细看时，一行被炭笔压印在纸背纤维深处的古老字迹，令我浑身血液瞬间冻结——"

    voice "audio/voice/shiori/v0078_shiori.ogg"
    shiori "「背面有五个十三年前的幼童姓氏缩写……白鹭、月咏、黑曜、雾岛、绯樱……那不正是我们五个人吗！？」"
    voice "audio/voice/shiori/v0079_shiori.ogg"
    shiori "「而在我们五个人的名字最上方，还有一行被人用墨水狠狠划去的禁忌名称——」"

    show shiori determined at pos_far_left
    voice "audio/voice/shiori/v0080_shiori.ogg"
    shiori "「——『第零声部』！」"

    show kanade worried at pos_center, tremor_anxious
    voice "audio/voice/kanade/v0081_kanade.ogg"
    kanade "「十、十三年前……？不可能，我们十三年前才只有三四岁，怎么可能早就一起在圣塞西莉亚……」"

    show saya surprised at pos_left
    voice "audio/voice/saya/v0082_saya.ogg"
    saya "「三年前那场旧钟楼大火……果然不是意外……」"

    show rion crying at pos_far_right
    voice "audio/voice/rion/v0083_rion.ogg"
    rion "「……请别再读下去了。要是去翻古谱档案阁的旧卷，火焰……一定会再次烧起来的。」"

    "璃音颤抖的哭腔消散在空旷的审判厅里，如同对明日惨剧的精准预言。"
    "审诗天平缓缓归于死寂，窗外的暴风雪越发狂暴。第一夜的假面已然碎裂，而真正被烈焰掩埋的十三年前原罪，正从灰烬深处缓缓睁开双眼。"

    hide shiori
    hide saya
    hide rin
    hide rion
    hide kanade
    scene bg_black with curtain_night

    $ unlock_chapter("act2")
    jump ngp_tea_parlor_start
