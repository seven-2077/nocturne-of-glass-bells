## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 二周目终章 True End+《终夜之外・外海的第七声钟鸣》与四位少女独立完整后日谈
## 包含入口：label ending_true_ngp_beyond / label epilogue_hub / epilogue_saya / rin / rion / kanade

default epilogues_read_session = []

## ============================================================================
## 一、 TRUE END+：《终夜之外・外海的第七声钟鸣》
## ============================================================================
label ending_true_ngp_beyond:
    stop music fadeout 0.6
    $ unlock_chapter("ngp_true_beyond")
    $ unlock_chapter("epilogues_collection")
    $ set_scene_meta(location="钟楼顶端 · 逆写总谱共鸣", time_str="01:15", chapter_title="True End+ · 终夜之外")

    play music bgm_dawn_true fadein 1.4 if_changed
    scene bg_belfry_top with flash_glass
    show gold_dust_overlay
    show shard_float_overlay

    play sound sfx_prism_activate
    show shiori holding_fork at enter_center, speaking_focus

    "狂暴的暴风雪在百米高塔之巅肆意翻卷，可此刻立于苍穹琉璃主钟之下的我，胸腔里却前所未有地滚烫、完整而平静。"
    "不再有割裂的痛楚，也不再有必须留一人在黑暗中守门的遗憾——在我掌心高举的纯银音叉周围，那道曾独自哭泣了十三年的冰蓝镜面余光，正化作温暖澄澈的银色光环，与我的脉搏同频震荡！"

    show shiori awaken at pos_center, heartbeat_zoom
    voice "audio/voice/shiori/v0254_shiori.ogg"
    shiori "「各位，把你们手里的乐谱翻到克莱因首席与『另一个我』共同写下的那一页——《镜面逆写绝响总谱》！」"
    voice "audio/voice/shiori/v0255_shiori.ogg"
    shiori "「这一次，我们不是要硬撼主钟的吸魂力，而是要以五重反向消谐加上水压管风琴的低频托底，把十三年前凝固在钟里的火焰与泪水，温柔地解放成破晓！」"

    show shiori awaken as mirror_echo at pos_far_left, breath_idle
    voice "audio/voice/mirror_shiori/v0256_mirror_shiori.ogg"
    mirror_shiori "「……嗯。这一次，换我站在你身旁，陪你一起敲下真正属于生者的第一拍！」"

    "黑曜凛嘴角扬起一抹骄傲至极的弧度，一脚踩下通往地底水压管风琴厅的黄铜联动踏板！"

    play sound sfx_gavel
    "——轰隆隆！！"
    "深埋在海崖百米之下的巨型水压管风琴厅轰然响应！海潮涌动推动数十根青铜巨管齐齐吹响雄浑圣洁的深海低音，沿着隐藏在玄武岩塔身内的共鸣管道直冲苍穹，稳稳托住了整座即将崩裂的塔楼！"

    hide mirror_echo with dissolve
    show rin soft_smile at pos_left, speaking_focus
    voice "audio/voice/rin/v0257_rin.ogg"
    rin "「水压管风琴反向阻尼锁死完毕！频率误差零点零零赫兹——全员跟上白鹭栞的银音叉！」"

    play sound sfx_bell_5
    show kanade bright_smile at pos_far_right, speaking_focus
    voice "audio/voice/kanade/v0258_kanade.ogg"
    kanade "「绯樱奏，大提琴全新 A 弦全开——把这十三年的黑夜全都烧暖吧！」"

    play sound sfx_bell_4
    show rion resolved at pos_right, speaking_focus
    voice "audio/voice/rion/v0259_rion.ogg"
    rion "「雾岛璃音，银月竖琴逆写琶音——愿所有被遗忘的哭声，此刻都得到安息！」"

    play sound sfx_bell_2
    show saya gentle_smile at pos_far_left, speaking_focus
    voice "audio/voice/saya/v0260_saya.ogg"
    saya "「月咏纱夜，女高音破晓圣咏——致敬克莱因首席十三年的守望，也致敬永不分离的我们！」"

    play sound sfx_bell_1
    show shiori awaken at pos_center, speaking_focus
    voice "audio/voice/shiori/v0261_shiori.ogg"
    shiori "「白鹭栞，双影合一・第零声部全频解放——奏响《终夜之外的破晓和弦》！！」"

    hide rin
    hide kanade
    hide rion
    hide saya
    hide shiori

    play sound sfx_bell_correct
    with flash_glass
    with vpunch

    "六道截然不同、却在逆写总谱指引下严丝合缝交织的绚丽光波，化作一道贯穿天地的七彩极光直冲巨大钟腔！"
    "令人屏息的奇迹发生了——"
    "那口散发着冰冷威压的苍穹琉璃主钟，竟没有像暴走时那样发出刺耳尖叫，反而发出了一声仿佛沉睡百年终于解脱般的、无比温润清越的长鸣！"

    play sound sfx_glass_shatter
    with dawn_fade

    "钟身上密布的猩红裂纹在金色朝阳破云而出的刹那悄然融化。巨大的琉璃主钟寸寸绽放，化作亿万片晶莹温暖、毫无棱角的彩虹琉璃雪屑，乘着骤然变暖的海风飘向初升的朝霞！"
    "十三年的「无声之冬」，十三年的「苍穹赤火」残响，在这一刻彻底画上了无憾的句点。"

    ## --- 一周后：重逢新生音乐会（CG11） ---
    scene bg_black with dawn_fade
    hide shard_float_overlay
    $ set_scene_meta(location="琉璃大礼拜堂 · 重逢音乐会", time_str="10:00", chapter_title="True End+ · 终夜之外")
    pause 0.6

    scene bg_chapel_day with dawn_fade
    show gold_dust_overlay

    "七日之后。"
    "封锁蚀声海崖的极寒结晶雪雾早已消散得无影无踪，连修院外墙积压数尺的坚冰，也在久违的冬末暖阳下化作叮咚作响的清泉。"
    "经过数日静养，从融化的地下共鸣玻璃棺中平安苏醒的克莱因首席，终于脱下沾染寒霜的旧大衣，换上了一身洁白镶金的正式礼服，重新踏上了大礼拜堂高耸的红木指挥台。"

    $ unlock_cg("cg_11_epilogue_concert")
    scene cg_11_epilogue_concert with prism_dissolve
    pause 1.0

    "暖金色的晨光穿过重新修补的彩绘玫瑰窗，在黑曜石地板上铺开一片流光溢彩的斑斓织锦。"
    "礼拜堂内不再是为了讨好残酷律令的七夜献祭——台下坐满赶来重逢的修女与重返海崖的乐院师友，而舞台中央，五位少女乐师在阳光下并肩而立。"

    voice "audio/voice/klein/v0262_klein.ogg"
    klein "『各位……这十三年来，我一直梦着有朝一日，能不是为了压制诅咒、而是纯粹为了庆祝你们鲜活的青春，替你们挥下这一棒。』"
    voice "audio/voice/klein/v0263_klein.ogg"
    klein "『纱夜、凛、璃音、奏……还有终于找回完整灵魂的白鹭栞。准备好了吗？让我们奏响圣塞西莉亚新生后的第一首乐章——《终夜之外的第五和弦》！』"

    "克莱因首席眼眶微红，却绽放出十三年来最明朗灿烂的微笑。她手中崭新的纯银指挥棒凌空划出一道优美的弧线——"
    "大提琴温暖奔涌，竖琴如晨露清脆，管风琴庄严而不再沉重，女高音宛如振翅冲向蓝天的白鸽，而我手中的纯银音叉轻轻一振，为整场重逢音乐会定下了最澄净、最自由的基音！"

    "我的「视音症」并没有消失，但它早已不再是带来头痛与孤立的诅咒。"
    "此刻在我眼中，整座大礼拜堂流淌着金色、绯红、暖琥珀、薰衣草紫与冰蓝交织的璀璨星河——那是所有真心相爱、彼此救赎的灵魂共振出的世间最美色彩。"

    ## --- 破晓融雪中庭重聚（bg_dawn_courtyard） ---
    $ set_scene_meta(location="晨曦融雪修院中庭", time_str="14:30", chapter_title="True End+ · 破晓中庭")
    scene bg_dawn_courtyard with dawn_fade
    show gold_dust_overlay

    "音乐会落幕后的午后，五位少女手挽着手走出了礼拜堂，来到久违沐浴在暖阳下的修院中庭。"
    "原本在雪雾中枯萎冻结的蔷薇拱门，竟然奇迹般地褪去了厚霜，在融雪滋润的枝头绽开了一簇簇娇艳欲滴的暗红冬玫瑰。"

    show saya gentle_smile at pos_far_left, speaking_focus
    voice "audio/voice/saya/v0264_saya.ogg"
    saya "「真不可思议……大家快看，去年冬至前冻伤的玫瑰花苞，居然在今天的太阳下全开了呢。」"

    show kanade bright_smile at pos_far_right, speaking_focus
    voice "audio/voice/kanade/v0265_kanade.ogg"
    kanade "「那当然啦！连十几年的冰雪牢笼都被我们五个轰碎了，区区寒冬怎么可能拦得住春天嘛！对了，克莱因首席说今天晚上厨房特批烤苹果派和热红酒果汁，咱们待会儿可得好好庆祝一场！」"

    show rin smirk at pos_left, speaking_focus
    voice "audio/voice/rin/v0266_rin.ogg"
    rin "「哼，某人刚才在台下谢幕时哭得差点把大提琴琴箱都淹了，现在一提苹果派倒是立刻恢复原状了呢。」"

    show kanade blush at pos_far_right, speaking_focus
    voice "audio/voice/kanade/v0267_kanade.ogg"
    kanade "「喂喂小凛！你不也在后台偷偷用袖子擦眼泪被我撞见了吗！不许揭人老底呀！」"

    show rion blush at pos_right, speaking_focus
    voice "audio/voice/rion/v0268_rion.ogg"
    rion "「呵呵……能像这样听着你们在阳光底下吵吵闹闹，比读完古谱阁里所有的诗篇都要幸福呢。」"

    show shiori smile at pos_center, speaking_focus
    voice "audio/voice/shiori/v0269_shiori.ogg"
    shiori "「嗯。以后每个冬天、每个春天，我们都还有无数个这样吵闹又温暖的午后。」"

    hide saya
    hide kanade
    hide rin
    hide rion
    hide shiori
    hide gold_dust_overlay

    ## --- 宏大续篇衍生彩蛋（Episode II Hook：雪港旧栈桥） ---
    $ set_scene_meta(location="蚀声海崖 · 破晓雪港栈桥", time_str="16:40", chapter_title="True End+ · 外海的第七声钟鸣")
    play music bgm_title fadein 1.5 if_changed
    scene bg_snow_harbor_pier with curtain_night
    show gold_dust_overlay

    "傍晚时分，微暖的海风驱散了断崖下最后一缕残雾。五人并肩漫步至早已解冻的雪港旧栈桥，听着久违的碧蓝海浪拍打礁石，发出清脆而富有生命力的哗哗声。"
    "就在此时，一阵略显急促的晚潮拍上木栈桥底层的石阶，随着退去的白色浪花，滚落出一枚通体由防锈海银打造的细长密封漂流信筒——"

    play sound sfx_evidence_get
    show shiori surprised at enter_left, speaking_focus
    show rin serious at enter_right, dimmed_idle

    "我弯腰拾起那枚尚带着海水微凉咸味的银色信筒。刚看清筒口那枚暗蓝色防潮火漆印章的刹那，我的瞳仁骤然一缩！"

    voice "audio/voice/shiori/v0270_shiori.ogg"
    shiori "「大家快看这枚火漆印……七颗星辰环绕着一枚纯银音叉——这和我们在旧铸钟坊废墟里找到的《外海七钟楼封蜡》，一模一样！」"

    show rin serious at pos_right, speaking_focus
    voice "audio/voice/rin/v0271_rin.ogg"
    rin "「什么！？怎么会有外海的漂流信筒正好顺着洋流漂到蚀声海崖来？快拧开看看里面写着什么！」"

    play sound sfx_page_turn
    "我拧开精密的螺纹银盖，抽出一张用特殊防水羊皮纸誊写的乐谱加密信笺。纸页展开的瞬间，我右眼的视音症竟隐约捕捉到了从遥远海平线另一端跨越数百海里传来的、极其微弱却整齐划一的六道低频钟鸣！"

    "纸笺之上，以优雅而急迫的古典花体字写着一段令人血液沸腾的密文——"

    bell_decree "『致亲手击碎「第七号苍穹琉璃钟」的调律者与五重奏少女们：』"
    bell_decree "『当你们读到这封信时，圣塞西莉亚的雪雾已然散尽。但请切记——蚀声海崖从来只是「外海七座共振钟楼」最外围的序曲。』"
    bell_decree "『远方迷雾海域的六座孤岛之上，第一至第六号古老共鸣钟楼已感应到第七号钟的崩解，正于深冬海底次第苏醒。风潮既起，若无真正懂得以心跳重写乐谱的调律者扬帆远航……下一次无声之冬，将吞没整片外海。』"
    bell_decree "『——静候诸君于「第一航路 · 雾汐钟塔」再会。』"

    show rion surprised at pos_far_right, speaking_focus
    voice "audio/voice/rion/v0272_rion.ogg"
    rion "「外海……还有另外六座沉睡的共振钟楼！？」"

    show saya neutral at pos_far_left, speaking_focus
    voice "audio/voice/saya/v0273_saya.ogg"
    saya "「原来圣塞西莉亚的第七号钟，真的只是一个更大乐章的起点啊……」"

    show kanade bright_smile at enter_center, speaking_focus
    voice "audio/voice/kanade/v0274_kanade.ogg"
    kanade "「那有什么好怕的呀！既然我们五个连守了十三年的苍穹主钟都能敲成满天星尘，区区外海那六座破钟楼，咱们迟早乘着白帆一栋一栋全都去给它们重新调音！」"

    show rin smirk at pos_right, speaking_focus
    voice "audio/voice/rin/v0275_rin.ogg"
    rin "「哼，真是个不知天高地厚的提议……不过，如果克莱因首席愿意批准乐院的远航考察船，我倒是很想见识见识其他六座钟楼的古代机械构造。」"

    "夕阳在辽阔无垠的海面上铺开一条碎金般的航道。遥远的天海交界处，隐约浮现出几道云雾缭绕的神秘群岛剪影。"
    "我收好银色信筒，抬头望向身旁眼眸闪亮的月咏纱夜、黑曜凛、雾岛璃音与绯樱奏，唇角扬起一抹既清冽又充满期待的微笑。"

    show shiori smile at pos_left, speaking_focus
    voice "audio/voice/shiori/v0276_shiori.ogg"
    shiori "「嗯。但在我们真正扬帆启程前往外海之前——先好好享受属于圣塞西莉亚的这个破晓之春吧。」"

    $ unlock_epilogue("true_plus")
    $ unlock_ending("true_ngp_beyond")

    hide shiori
    hide rin
    hide rion
    hide saya
    hide kanade
    hide gold_dust_overlay

    scene bg_black with dawn_fade
    centered "{size=+14}{color=#7CE8FF}TRUE END+{/color}{/size}\n\n{size=+10}{color=#F2D48E}《终夜之外・外海的第七声钟鸣》{/color}{/size}\n\n{color=#D4D8E4}「第七号钟的余音已经归于破晓，而通往外海六座沉睡钟楼的崭新航程，正等待着五位少女扬帆起航。」{/color}\n\n{size=-2}{color=#7CE8FF}✦ Loop III 鉴赏全权限与全部五篇里侧手记已解锁 · 即将进入四位少女独立完整后日谈！{/color}{/size}"
    pause 1.8

    jump epilogue_hub


