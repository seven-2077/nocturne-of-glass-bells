## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 二周目核心长章：逆转回响序幕、旧铸钟坊废墟与镜面回响圣堂
## 包含入口：label ngp_start / label ngp_foundry_mirror_start

## ============================================================================
## 一、 二周目（NG+）专属开篇序幕：钟摆逆转 · 雪港旧栈桥
## ============================================================================
label ngp_start:
    stop music fadeout 0.8
    scene bg_black with curtain_night

    $ unlock_chapter("prologue")
    $ unlock_chapter("act1")
    $ set_scene_meta(location="蚀声海崖 · 雪港旧栈桥", time_str="23:25", chapter_title="二周目序章 · 逆转回响")

    ## 重置本轮周目探索进度，保留 current_loop (>= 2) 与 persistent 跨周目记录
    $ harmony = 100
    $ res_saya = 0
    $ res_rin = 0
    $ res_rion = 0
    $ res_kanade = 0
    $ evidence_list = []
    $ collected_evidence = []
    $ investigated_hotspots = {}
    $ bell_puzzle_solved = False
    $ synesthesia_solved = []
    $ synesthesia_hits = 0
    $ night_bond_choice = None
    $ last_trial_passed = True
    $ ngp_mirror_awakened = False
    $ tea_party_done = False

    centered "{size=+12}{color=#7CE8FF}LOOP II · 逆转回响{/color}{/size}\n\n{color=#F2D48E}「当钟摆向着昨日回荡，所有未被听见的哭声都将重见天日。」{/color}"
    pause 0.9

    play music bgm_title fadein 1.6 if_changed
    scene bg_snow_harbor_pier with curtain_night
    show snow_heavy_overlay
    show vignette_overlay
    play sound sfx_snow_wind

    "——刺骨的海风卷着碎冰，狠狠扑打在蚀声海崖最南端的木质旧栈桥上。"
    "断裂的铁链与缆绳在铅灰色浓雾中发出幽灵般的嘎吱轻响，尽头那盏孤零零的铁艺雾灯泛着冰冷昏黄的微光，照不穿三步之外翻涌的白色雪海。"
    "我站在覆满厚霜的旧栈桥尽头，暗蓝色的哥特长斗篷被狂风吹得猎猎翻飞。"

    show shiori gothic_cloak at enter_center, breath_idle

    voice "audio/voice/shiori/v0318_shiori.ogg"
    shiori "「……奇怪。刚才我分明还听见了黎明的海浪，或者……是琉璃崩裂的声响？」"

    "我缓缓低头，望向自己微微发颤的右手掌心。"
    "本该已经结束的「无声之冬」，不知为何竟然倒退回了第一夜子时之前。铁桥尚未彻底结死，礼拜堂的白烛刚刚点亮，而我的脑海里却残留着无数令人心脏抽痛的碎片画面——"
    "地下密室里冰封的克莱因首席、火海中死死护住残卷的璃音、暴雨夜拉断大提琴 A 弦泣不成声的奏、左腕藏着烫伤疤痕的纱夜，还有拆掉心爱怀表替我修复留声铜筒的凛。"

    play sound sfx_clock_13
    with flash_glass
    with vpunch

    "——咚……咔……"
    "就在这一刹那，头顶高崖之上，苍穹琉璃主钟的声波竟以一种彻底违背时间法则的方式自远方滚滚压来！"
    "不是从第一声敲向第十三声——而是从最尖锐凄厉的第十三声裂音开始，十二、十一、十……如同倒带旋转的留声铜筒，把漫天飘落的雪片硬生生定格在半空，逆向悬浮而起！"

    play sound sfx_prism_activate
    show shiori holding_fork at pos_center, speaking_focus

    "我本能地从斗篷内侧抽出随身的纯银音叉，横握在胸前。右眼中的菱形水晶高光骤然亮得宛如冰星！"
    "海雾深处，一道与我如出一辙、却仿佛隔着万丈深海冰层传来的轻柔女声，顺着音叉的微弱震颤直直钻进我的意识——"

    voice "audio/voice/mirror_shiori/v0319_mirror_shiori.ogg"
    mirror_shiori "『你听见了吗，另一个我？这一次的钟摆，为你倒转回了命运分岔的起点。』"
    voice "audio/voice/mirror_shiori/v0320_mirror_shiori.ogg"
    mirror_shiori "『上一轮的终点，终究还是藏着连审诗圆桌也未能触及的空白……十三年前炼制主钟的「旧铸钟坊废墟」、藏在断崖深处的「水压管风琴厅」、以及我独自守望了十三年的「镜面回响圣堂」。』"
    voice "audio/voice/mirror_shiori/v0321_mirror_shiori.ogg"
    mirror_shiori "『若你真的想把所有人都带出这片雪雾——这一次，别只满足于击碎主钟。来见我吧，在终夜降临之前。』"

    play sound sfx_heartbeat
    show shiori cold_glare at pos_center, speaking_focus

    voice "audio/voice/shiori/v0322_shiori.ogg"
    shiori "「……旧铸钟坊废墟……镜面回响圣堂……还有，外海之雾？」"
    "海浪仿佛回应般在峭壁下方发出了一声低沉而遥远的撞击。狂风骤然收束，定格在空中的雪片重新簌簌坠落，时间恢复了顺流。"
    "我知道，这不是幻觉。"
    "这是命运赐予我们的第二次机会——也是唯一一次，能够真正解开「镜中之栞」心结、寻回全部十三年前真相、让五位少女与克莱因首席彻底无憾重逢的「逆转回响」乐章！"

    show shiori determined at pos_center
    voice "audio/voice/shiori/v0323_shiori.ogg"
    shiori "「等着我。无论是十三年前炉火里的真相，还是被留在镜子另一侧的你——这一次，我一个都不会丢下。」"

    "{color=#7CE8FF}✦ 二周目（NG+）隐藏真线已激活：本章之后将在幕间茶会与第二幕深夜私语后，自动解锁专属探索《旧铸钟坊废墟与镜面回响圣堂》！{/color}"

    hide shiori with dissolve
    hide snow_heavy_overlay
    hide vignette_overlay
    scene bg_black with curtain_night

    jump act1_start