## ============================================================================
## 二、 四位少女独立完整后日谈选择枢纽（Epilogue Hub）
## ============================================================================
label epilogue_hub:
    stop music fadeout 0.8
    $ unlock_chapter("epilogues_collection")
    $ set_scene_meta(location="晨曦融雪修院中庭 · 后日谈", time_str="15:00", chapter_title="后日谈 · 破晓之后的故事")

    play music bgm_daily_snow fadein 1.4 if_changed
    scene bg_dawn_courtyard with dawn_fade
    show gold_dust_overlay

    "无声之冬已经彻底远去。融雪过后的圣塞西莉亚乐院沐浴在清透温暖的阳光下，连海崖吹来的微风都带着淡淡的蔷薇与松香气息。"
    "在这段珍贵而静谧的破晓假日里，四位少女各自有着想单独与我分享的新生时刻——"

label epilogue_hub_loop:
    scene bg_dawn_courtyard with dissolve
    show gold_dust_overlay
    play music bgm_daily_snow fadein 1.0 if_changed
    $ set_scene_meta(location="晨曦融雪修院中庭 · 后日谈", time_str="15:00", chapter_title="后日谈 · 四少女独立物语")

    "阳光正好，风声温柔。此刻，我想先去赴谁的午后之约？"

    menu:
        "月咏 纱夜后日谈《褪下黑纱的晨曦蔷薇》（已读）" if "saya" in epilogues_read_session:
            call epilogue_saya
            jump epilogue_hub_loop
        "月咏 纱夜后日谈《褪下黑纱的晨曦蔷薇》" if "saya" not in epilogues_read_session:
            $ epilogues_read_session = list(epilogues_read_session) + ["saya"]
            call epilogue_saya
            jump epilogue_hub_loop

        "黑曜 凛后日谈《不再倒数的双人怀表》（已读）" if "rin" in epilogues_read_session:
            call epilogue_rin
            jump epilogue_hub_loop
        "黑曜 凛后日谈《不再倒数的双人怀表》" if "rin" not in epilogues_read_session:
            $ epilogues_read_session = list(epilogues_read_session) + ["rin"]
            call epilogue_rin
            jump epilogue_hub_loop

        "雾岛 璃音后日谈《留给明日的半个梦与新史》（已读）" if "rion" in epilogues_read_session:
            call epilogue_rion
            jump epilogue_hub_loop
        "雾岛 璃音后日谈《留给明日的半个梦与新史》" if "rion" not in epilogues_read_session:
            $ epilogues_read_session = list(epilogues_read_session) + ["rion"]
            call epilogue_rion
            jump epilogue_hub_loop

        "绯樱 奏后日谈《海风、新弦与向阳的低音》（已读）" if "kanade" in epilogues_read_session:
            call epilogue_kanade
            jump epilogue_hub_loop
        "绯樱 奏后日谈《海风、新弦与向阳的低音》" if "kanade" not in epilogues_read_session:
            $ epilogues_read_session = list(epilogues_read_session) + ["kanade"]
            call epilogue_kanade
            jump epilogue_hub_loop

        "结束破晓假日，返回主菜单（可于【乐章回溯】随时重温）":
            hide gold_dust_overlay
            scene bg_black with dawn_fade
            centered "{color=#F2D48E}感谢演奏《琉璃钟楼的终夜审诗》{/color}\n\n{color=#B8E0F6}愿每一颗勇敢共振的心跳，都能在漫长冬夜后迎来属于自己的破晓。{/color}"
            pause 1.6
            stop music fadeout 2.0
            return


## ============================================================================
## 独立后日谈 1：月咏纱夜《褪下黑纱的晨曦蔷薇》
## ============================================================================
label epilogue_saya:
    $ unlock_epilogue("saya")
    $ unlock_diary("diary_saya")
    $ set_scene_meta(location="晨曦融雪中庭 · 玫瑰花架", time_str="15:15", chapter_title="后日谈 · 月咏纱夜")

    scene bg_dawn_courtyard with curtain_night
    show gold_dust_overlay
    play music bgm_moonlight_bond fadein 1.4 if_changed

    "午后的斜阳将融雪中庭的石板路晒出淡淡的温热。"
    "月咏纱夜正独自站在铁艺玫瑰拱门之下，手里提着一把银色小花剪，细致地修剪着被早春冰雪压弯的暗红蔷薇嫩枝。"
    "最令我微微一怔的是——她今日没有披那件宛如修道院丧服般沉重的半透明黑纱斗篷，左腕上也彻底摘掉了缠绕整整三年的黑色蕾丝护腕。"
    "那道淡粉色的陈旧烫伤疤痕暴露在毫无保留的金色阳光之下，却丝毫不显狰狞，反倒像一枚洗尽铅华后的温柔勋章。"

    show saya gentle_smile at enter_right, speaking_focus
    show shiori smile at enter_left, dimmed_idle

    voice "audio/voice/saya/v0277_saya.ogg"
    saya "「呀，栞，你来得正好。刚剪下两支开得最饱满的冬蔷薇，正想着插进礼拜堂新换的水晶花瓶里呢。」"

    show shiori smile at pos_left, speaking_focus
    show saya gentle_smile at pos_right, dimmed_idle
    voice "audio/voice/shiori/v0278_shiori.ogg"
    shiori "「纱夜学姐今天……没有戴黑蕾丝护腕呢。」"

    show saya blush at pos_right, speaking_focus
    "纱夜微微垂眸看了看自己光洁白皙的左腕，修长的指尖轻轻抚过那道淡粉色旧痕，唇角泛起一丝释然而柔和的羞赧笑意。"
    voice "audio/voice/saya/v0279_saya.ogg"
    saya "「嗯……其实每天早上梳妆时，手还是会习惯性地去摸抽屉里的护腕。可是只要想起你在审诗厅和那个雪夜里对我说的话，就觉得再把它藏在黑暗里，未免太对不起这份好不容易等来的黎明了。」"

    show saya neutral at pos_right
    voice "audio/voice/saya/v0280_saya.ogg"
    saya "「三年前没能挡住偏殿的大火，十三年前在浓烟里松开了你的手……我曾以为自己这辈子都要靠克己复礼和默默赎罪来偿还，直到现在才明白，真正的赎罪从来不是折磨自己，而是替大家好好活在阳光下。」"

    "她牵起我的手，带着我缓缓走进此刻洒满暖阳的琉璃大礼拜堂。"

    hide saya
    hide shiori
    scene bg_chapel_day with dissolve
    show gold_dust_overlay

    "没有了子夜的诡谲阴冷，白昼的大礼拜堂宛如一座被彩虹包裹的透明圣殿。克莱因首席留下的红木指挥台边，新插上的暗红蔷薇散发着清雅幽香。"

    show saya gentle_smile at enter_right, speaking_focus
    show shiori neutral at enter_left, dimmed_idle

    voice "audio/voice/saya/v0281_saya.ogg"
    saya "「栞，克莱因首席今早问我，今年夏天圣歌队受邀去大陆南岸音乐厅交流演出时，要不要带着我们五人新写的《第五和弦》作为压轴曲目。」"
    voice "audio/voice/saya/v0282_saya.ogg"
    saya "「可我只有一个小小的私心——」"

    show saya blush at pos_right
    voice "audio/voice/saya/v0283_saya.ogg"
    saya "「如果在巡演开始之前，或者将来要去外海寻找另外六座钟楼的漫长旅途里，我偶尔还是会忍不住紧张、忍不住想要独自扛下重担……栞，你可以像那天晚上一样，毫不客气地敲醒我、牵住我的左手吗？」"

    show shiori blush at pos_left, speaking_focus
    voice "audio/voice/shiori/v0284_shiori.ogg"
    shiori "「当然。不仅如此——学姐，闭上眼睛一下。」"

    show saya surprised at pos_right
    voice "audio/voice/saya/v0285_saya.ogg"
    saya "「哎？闭上眼睛？」"

    "纱夜虽然有些不解，却依然无比信任地轻轻合上了深绯色的双眸，长长的乌黑睫毛在阳光下投落温柔的剪影。"
    "我从袖袋中取出一根用银白丝线新编成的细巧流苏腕绳——中央坠着一枚小巧精致的纯银白鹭羽饰——轻柔地系在了她曾受过伤的左腕上。"

    show saya blush at pos_right, speaking_focus
    voice "audio/voice/saya/v0286_saya.ogg"
    saya "「这是……银白鹭的腕饰？栞，你什么时候偷偷编好的？」"

    show shiori smile at pos_left, speaking_focus
    voice "audio/voice/shiori/v0287_shiori.ogg"
    shiori "「昨天晚上请教了璃音和奏，手忙脚乱编了整整两个小时才勉强成形。以前那条黑蕾丝发带，学姐替我保管了十三年；现在换这只小白鹭系在你的左腕上，替我时时刻刻提醒你——从今往后，你再也不是一个人。」"

    show saya crying at pos_right, speaking_focus
    "圣歌队首席深绯色的眼眶微微泛红，却笑得比礼拜堂穹顶透下的任何一缕圣光都要动人。她缓缓伸出双臂，将我轻轻拥进带着蔷薇清香的温暖怀抱，在我耳畔用近乎无伴奏圣咏般轻柔的语调低声起誓——"

    show saya gentle_smile at pos_right
    voice "audio/voice/saya/v0288_saya.ogg"
    saya "「谢谢你，我最珍贵的白鹭栞。无论去大陆南岸，还是去迷雾重重的外海七钟楼……我的歌声，永远只为你与大家而鸣。」"

    "{color=#E05A78}✦ 已解锁月咏纱夜独立后日谈《褪下黑纱的晨曦蔷薇》与里侧手记！{/color}"
    hide saya with dissolve
    hide shiori with dissolve
    hide gold_dust_overlay
    return