## ============================================================================
## 二、 二周目专属核心长章：旧铸钟坊废墟、水压管风琴厅与镜面回响圣堂
## ============================================================================
label ngp_foundry_mirror_start:
    stop music fadeout 0.9
    scene bg_black with curtain_night

    $ unlock_chapter("ngp_foundry_mirror")
    $ set_scene_meta(location="旧铸钟坊废墟", time_str="23:40", chapter_title="二周目核心 · 旧铸钟坊与镜面圣堂")

    centered "{size=+10}{color=#7CE8FF}二周目核心 · 旧铸钟坊与镜面圣堂{/color}{/size}\n\n{color=#F2D48E}NG+ Core : The Charred Bell Foundry & Sanctum of Mirrors{/color}"
    pause 0.7

    play music bgm_investigation fadein 1.4 if_changed
    scene bg_bell_foundry_ruin with curtain_night
    show shard_float_overlay
    show vignette_overlay

    "就在终夜审诗的律令钟声敲响前的最后二十分钟，我披上厚重的深蓝哥特斗篷，带着黑曜凛与雾岛璃音，借着二周目逆转钟摆留下的强烈既视感，撬开了钟楼东南侧断崖底部一扇被冰藤与封条彻底掩埋的铁门。"
    "扑面而来的，并非新鲜的寒雪味，而是沉淀了整整十三年的、混杂着焦炭、熔化铅晶与硫磺烟灰的死寂气息。"
    "这里便是学院档案中被彻底抹去坐标的禁地——「旧铸钟坊废墟」。"

    show shiori gothic_cloak at enter_left, speaking_focus
    show rin serious at enter_right, dimmed_idle

    "残破不堪的石砌拱顶被十三年前那场冲天大火熏得漆黑如墨。废墟正中央矗立着一座早已坍塌半边的巨大青铜熔炉，凝固的蓝白色琉璃残渣如悲伤的泪柱般从炉口垂落至地面，在幽冷的月光下泛着诡谲的金属光泽。"

    show rin serious at pos_right, speaking_focus
    show shiori gothic_cloak at pos_left, dimmed_idle
    voice "audio/voice/rin/v0324_rin.ogg"
    rin "「……难以置信。我测绘了圣塞西莉亚整整三年，竟然完全不知道东南峭壁底下还藏着这么一座巨型铸钟工坊！」"
    show rin thinking at pos_right
    voice "audio/voice/rin/v0325_rin.ogg"
    rin "「你看那座熔炉的口径和冷却导槽……百米高塔顶端那口『苍穹琉璃主钟』，根本不是从外地运来的，它就是十三年前在这座火炉里亲手浇铸出来的！」"

    show rion fear at enter_center, tremor_anxious
    voice "audio/voice/rion/v0326_rion.ogg"
    rion "「呜……这里的空气……好烫……不对，明明是零下二十度，可我一踏进这里，耳朵里就全是火焰咆哮和大人们疯狂念诵咒文的声音……」"

    show shiori holding_fork at pos_left, speaking_focus
    voice "audio/voice/shiori/v0327_shiori.ogg"
    shiori "「别怕，璃音。握紧我的手……我右眼里看见的火焰残响，比任何地方都要浓烈。」"
    voice "audio/voice/shiori/v0328_shiori.ogg"
    shiori "「十三年前『苍穹赤火』究竟是如何失控的、绯樱家当年究竟想用这座熔炉铸造什么——所有的物理铁证，就埋在这片焦黑的炉心之中。我们仔细搜查一遍！」"

    hide shiori
    hide rin
    hide rion
    hide shard_float_overlay
    hide vignette_overlay

    ## --- 二周目专属点触搜证 1：旧铸钟坊废墟 ---
    call run_investigation("inv_ngp_foundry")

    ## --- 触碰铸钟胎芯：触发十三年前「苍穹赤火」完整记忆（CG10） ---
    scene bg_bell_foundry_ruin with dissolve
    show shard_float_overlay
    play music bgm_tragedy_confession fadein 0.8 if_changed

    show shiori surprised at enter_left, speaking_focus
    show rin thinking at enter_right, dimmed_idle

    "我将刚刚从凝固炉心深处起出的两件惊人证物托在掌心——"
    "左手是一枚泛着幽蓝结晶微光的《铸钟胎芯碎片》；右手则是刻着七颗星辰环绕一枚纯银音叉图案的神秘铅印《外海七钟楼封蜡》。"

    show rin serious at pos_right, speaking_focus
    voice "audio/voice/rin/v0329_rin.ogg"
    rin "「等一下，白鹭栞！那枚封蜡上的罗马数字『VII』是什么意思？难道圣塞西莉亚的苍穹主钟……并不是世上唯一的一口琉璃钟，而是某个庞大计划里的『第七号钟』！？」"

    show rion weak at enter_center, speaking_focus
    voice "audio/voice/rion/v0330_rion.ogg"
    rion "「『外海七钟楼』……我好像在古谱阁最破旧的残片里见过这个词。传说在迷雾笼罩的外海七座孤岛上，古代声学结社曾企图建造七座彼此跨海共振的巨型琉璃钟楼……」"

    "就在我的指尖无意识地摩挲过《铸钟胎芯碎片》中央那道细小凹痕的刹那——"
    "那道凹痕的宽度与弧度，竟然与我胸前这枚纯银音叉分毫不差！"

    play sound sfx_fire_crackle
    with flash_crimson
    with vpunch

    "——轰！！！！"
    "冰冷的废墟瞬间被十三年前滚烫欲裂的赤红火光彻底吞噬！不再是残缺模糊的梦境，而是宛如亲身重历般清晰到残忍的完整记忆——"

    hide shiori
    hide rin
    hide rion
    hide shard_float_overlay

    $ unlock_cg("cg_10_foundry_memory")
    scene cg_10_foundry_memory with flash_crimson
    play sound sfx_fire_crackle

    "十三年前，冬至之夜。"
    "熊熊燃烧的铸钟炉火将整座石窟映照成炼狱般的赤金与猩红。熔化的含铅琉璃液如同失控的岩浆从决堤的导槽里倾泻而出，吞没了四周惊恐逃窜的绯樱家旧主与黑袍祭司。"
    "浓黑的毒烟与主钟初鸣时爆发的超低频声压，瞬间击倒了被锁在五芒共鸣石阵里的四名幼童——"
    "五岁的月咏纱夜拼命伸长手臂却在浓烟中倒地；五岁的绯樱奏哭喊着抓紧小小的大提琴木盒渐渐没了声息；四岁的黑曜凛蜷缩在石柱旁紧抱怀表；年仅三岁的雾岛璃音几乎要被滚烫的火星彻底吞没。"

    voice "audio/voice/klein/v0331_klein.ogg"
    klein "『住手！快把逆转拉杆扳下去！仪式失控了，主钟在疯狂抽取这五个孩子的生命频段——！！』"

    "那时还十分年轻的克莱因助教满脸烟灰与鲜血，拼尽全力用身体死死抵住炽热的青铜制动阀，却绝望地发现失控的琉璃主钟根本停不下来。"
    "就在四名同伴的心跳即将彻底归零的那一秒——"
    "年仅四岁的银发小女孩挣脱了克莱因颤抖的臂弯，光着沾满炭灰的小脚丫，义无反顾地跑向了那座散发着恐怖吸力的琉璃铸钟核心。"

    "她从滚烫的石台上捡起那枚已经被炉火烤得发红的纯银基准音叉，小小的手掌瞬间被烫出水泡，泪珠大颗大颗滚落下来，可她回望倒在地上的四个伙伴时，却露出了一个无比纯净而勇敢的微笑。"

    voice "audio/voice/shiori/v0332_shiori.ogg"
    shiori "『……不许带走纱夜姐姐，不许带走奏、凛和璃音……』"
    voice "audio/voice/shiori/v0333_shiori.ogg"
    shiori "『如果你一定要吃掉一个声音才能安静下来……那就把我的记忆、把我的一半灵魂拿走吧！剩下的心跳，全都还给她们！』"

    play sound sfx_prism_activate
    with flash_glass
    with vpunch

    "银音叉狠狠刺入尚未完全凝固的灼热琉璃胎芯！"
    "刺目欲盲的冰蓝光芒冲天而起，硬生生将狂暴的吸魂赤火压制成了一片静谧的冰雪寒雾。四名幼女苍白的胸口重新恢复了微弱却平稳的起伏——而四岁的白鹭栞，却在漫天飞舞的蓝白色结晶尘埃里，轻轻闭上眼睛，忘却了刚才发生的一切，忘却了同伴的名字，也把一半孤独的自己，永远留在了冰冷的钟芯之内。"

    ## --- 回到现世：白鹭栞的崩溃落泪（shiori crying） ---
    scene bg_bell_foundry_ruin with prism_dissolve
    show shard_float_overlay
    show shiori crying at enter_left, shake_hit
    show rin vulnerable at enter_right, dimmed_idle
    show rion crying at enter_center, dimmed_idle

    "滚烫的泪水毫无征兆地涌出我的眼眶，顺着冰凉的脸颊滑落，砸在焦黑的碎石地上。"
    "这是整段旅程以来，向来习惯用冷静理智包裹自己的白鹭栞，第一次彻底失去控制地痛哭出声。"

    voice "audio/voice/shiori/v0334_shiori.ogg"
    shiori "「……我想起来了……原来当年被我亲手关进黑暗里的那个四岁女孩，这十三年来一个人待在冰冷的琉璃钟里……一定好黑、好冷、好害怕啊……」"
    voice "audio/voice/shiori/v0335_shiori.ogg"
    shiori "「我竟然把她忘得一干二净……还把她为了呼唤我而刻下的金粉判词，当成了恶意的诅咒……」"

    show rion crying at pos_center, speaking_focus
    show shiori crying at pos_left, dimmed_idle
    "雾岛璃音早已泣不成声，轻轻扑进我的怀里，用纤细的手臂紧紧环住我发抖的肩膀。"
    voice "audio/voice/rion/v0336_rion.ogg"
    rion "「不要责怪自己啊，白鹭同学……当年只有四岁的你，是为了把我们四个从火海里抢回来才松开了自己的记忆……你比这世上任何圣女都要勇敢啊！」"

    show rin vulnerable at pos_right, speaking_focus
    voice "audio/voice/rin/v0337_rin.ogg"
    rin "「……笨蛋白鹭栞。原来我们四个欠你的，根本不是一顿茶或者一次审诗辩护，而是整整十三年的命啊。」"
    show rin soft_smile at pos_right
    "黑曜凛用力抹了一把微微发红的眼角，突然蹲下身，敲了敲铸钟炉后方一块被火焰烧得半融的青铜暗门。"
    voice "audio/voice/rin/v0338_rin.ogg"
    rin "「好了，擦干眼泪！胎芯碎片的共鸣频率已经激活了这座废墟的暗道——听，下面有海潮和管风琴风箱的声音！」"

    play sound sfx_gavel
    with vpunch
    "沉重的青铜暗门轰然向内滑开，露出一条直通海崖深腹的螺旋水阶。而就在此时，听见地底轰鸣赶来的月咏纱夜与绯樱奏也冲进了废墟入口！"

    hide rin
    hide rion
    show saya surprised at enter_right, speaking_focus
    show kanade worried at enter_center, speaking_focus

    voice "audio/voice/kanade/v0339_kanade.ogg"
    kanade "「小栞！凛！璃音！你们怎么跑进这么危险的废墟里来了——而且小栞你的眼睛怎么哭得那么红！？」"
    voice "audio/voice/saya/v0340_saya.ogg"
    saya "「这条暗道……难道是通往圣塞西莉亚最古老的『地下巨型水压管风琴厅』？我们绝不会让你们独自下去的，一起走！」"

    show shiori determined at pos_left, speaking_focus
    voice "audio/voice/shiori/v0341_shiori.ogg"
    shiori "「嗯……这一次，我们五个人一起走进海崖的最深处！」"

    hide shiori
    hide saya
    hide kanade
    hide shard_float_overlay
    scene bg_black with curtain_night

    ## --- 穿越壮丽的地下巨型水压管风琴厅（bg_underground_organ） ---
    $ set_scene_meta(location="地下巨型水压管风琴厅", time_str="23:50", chapter_title="二周目核心 · 水镜管风琴厅")
    play music bgm_mystery_corridor fadein 1.4 if_changed
    scene bg_underground_organ with curtain_night
    show gold_dust_overlay

    "顺着潮湿古老的螺旋石阶一路向下，眼前的景象令五位少女齐齐屏住了呼吸。"
    "这座完全开凿在海崖巨岩腹中的穹顶圣殿，竟被一片澄澈如镜的地下海潮共鸣池填满。数十根高达二十米的青铜巨型管风琴音管直接插在幽蓝色的水镜之中，每一次潮汐涨落，水压便推升空气穿过音管，发出一声宛如深海鲸歌般悠远圣洁的低鸣。"

    show rin surprised at enter_right, speaking_focus
    voice "audio/voice/rin/v0342_rin.ogg"
    rin "「水压管风琴……传说中失传已久的古代海崖声学奇迹！原来克莱因首席这十三年来，一直是通过调节这座水池的潮汐闸门，用海水的反相低频硬生生压制着塔顶主钟的暴走！」"

    show saya praying at enter_left, speaking_focus
    voice "audio/voice/saya/v0343_saya.ogg"
    saya "「多么庄严又孤独的守护啊……首席大人一个人在这里听了十三年的潮汐与风琴，只为了让我们在塔上安稳长大。」"

    show kanade gentle at enter_center, speaking_focus
    voice "audio/voice/kanade/v0344_kanade.ogg"
    kanade "「你们快看水镜尽头的那座拱门！那扇门里……好像有一道正在呼唤小栞的银色光波！」"

    "我循着奏的目光望去。在水镜尽头的黑色玄武岩高台之上，矗立着一道流淌着水银般液态光辉的奇异拱门——门扉正以与我胸前纯银音叉完全一致的 440Hz 频率微微震颤。"
    "当凛试图迈出一步时，水银光幕立刻弹出一圈柔和却不可逾越的声波屏障。"

    show shiori holding_fork at pos_left, speaking_focus
    show saya neutral at pos_far_left, dimmed_idle
    voice "audio/voice/shiori/v0345_shiori.ogg"
    shiori "「这扇门只允许『第零声部』的频率通过……门后，就是关着另一个我的『镜面回响圣堂』。」"

    show rin serious at pos_right, speaking_focus
    voice "audio/voice/rin/v0346_rin.ogg"
    rin "「那好，我留在水压管风琴控制阀这里，随时准备反向加压给你提供共鸣掩护！你只管进去把那个别扭的镜子鬼给我拽出来！」"

    show saya gentle_smile at pos_far_left, speaking_focus
    voice "audio/voice/saya/v0347_saya.ogg"
    saya "「去吧，栞。这一次，你在镜子里绝不会再孤单——因为门外有我们四个人的声音一直在等着你回来。」"

    show kanade bright_smile at pos_center, speaking_focus
    voice "audio/voice/kanade/v0348_kanade.ogg"
    kanade "「一定要平安把『另一个小栞』也带出来哦！我们说好了，一个都不许少！」"

    "我用力点头，握紧微微发烫的纯银音叉，深吸一口冰冷潮湿的空气，毫不犹豫地踏入了那道水银流光之中——"

    hide shiori
    hide saya
    hide rin
    hide kanade
    hide gold_dust_overlay
    play sound sfx_prism_activate
    scene bg_black with flash_glass

    ## --- 镜面回响圣堂（bg_mirror_sanctum） + 搜证 + 第四场视音联觉辨伪 ---
    $ set_scene_meta(location="镜面回响圣堂", time_str="23:55", chapter_title="二周目核心 · 镜面回响圣堂")
    play music bgm_synesthesia fadein 1.2 if_changed
    scene bg_mirror_sanctum with prism_dissolve
    show gold_dust_overlay

    "眼前骤然展开一片超越建筑常识的奇异空间。"
    "星象彩绘穹顶之下，十二面高达十米的古老水银落地镜围成完美的圆形圣堂，无限折射着苍蓝星辉与流动的音符光尘。每一面镜子里，都倒映着不同年龄、不同神情的白鹭栞——四岁紧握灼热音叉的幼童、十岁捂住右眼躲在角落的少女、以及此刻手握银叉步步前行的我。"
    "空气里浮动着克莱因首席留下的古老手稿气息。在唤醒那位沉睡在镜阵最中央的身影之前，我必须先查明这座圣堂深处隐藏的最后乐谱。"

    hide gold_dust_overlay
    call run_investigation("inv_ngp_mirror")

    ## --- 直面镜中之栞 & 第四重终极视音联觉辨伪（syn_04_mirror） ---
    scene bg_mirror_sanctum with dissolve
    show gold_dust_overlay
    play music bgm_synesthesia fadein 0.8 if_changed

    "当我从星象镜台下抽出那份令人震撼的《镜面逆写绝响总谱》时，整座镜阵骤然同时泛起冰冷刺骨的幽蓝涟漪！"
    "正中央那面最大的水银镜面如同水面般荡开，身着同样深蓝乐院制服、右眼燃烧着冰冷菱形水晶微光的少女缓缓步出镜框，停在了距我三步之遥的倒影之上。"

    show shiori holding_fork at enter_left, dimmed_idle
    show shiori cold_glare as mirror_echo at enter_right, speaking_focus

    voice "audio/voice/mirror_shiori/v0349_mirror_shiori.ogg"
    mirror_shiori "「……没想到，你真的循着逆转的钟摆找到了这里，还翻出了克莱因偷偷塞进镜台底下的那份《镜面逆写总谱》。」"

    show shiori cold_glare at pos_left, speaking_focus
    show shiori cold_glare as mirror_echo at pos_right, dimmed_idle
    voice "audio/voice/shiori/v0350_shiori.ogg"
    shiori "「我不仅找到了总谱，我还去了旧铸钟坊废墟，亲眼看见了十三年前的一切——看见了四岁的我们，是如何把你一个人留在滚烫的琉璃胎芯里的。」"

    show shiori awaken as mirror_echo at pos_right, speaking_focus
    show shiori cold_glare at pos_left, dimmed_idle
    voice "audio/voice/mirror_shiori/v0351_mirror_shiori.ogg"
    mirror_shiori "「哼……少用那种廉价的怜悯眼神看着我！我早就不再是四岁那个爱哭的小鬼了。」"
    voice "audio/voice/mirror_shiori/v0352_mirror_shiori.ogg"
    mirror_shiori "「听好了，白鹭栞！这十三年里，我独自在冰冷的琉璃钟腔里熬过了四千七百多个漫漫长夜。我憎恨她们四个轻易忘掉了你的牺牲，我更憎恨你把自己藏在『视音症』的壳子里装作若无其事！」"
    voice "audio/voice/mirror_shiori/v0353_mirror_shiori.ogg"
    mirror_shiori "「我在密室石壁上刻下『五人之中，有一人正在演奏窃来的心跳』，就是为了逼你们在审诗圆桌上互相撕咬！我从来不需要任何人拯救，也绝不相信那四个女孩真的愿意为你与整座钟楼为敌！」"

    play sound sfx_prism_activate
    with flash_glass
    show shiori holding_fork at pos_left, speaking_focus

    "——不对！"
    "当我高举纯银音叉直视镜面中那张与我毫无二致的冷傲脸庞时，我右眼里的菱形水晶高光竟与她的声音产生了前所未有的剧烈共振！"
    "在她那段看似怨毒冰冷的控诉背后，在空气中炸裂开来的根本不是暗红的憎恨，而是一片碎得令人窒息的、带着泣血颤音的纯白星尘！"

    voice "audio/voice/shiori/v0354_shiori.ogg"
    shiori "「你在撒谎！如果你真的憎恨她们、真的想毁灭一切——那你为什么没有烧掉克莱因藏在镜台里的这份《镜面逆写总谱》！？为什么在每一次我陷入绝境时，替我照亮真相的『视音症』从未熄灭过！？」"
    voice "audio/voice/shiori/v0355_shiori.ogg"
    shiori "「不要再装出一副冰冷怪物的模样了，另一个我！让我用你赐予我的这双眼睛，亲手击破你藏了十三年的孤独谎言！」"

    hide gold_dust_overlay
    call run_synesthesia("syn_04_mirror")

    ## --- 镜面双影的二重奏与彻底和解（CG09） ---
    $ set_scene_meta(location="镜面回响圣堂 · 双影和鸣", time_str="23:59", chapter_title="二周目核心 · 镜面二重奏")
    $ ngp_mirror_awakened = True
    $ unlock_cg("cg_09_mirror_duet")
    $ unlock_diary("diary_klein")
    $ add_bond("saya", 1)
    $ add_bond("rin", 1)
    $ add_bond("rion", 1)
    $ add_bond("kanade", 1)

    play music bgm_dawn_true fadein 1.4 if_changed
    scene cg_09_mirror_duet with flash_glass
    show gold_dust_overlay

    "随着最后一道冰冷的伪音壁垒被纯银音叉的清越鸣响彻底震碎，水银圣堂里的漫天寒霜骤然化作温暖流转的星河光带。"
    "镜中之栞再也维持不住那副高傲冷酷的伪装。她微微颤抖着垂下眼睫，晶莹的泪珠如同融化的冰晶般滑落脸颊，却在半空中折射出七彩的音符光环。"

    voice "audio/voice/mirror_shiori/v0356_mirror_shiori.ogg"
    mirror_shiori "「……果然，谁也骗不过自己的眼睛啊。」"
    voice "audio/voice/mirror_shiori/v0357_mirror_shiori.ogg"
    mirror_shiori "「其实我从来没有恨过纱夜、凛、璃音和奏……哪怕在最冷的冬夜里，每当听见她们在礼拜堂里练习圣咏、管风琴、竖琴和大提琴，我躲在主钟的黑暗里，也会跟着悄悄微笑……」"
    voice "audio/voice/mirror_shiori/v0358_mirror_shiori.ogg"
    mirror_shiori "「我只是……好害怕啊。十三年前，我替你们挡住了火，可十三年后，我怕如果连你都彻底忘了我、或者像克莱因一样又一次选择独自自我牺牲，我们就再也无法完整地看一次海崖上的日出了……」"

    "我轻轻迈出最后一步，不再隔着冰冷的水银镜面，而是伸出温热的双手，温柔地捧住镜中之栞微凉的脸颊，将额头轻轻抵在她的额前。"

    voice "audio/voice/shiori/v0359_shiori.ogg"
    shiori "「对不起，让你一个人等了十三年。谢谢你一直化作我的眼睛，陪我走到今天。」"
    voice "audio/voice/shiori/v0360_shiori.ogg"
    shiori "「现在，我手中握着《镜面逆写绝响总谱》，门外有纱夜、凛、璃音和奏在等我们——这一次，我们谁也不用留在冰冷的钟里！和我一起，奏响真正完整的新生乐章吧！」"

    play sound sfx_bell_correct
    "镜中之栞终于露出了十三年前那抹纯粹而灿烂的微笑。她与我同时举起纯银音叉，两道频率绝对一致、却饱含着双倍思念与勇气的 440Hz 光芒在镜面圣堂中央完美交融！"
    "十二面水银镜齐齐绽放出温暖的破晓金光，镜中之栞的身影化作一缕无比温和的冰蓝暖流，轻柔地汇入我的右眼与胸膛——不再是割裂的残响，而是彻底合二为一的完整灵魂！"

    "{color=#7CE8FF}✦ 镜面真相已彻底觉醒！《镜面逆写绝响总谱》与双栞共鸣已就绪，克莱因首席里侧手记已解锁！{/color}"

    hide gold_dust_overlay
    scene bg_black with flash_glass

    "当我再次穿过水银拱门回到水压管风琴厅时，头顶正传来宣告终极审诗圆桌开启的宏大钟鸣。"
    "四位少女立刻围了上来，惊喜地发现我右眼深处那抹隐约的忧郁寒雾已荡然无存，取而代之的，是前所未有的坚定与明亮。"

    voice "audio/voice/shiori/v0361_shiori.ogg"
    shiori "「让大家久等了。我已经把『另一个我』接回来了——走吧，去审诗圆桌，去钟楼顶端，把这场持续了十三年的无声之冬，彻底画上完美的休止符！」"

    jump act3_start