## ============================================================================
## 独立后日谈 2：黑曜凛《不再倒数的双人怀表》
## ============================================================================
label epilogue_rin:
    $ unlock_epilogue("rin")
    $ unlock_diary("diary_rin")
    $ set_scene_meta(location="青铜齿轮钟室 · 暖阳工坊", time_str="15:30", chapter_title="后日谈 · 黑曜凛")

    scene bg_clockwork_room with curtain_night
    show gold_dust_overlay
    play music bgm_moonlight_bond fadein 1.4 if_changed

    "失去苍穹琉璃主钟那股沉重压迫感之后，青铜齿轮钟室里终年不散的寒气也随之消散大半。午后的阳光从高处开启的通风天窗倾泻而下，照亮空气中慢悠悠旋转的金色微尘。"
    "推开铁铆木门时，正听见清脆悦耳的金属敲击声——黑曜凛正踩着梯子，干脆利落地将那几组曾用于触发「审诗倒计时」的古老棘轮一个个拆了下来。"

    show rin smirk at enter_right, speaking_focus
    show shiori smile at enter_left, dimmed_idle

    voice "audio/voice/rin/v0289_rin.ogg"
    rin "「哟，正主来了啊。站稳了别踩到地上的黄铜螺丝——我刚把那套烦人的律令擒纵机关彻底拆成废铁，顺手把五枚琉璃悬钟重新挂接上了正常报时轴。」"
    show rin neutral at pos_right
    voice "audio/voice/rin/v0290_rin.ogg"
    rin "「以后每天清晨六点和黄昏六点，这五枚悬钟就会自动轮流敲响一段柔和的五声报时和弦。再也不会有什么见鬼的第十三声裂音了。」"

    show shiori smile at pos_left, speaking_focus
    show rin neutral at pos_right, dimmed_idle
    voice "audio/voice/shiori/v0291_shiori.ogg"
    shiori "「辛苦你了，凛。对了……你之前为了修复克莱因首席的留声铜筒，把自己的黄铜怀表拆掉了，现在没有怀表在手边，会不会很不习惯？」"

    show rin surprised at pos_right
    voice "audio/voice/rin/v0292_rin.ogg"
    rin "「哈？你怎么还记着那点芝麻绿豆的小事啊……」"
    show rin blush at pos_right, speaking_focus
    voice "audio/voice/rin/v0293_rin.ogg"
    rin "「其实、其实我昨晚在制琴工坊借了他们的细木锉和银焊枪，已经重新组装好一只新表壳了！走吧，跟我去工坊一趟，有件『机械防误差测试品』必须由你本人验收才行。」"

    hide rin
    hide shiori
    scene bg_violin_atelier with dissolve
    show gold_dust_overlay

    "走进飘满冷杉木屑与温暖松香的旧日制琴工坊，橡木长桌正中铺着一块墨蓝色天鹅绒布。绒布之上，静静躺着两枚成对打造的精致青铜银嵌怀表——"
    "其中一枚是凛惯常喜爱的经典罗马刻度机械怀表；而另一枚的银色表盖打开后，里面竟然没有秒针，而是巧妙地镶嵌着一枚微缩高音音叉与一枚冰蓝色的迷你琉璃星盘！"

    show shiori surprised at enter_left, speaking_focus
    show rin blush at enter_right, dimmed_idle

    voice "audio/voice/shiori/v0294_shiori.ogg"
    shiori "「这是……凛你通宵替我做的？打开表盖就能当作便携调音匣使用吗！？」"

    show rin blush at pos_right, speaking_focus
    voice "audio/voice/rin/v0295_rin.ogg"
    rin "「咳！别、别自作多情啊白鹭栞！我只是考虑到以后如果真要按那封漂流信筒的线索去外海考察其他六座钟楼，海风湿气重，你那枚旧银音叉直接别在胸口容易受潮偏移频率！」"
    show rin annoyed at pos_right
    voice "audio/voice/rin/v0296_rin.ogg"
    rin "「而且……而且两只表的发条是用同一根蓝钢弹簧一分为二绕出来的！只要我这边上紧发条，你的音叉匣里就会同步发出极其微弱的 440Hz 共振提示音……」"

    "她说完后才猛然意识到这句话听起来简直像某种极其直白的私密羁绊誓言，冷傲的机械钟表匠瞬间连纤细的脖颈都染上了一片绯红，慌忙拉低了肩斗篷领口。"

    show rin vulnerable at pos_right
    voice "audio/voice/rin/v0297_rin.ogg"
    rin "「……总之，就是为了防止你再像十三年前那样，一个人悄无声息地跑到我看不见的地方逞强！要是哪天你敢一个人遇险不叫我，我这边的怀表就会立刻察觉频率断联，就算跨过整片外海我也会把你揪回来的！」"

    show shiori blush at pos_left, speaking_focus
    "在我的视音视野里，凛此刻那段语无伦次的傲娇宣言，正泛着比工坊里最灿烂的夕阳还要滚烫纯粹的琥珀金光晕。"
    "我忍不住轻轻笑出声，小心翼翼地将那枚精致的银蓝音叉怀表贴近心口，同时伸手替她拂去颊边沾着的一星极细的木屑。"

    show shiori smile at pos_left
    voice "audio/voice/shiori/v0298_shiori.ogg"
    shiori "「好。这件机械防误差测试品，我打满分。从今天开始，我们的发条就永远同步走下去吧，黑曜凛。」"

    show rin soft_smile at pos_right, speaking_focus
    voice "audio/voice/rin/v0299_rin.ogg"
    rin "「……哼。既然你这么识货，那这杯刚泡好的伯爵红茶就赏你一半吧。以后走慢半拍也没关系——反正时间多得很，我们慢慢校准。」"

    "{color=#E6B86A}✦ 已解锁黑曜凛独立后日谈《不再倒数的双人怀表》与里侧手记！{/color}"
    hide rin with dissolve
    hide shiori with dissolve
    hide gold_dust_overlay
    return


## ============================================================================
## 独立后日谈 3：雾岛璃音《留给明日的半个梦与新史》
## ============================================================================
label epilogue_rion:
    $ unlock_epilogue("rion")
    $ unlock_diary("diary_rion")
    $ set_scene_meta(location="古谱档案阁 · 新生书塔", time_str="16:00", chapter_title="后日谈 · 雾岛璃音")

    scene bg_archive_library with curtain_night
    show gold_dust_overlay
    play music bgm_moonlight_bond fadein 1.4 if_changed

    "古谱档案阁里曾经令人窒息的焦黑烟气已经彻底散去。修院的木匠们连日抢修，用带着淡雅清香的新雪松木替换了坍塌的螺旋书架；被火燎焦却幸存下来的古老羊皮乐谱，此刻正一卷卷摊在长桌上接受微风与阳光的晾晒。"
    "雾岛璃音穿着一身浅薰衣草色针织披肩，正伏在窗边橡木桌前，握着一支雪白的鹅毛笔，在一本崭新的象牙白皮面大典上认真书写着什么。"

    show rion reading at enter_right, dimmed_idle
    show shiori neutral at enter_left, speaking_focus

    voice "audio/voice/shiori/v0300_shiori.ogg"
    shiori "「璃音，是在修复那天从火海里救出来的《铸钟残录》吗？」"

    show rion surprised at pos_right, speaking_focus
    voice "audio/voice/rion/v0301_rion.ogg"
    rion "「啊，白鹭同学。……不，残录的焦页我已经封存进玻璃展柜里，作为警示后人的旧史保存好了。现在我正在写的，是圣塞西莉亚的《新乐院编年史》第一页哦。」"

    show rion mysterious_smile at pos_right
    voice "audio/voice/rion/v0302_rion.ogg"
    rion "「以前每当翻开古籍，满纸都是冰冷的献祭、沉默的冬雾与不许言说的禁忌……所以我想，既然旧的审诗已经彻底落幕，就应该有人用最温柔的笔触，把我们五个女孩互相牵紧双手、把克莱因首席从冰棺中唤回来的故事，一字不差地写下来。」"

    "我凑近书页，看见她清秀纤细的字迹在洁白纸面上宛如流动的竖琴音符，开篇标题写着：《致那夜响彻海崖的第五和弦与不再孤单的白鹭》。"

    show rion blush at pos_right, speaking_focus
    voice "audio/voice/rion/v0303_rion.ogg"
    rion "「唔……白鹭同学不要凑这么近偷看草稿呀，还没有润色完呢。走吧，书塔里墨水味太重，陪我去高塔的彩色琉璃露台看一眼晚霞好吗？」"

    hide rion
    hide shiori
    scene bg_stained_balcony with dissolve
    show gold_dust_overlay

    "夕阳的熔金穿过尖拱彩绘花窗，在观雪露台的石阶上铺开一片梦幻的紫罗兰与琥珀色光斑。曾经冰封死寂的大海此刻泛着温柔的鳞波，几只海鸥正迎着晚风盘旋鸣叫。"
    "雾岛璃音靠在彩绘石柱旁，怀里轻抱着便携凯尔特竖琴，银月发夹在落日余晖里泛起柔软的光泽。"

    show rion neutral at enter_right, speaking_focus
    show shiori smile at enter_left, dimmed_idle

    voice "audio/voice/rion/v0304_rion.ogg"
    rion "「白鹭同学还记得吗？在那个以为明天就会离别的雪夜里，我在档案阁窗台对你说过——如果黎明真的会来，能把你找回来的那半个梦，分我一点点吗？」"

    show shiori smile at pos_left, speaking_focus
    voice "audio/voice/shiori/v0305_shiori.ogg"
    shiori "「当然记得。现在我的两半灵魂都已经完整地回来了，而且再也不会被锁进冰冷的钟腔里了。」"

    show rion resolved at pos_right, speaking_focus
    "璃音轻轻拨响竖琴，一段空灵清越、却满载着春风暖意的崭新旋律在海风中荡漾开来。她的声音在我的视音视野里，不再是昔日随时会消散的脆弱薄雾，而是化作了澄澈璀璨的紫晶星河。"

    show rion blush at pos_right
    voice "audio/voice/rion/v0306_rion.ogg"
    rion "「这首曲子还没有正式定名，是我用你分给我的那半个梦写出来的……等将来我们真的乘船去往外海六座钟楼时，每解开一座沉睡的塔，我就替这首诗再添一段新的副歌。」"
    voice "audio/voice/rion/v0307_rion.ogg"
    rion "「所以呀，白鹭同学——不管前方的海域有多深、雾有多浓，请一定要一直走在能听见我竖琴声的距离里哦。」"

    show shiori blush at pos_left, speaking_focus
    voice "audio/voice/shiori/v0308_shiori.ogg"
    shiori "「嗯。我保证，无论走过多少片海，我右眼里最喜欢的色彩，永远都会留给璃音的诗与琴声。」"

    "微风拂过淡紫银色的发丝。露台之上，两道依偎在一起的少女剪影被晚霞拉得很长，仿佛真的把整片大海都写进了一首永不落幕的温柔长诗。"

    "{color=#C9A6F2}✦ 已解锁雾岛璃音独立后日谈《留给明日的半个梦与新史》与里侧手记！{/color}"
    hide rion with dissolve
    hide shiori with dissolve
    hide gold_dust_overlay
    return


## ============================================================================
## 独立后日谈 4：绯樱奏《海风、新弦与向阳的低音》
## ============================================================================
label epilogue_kanade:
    $ unlock_epilogue("kanade")
    $ unlock_diary("diary_kanade")
    $ set_scene_meta(location="破晓雪港栈桥 · 海风独奏", time_str="16:20", chapter_title="后日谈 · 绯樱奏")

    scene bg_snow_harbor_pier with curtain_night
    show gold_dust_overlay
    play music bgm_dawn_true fadein 1.4 if_changed

    "还没有走下通往旧栈桥的石阶，一阵奔放、滚烫、仿佛能把整片冬末海面都点燃的浑厚大提琴声，便乘着咸湿清爽的海风扑面而来！"
    "曾经被冰雪缆绳封死的木质古栈桥此刻洒满碎金般的夕阳。绯樱奏穿着干练优雅的酒红丝绒乐院礼服，高高束起的侧马尾在海风里肆意飞扬，正面对着波涛拍岸的辽阔大海忘情拉奏。"
    "她右手食指上那道暴雨夜被断弦划破的细小伤痕早已结痂淡去，全新的银缠 A 弦在阳光下跃动着耀眼的光芒。"

    show kanade bright_smile at enter_right, speaking_focus
    show shiori smile at enter_left, dimmed_idle

    "一曲终了，最后一个饱满昂扬的泛音久久盘旋在海鸥鸣叫的蔚蓝天际。绯樱奏敏捷地收弓转身，翠绿如琉璃般的眼瞳亮得宛如盛满了整片晴空！"

    voice "audio/voice/kanade/v0309_kanade.ogg"
    kanade "「哈哈！小栞！你听到刚才那段华彩乐段了吗？在大海面前拉大提琴，比闷在礼拜堂里畅快一万倍呀！」"

    show shiori smile at pos_left, speaking_focus
    show kanade bright_smile at pos_right, dimmed_idle
    voice "audio/voice/shiori/v0310_shiori.ogg"
    shiori "「听到了，从悬崖半腰就已经被你的音浪震撼到了。奏今天的琴声，就像一团完全不受任何枷锁束缚的太阳火光。」"

    show kanade gentle at pos_right, speaking_focus
    "奏抱着大提琴在我身旁坐下，双脚轻快地悬在栈桥木板边缘晃荡。海风吹起她的酒红长发，她从制服口袋里摸出一封已经撕成碎片的暗红火漆信封残片，笑着轻轻扬手洒向翻涌的海浪。"

    voice "audio/voice/kanade/v0311_kanade.ogg"
    kanade "「今天上午，铁桥通车后的第一班邮差来了。我给绯樱家的本宅寄出了一封正式断绝旧约的回信。」"
    show kanade neutral at pos_right
    voice "audio/voice/kanade/v0312_kanade.ogg"
    kanade "「我告诉他们：十三年前的罪孽不会再被谎言掩埋，我已经把所有证物和克莱因首席的证词一并递交给了外海乐院联盟。从今天起，绯樱奏不再是替家族维持虚伪荣光的提线木偶——我只是圣塞西莉亚的大提琴手，是你们四个人的同伴！」"

    show shiori determined at pos_left, speaking_focus
    voice "audio/voice/shiori/v0313_shiori.ogg"
    shiori "「奏……你真的非常了不起。敢于亲手斩断那条束缚了自己十八年的锁链，需要比拉断琴弦大上一百倍的勇气。」"

    show kanade blush at pos_right, speaking_focus
    voice "audio/voice/kanade/v0314_kanade.ogg"
    kanade "「嘿嘿，那还不是因为暴雨夜那个时候，小栞二话不说就紧紧抱住了哭得稀里哗啦的我嘛！要是没有小栞告诉我『家族的罪孽不属于你』，我大概到现在还缩在琴房角落里不敢抬头呢。」"

    show kanade playful at pos_right
    "她忽然俏皮地眨了眨翠绿眼眸，一把拉起我的右手，把沾着淡淡松香的温暖琴弓塞进我的掌心，另一只手则自然而然地覆上了我的手背。"

    voice "audio/voice/kanade/v0315_kanade.ogg"
    kanade "「来嘛来嘛！光让我一个人拉有什么意思，小栞也来试着拉一个最高音的破晓长音吧！把手放这里，感受琴箱里像心跳一样的震动——一、二、三！」"

    "随着她滚烫的手心带动琴弓缓缓滑过银弦，沉厚而温柔的共鸣瞬间穿透木质琴身，震得我整条手臂与胸腔都泛起一阵酥麻而幸福的暖流。"
    "海浪拍岸，浪花在金色斜阳里折射出万千璀璨的光屑。绯樱奏爽朗欢快的笑声混在大提琴悠扬的低音里，乘着海风飞向无边无际的远方。"

    show kanade bright_smile at pos_right, speaking_focus
    voice "audio/voice/kanade/v0316_kanade.ogg"
    kanade "「说好啦，小栞！等以后远航去外海那六座神秘钟楼的时候，不管遇到多大的暴风雨，只要你觉得冷、觉得孤单，我就立刻在你身边拉响这首海风大提琴——保证把全世界的乌云全都给你赶跑！」"

    show shiori smile at pos_left, speaking_focus
    voice "audio/voice/shiori/v0317_shiori.ogg"
    shiori "「一言为定。有奏这盏永远不会熄灭的烛火在，再漫长的寒夜，我也什么都不怕了。」"

    "{color=#FF7A8A}✦ 已解锁绯樱奏独立后日谈《海风、新弦与向阳的低音》与里侧手记！{/color}"
    hide kanade with dissolve
    hide shiori with dissolve
    hide gold_dust_overlay
    return
