## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 第二幕：回声碎裂（Act II: Shattered Echoes）

label act2_start:
    stop music fadeout 0.8
    scene bg_black with curtain_night
    $ unlock_chapter("act2")
    $ set_scene_meta(location="古谱档案阁", time_str="09:10", chapter_title="第二幕 · 回声碎裂")

    centered "{size=+10}{color=#F2D48E}第二幕 · 回声碎裂{/color}{/size}\n\n{color=#B8E0F6}Act II : Shattered Echoes{/color}"
    pause 0.5

    play music bgm_mystery_corridor fadein 1.4 if_changed
    scene bg_archive_library with curtain_night
    show gold_dust_overlay

    "次日清晨，雪雾比昨日更加浓稠，仿佛一整座白色的坟墓缓缓压低了穹顶。"
    "经过昨夜那场令人窒息的审诗圆桌，少女们之间原本温润如琉璃的默契，已然裂开了一道谁也无法假装看不见的深痕。"
    "为了查清那张焦黑名册残页背后「三年前偏殿失火」与「十三年前第零声部」的隐秘，雾岛璃音主动带着我登上了东翼最高处的螺旋书塔——古谱档案阁。"

    show rion reading at enter_right, speaking_focus
    show shiori neutral at enter_left, dimmed_idle

    voice "audio/voice/rion/v0132_rion.ogg"
    rion "「三年前那场火，烧毁了旧偏殿几乎全部的建院日志。学院理事会对外宣称只是烛台倾倒……」"
    show rion neutral at pos_right, speaking_focus
    voice "audio/voice/rion/v0133_rion.ogg"
    rion "「可当时我刚好整理过最顶层的禁柜。我记得很清楚，那本被锁在铅匣里的《铸钟残录》里，记载着比三年前更久远、也更血腥的一夜——十三年前的冬至夜。」"

    show shiori thinking at pos_left, speaking_focus
    show rion neutral at pos_right, dimmed_idle
    voice "audio/voice/shiori/v0134_shiori.ogg"
    shiori "「十三年前……恰好就是上一次『无声之冬』。名册背面那五个幼童的缩写，难道就是当年的我们五人？」"

    show rion weak at pos_right, speaking_focus
    voice "audio/voice/rion/v0135_rion.ogg"
    rion "「嗯。我总觉得自己好像忘记了什么……每当我抚摸竖琴的最低音弦，耳边就会浮现烈火燃烧和银音叉坠地的声音。」"

    "璃音轻轻解开怀中那册暗红丝带捆扎的封印旧谱，将它摊开在摇曳的黄铜烛台前，示意我凑近一同翻阅。"

    hide rion with dissolve
    hide shiori with dissolve
    hide gold_dust_overlay
    $ unlock_cg("cg_14_forbidden_score")
    scene cg_14_forbidden_score with prism_dissolve
    pause 0.7

    "昏黄暖红的烛火在两人肩头静静跳动。泛黄羊皮纸上密密麻麻绘满早已失传的古老五线谱与猩红朱砂批注——而在被火焰熏黑的页角旁，赫然留着一枚银色音叉的烙印。"
    "我与雾岛璃音屏息并肩而立，纤细的指尖悬停在那行神秘的封印乐句之上。空气里浮动着陈年墨水与羊皮纸的静谧气息，仿佛整座古老书阁都在这一刻替我们屏住了呼吸。"

    voice "audio/voice/rion/v0136_rion.ogg"
    rion "「这只是残存的副卷……白鹭同学，请在这里稍等我片刻。我爬上二层螺旋梯，把藏在暗格深处的正本《铸钟残录》取下来给你看。」"

    scene bg_archive_library with dissolve
    show gold_dust_overlay
    show shiori thinking at pos_left
    "璃音抱着旧谱册，轻盈却略显虚弱地踏上旋转铁梯。我留在橡木长桌旁，目光扫过一排排泛黄的羊皮手稿——"

    play sound sfx_gavel
    "——咔哒。"
    "楼下书架阴影深处，忽然传来一声极轻、极清脆的金属打火机弹开声，紧接着是某种刺鼻的松节灯油味瞬间弥漫开来！"

    show shiori surprised at pos_left, shake_hit
    voice "audio/voice/shiori/v0137_shiori.ogg"
    shiori "「谁在下面！？……不对，那是灯油的味道！璃音，快下来——！」"

    stop music fadeout 0.3
    play sound sfx_fire_crackle
    with flash_crimson
    with vpunch

    ## --- 古谱档案阁突发焚毁（CG05） ---
    $ set_scene_meta(location="古谱档案阁 · 火海", time_str="09:28", chapter_title="第二幕 · 回声碎裂")
    play music bgm_tragedy_confession fadein 0.4 if_changed
    scene bg_archive_fire with flash_crimson
    hide gold_dust_overlay

    "轰——！！"
    "赤红的火舌宛如苏醒的恶龙，沿着浇透灯油的干燥红木书架轰然窜上三层穹顶！百年羊皮乐谱化作漫天燃烧的黑蝶纷纷坠落，滚烫的浓烟瞬间呛住了我的喉咙。"

    show shiori surprised at pos_left, shake_hit
    voice "audio/voice/shiori/v0138_shiori.ogg"
    shiori "「咳咳……璃音！雾岛璃音你在哪儿——！」"

    "门外传来急促的奔跑声——是听见警报赶来的黑曜凛、月咏纱夜与绯樱奏！凛和纱夜用厚重的湿羊毛毡死死拽住了试图冲回火海的我。"

    show rin angry at enter_right, speaking_focus
    voice "audio/voice/rin/v0139_rin.ogg"
    rin "「白鹭栞你疯了吗！二层木梁已经烧断了，进去就是送死！」"

    show saya surprised at enter_center, speaking_focus
    voice "audio/voice/saya/v0140_saya.ogg"
    saya "「水桶和雪块都在走廊里，大家快一起泼水压住入口的火势！璃音还在里面！」"

    show kanade worried at pos_far_left, tremor_anxious
    voice "audio/voice/kanade/v0141_kanade.ogg"
    kanade "「璃音……怎么会这样，怎么会烧得这么快……璃音快出来啊！！」"

    "在四人近乎绝望地搬运雪块与蓄水扑救了整整一刻钟后，汹涌的明火终于在坍塌的书架残骸间渐渐化作暗红余烬。"
    "我顾不得灼人的热浪，一脚踹开焦黑变形的门扇冲进浓烟深处——"

    hide shiori
    hide rin
    hide saya
    hide kanade
    $ unlock_cg("cg_05_rion_flames")
    scene cg_05_rion_flames with flash_crimson
    play sound sfx_fire_crackle

    "满目疮痍的焦黑木梁与火星灰烬之间，瘦弱的银紫发少女正跪在滚烫的地板上。"
    "雾岛璃音平日一尘不染的象牙白荷叶边长裙已被烟灰与焦痕染得斑驳破损，银月发夹歪斜地滑落鬓边。她双臂死死环抱着那本烧去半角的漆黑古卷，晶莹的泪珠顺着沾满炭灰的苍白脸颊滚落，滴在滚烫的灰烬里发出微不可闻的轻响。"

    voice "audio/voice/shiori/v0142_shiori.ogg"
    shiori "「璃音！你没事吧！？有没有被火烧伤！？」"
    voice "audio/voice/kanade/v0143_kanade.ogg"
    kanade "「太好了……太好了璃音你还活着！吓死我了……」"

    "然而，当众人如释重负地想要上前扶起她时，雾岛璃音却缓缓抬起眼眸。那双梦幻般的薰衣草紫眼瞳里，没有劫后余生的庆幸，反而泛起了一种令人心碎的、冰冷而决绝的平静。"

    voice "audio/voice/rion/v0144_rion.ogg"
    rion "「……各位，不必再白费力气查下去了。」"
    voice "audio/voice/rion/v0145_rion.ogg"
    rion "「这把火……是我放的。」"

    play sound sfx_heartbeat
    with vpunch

    voice "audio/voice/saya/v0146_saya.ogg"
    saya "「……你说什么？璃音，你在说什么胡话！？」"
    voice "audio/voice/rin/v0147_rin.ogg"
    rin "「别开玩笑了！你刚才差点被坍塌的书架活埋，哪有纵火犯把自己关在二层火海里的！？」"

    voice "audio/voice/rion/v0148_rion.ogg"
    rion "「是我亲手泼了灯油点着书架。因为我痛恨圣塞西莉亚的一切，痛恨十三年前的秘密，也痛恨这座把我们囚禁起来的钟楼。」"
    voice "audio/voice/rion/v0149_rion.ogg"
    rion "「不仅如此……昨晚子时，也是我偷偷打开低温阀封冻了克莱因首席。我就是石壁金粉判词里那个『演奏窃来心跳』的罪人——请就在下一场审诗圆桌上，裁决我吧。」"

    scene bg_archive_fire with dissolve
    show kanade broken_crying at enter_left, speaking_focus
    voice "audio/voice/kanade/v0150_kanade.ogg"
    kanade "「骗人……！璃音你不要胡说八道啊！你连剪蜡烛灯芯都会怕烫到手，怎么可能放火……！」"

    show rion resolved at enter_right, speaking_focus
    show kanade worried at pos_left, dimmed_idle
    voice "audio/voice/rion/v0151_rion.ogg"
    rion "「请别再为我辩护了，奏。人总是有不为人知的另一面……不是吗？」"

    show shiori determined at enter_center, speaking_focus
    "不对。"
    "我站在余烬弥漫的烟雾里，胸口仿佛被一只无形的手狠狠攥住。就在璃音说出那句冷酷认罪词的刹那，我的右眼骤然溢出一片惨白刺目的光晕！"
    "那根本不是纵火犯的得意与疯狂——那是她在拼命割伤自己、用最锋利的谎言为某个人筑起挡箭牌的剧痛波形！"

    voice "audio/voice/shiori/v0152_shiori.ogg"
    shiori "「等一下，大家先冷静！别急着相信她的话——让我检查一下这座烧毁的档案阁，真相一定就藏在灰烬里！」"

    hide shiori
    hide kanade
    hide rion

    ## --- 自由搜证：古谱档案阁余烬 ---
    $ set_scene_meta(location="古谱档案阁 · 焚毁现场", time_str="10:15", chapter_title="第二幕 · 回声碎裂")
    call run_investigation("inv_act2_archive")

    ## --- 第二场视音联觉辨伪（击破雾岛璃音的顶罪谎言） ---
    scene bg_archive_fire with dissolve
    play music bgm_synesthesia fadein 0.8 if_changed
    show rion resolved at enter_right, speaking_focus
    show shiori determined at enter_left, dimmed_idle

    voice "audio/voice/rion/v0153_rion.ogg"
    rion "「……你已经捡到残卷了吧，白鹭同学。看吧，档案阁已经毁了，我亲口认罪，一切都可以就此结束了。」"
    voice "audio/voice/rion/v0154_rion.ogg"
    rion "「是我亲手泼了灯油点着书架！我痛恨这里的一切，我想把所有罪孽连同大家一起烧成灰烬！」"

    play sound sfx_prism_activate
    with flash_glass
    show shiori awaken at pos_left, speaking_focus

    "银白色的锯齿光波如泣血冰晶般在空气中剧烈震颤！那是我有生以来见过最温柔、也最令人心痛的伪音。"
    voice "audio/voice/shiori/v0155_shiori.ogg"
    shiori "「别再一个人硬撑了，璃音……你的声音正在哭泣啊！让我揭穿你这句笨拙的谎言！」"

    call run_synesthesia("syn_02_rion")

    ## --- 辨伪后璃音的真情动摇 ---
    scene bg_archive_fire with dissolve
    play music bgm_daily_snow fadein 1.2 if_changed
    show rion crying at pos_right, speaking_focus
    show shiori sad at pos_left, dimmed_idle

    voice "audio/voice/rion/v0156_rion.ogg"
    rion "「……呜……为什么……为什么白鹭同学的眼睛，连我藏得最深的谎言都能看穿……」"
    "她终于撑不住那副冷漠的假面，瘦小的肩膀剧烈颤抖，死死抓紧焦黑的裙角。"
    show rion weak at pos_right
    voice "audio/voice/rion/v0157_rion.ogg"
    rion "「我只是……不想让你们任何一个人站上审诗的断头台。更不想让你看到《铸钟残录》后面那一页……白鹭同学，你比谁都温柔，如果那些记忆醒来，第一个碎掉的一定是你自己啊……」"

    show shiori determined at pos_left, speaking_focus
    voice "audio/voice/shiori/v0158_shiori.ogg"
    shiori "「即便会碎掉，我也必须知道真相。因为如果我什么都不懂，就永远救不了你，也救不了大家。」"

    "我轻轻走上前，替她拂去颊边一抹炭灰，接过她护在怀里的那半本《铸钟残录》。"
    "一旁的黑曜凛一直冷眼旁观着这一切，此刻忽然合上黄铜怀表，发出一声清脆的咔哒轻响。"

    hide rion with dissolve
    show rin serious at enter_right, speaking_focus
    voice "audio/voice/rin/v0159_rin.ogg"
    rin "「白鹭栞，过来一下。」"
    show rin thinking at pos_right
    voice "audio/voice/rin/v0160_rin.ogg"
    rin "「古谱档案阁烧毁了，但还有一处地方的记录绝不可能被一把火抹掉——塔身中段的『青铜齿轮钟室』。那是整座钟楼的心脏，也是我这三年来一直在暗中调查的地方。」"

    show shiori neutral at pos_left, speaking_focus
    voice "audio/voice/shiori/v0161_shiori.ogg"
    shiori "「青铜齿轮钟室？……可那里不是克莱因首席严令禁入的机械重地吗？」"

    show rin smirk at pos_right, speaking_focus
    voice "audio/voice/rin/v0162_rin.ogg"
    rin "「呵，首席自己都躺在冰棺里了，还管什么禁令？而且我三年前在旧偏殿火场里捡到的东西，就藏在钟室暗箱里。敢不敢跟我上去，亲眼看看这座乐院到底吃过多少秘密？」"

    voice "audio/voice/shiori/v0163_shiori.ogg"
    shiori "「走吧，凛。现在也只有你能带我读懂钟楼的机械语言了。」"

    hide shiori
    hide rin
    scene bg_black with curtain_night

    ## --- 螺旋石阶上的冷冽对峙（CG13） ---
    $ set_scene_meta(location="塔身螺旋石阶", time_str="13:52", chapter_title="第二幕 · 齿轮与悬钟")
    play music bgm_trial_climax fadein 0.8 if_changed
    $ unlock_cg("cg_13_midnight_staircase")
    scene cg_13_midnight_staircase with prism_dissolve
    pause 0.7

    "通往塔身中段的螺旋石阶幽深阴冷，狭长尖窗外透下的冷蓝月光斜斜切过湿滑的玄武岩台阶。"
    "就在距离青铜齿轮钟室铁门仅剩数级阶梯时，走在前面的黑曜凛却骤然停步转身，短斗篷在穿堂寒风中猎猎一振，琥珀金的猫瞳如刀锋般死死锁住了我的眼睛。"

    voice "audio/voice/rin/v0164_rin.ogg"
    rin "「站住，白鹭栞。推开这扇门之前，我必须先确认一件事——」"
    voice "audio/voice/rin/v0165_rin.ogg"
    rin "「你那双看穿谎言的怪物眼睛，到底只是冷冰冰的旁观者，还是真有觉悟承受这扇门背后最丑陋的机械真相？」"

    play sound sfx_prism_activate
    with flash_glass

    "面对黑曜凛逼人的试探，我没有后退半步。纯银音叉在我掌心泛起清冽冰蓝的微光，锋芒直指石阶之上那双紧绷而骄傲的眼眸。"
    voice "audio/voice/shiori/v0166_shiori.ogg"
    shiori "「若我只想当旁观者，昨夜审诗圆桌上就不会替你接住那半拍的沉默。开门吧，凛——不管里面藏着什么齿轮，我都陪你一起拆解。」"

    "狭长阶梯间静默了两秒。凛盯着我右眼里毫不退缩的冰晶微光，终于冷哼一声别开视线，伸手将沉重的青铜钥匙插进了铁门锁孔。"
    voice "audio/voice/rin/v0167_rin.ogg"
    rin "「……哼。嘴硬倒是挺有一套。跟紧了，掉进齿轮井里我可不负责捞你。」"

    scene bg_black with curtain_night

    ## --- 深入青铜齿轮钟室 + 搜证 + 五钟谐振音律解谜 ---
    $ set_scene_meta(location="青铜齿轮钟室", time_str="14:00", chapter_title="第二幕 · 齿轮与悬钟")
    play music bgm_investigation fadein 1.2 if_changed
    scene bg_clockwork_room with curtain_night
    show gold_dust_overlay

    play sound sfx_gavel
    "推开沉重的铁铆木门，震耳欲聋的机械轰鸣便如古老巨兽的脉搏般扑面而来。"
    "难以想象，在这座外表纤细如圣殿的琉璃钟楼腹中，竟藏着如此宏伟冰冷的工业奇观——数以百计的巨大青铜齿轮相互咬合，黄铜钟摆在幽蓝雪雾与暖金提灯的光影间缓缓摇曳。"
    "而在高耸的拱梁之下，五枚色泽迥异的琉璃悬钟正沿着半圆静静悬吊：苍霜的冰蓝、绯蔷的深绯、琥珀的暖金、薰月的淡紫、赤樱的酒红，宛如五颗被悬在半空的少女心脏。"

    show rin neutral at enter_right, speaking_focus
    show shiori surprised at enter_left, dimmed_idle
    voice "audio/voice/rin/v0168_rin.ogg"
    rin "「欢迎来到圣塞西莉亚真正的内脏。克莱因首席把所有维护日志和古老机关都锁在了这里。」"
    show rin vulnerable at pos_right, speaking_focus
    voice "audio/voice/rin/v0169_rin.ogg"
    rin "「三年前旧偏殿起火时，我冲进去抢救管风琴的风压阀，却在余烬里摸到了一个不该属于那场火灾的旧零件……那上面刻着的年份，是十三年前。」"

    show shiori thinking at pos_left, speaking_focus
    voice "audio/voice/shiori/v0170_shiori.ogg"
    shiori "「十三年前的零件？……我们先仔细检查一遍这间钟室吧。」"

    hide shiori
    hide rin
    hide gold_dust_overlay

    call run_investigation("inv_act2_clockwork")

    scene bg_clockwork_room with dissolve
    show rin serious at enter_right, speaking_focus
    show shiori determined at enter_left, dimmed_idle

    voice "audio/voice/rin/v0171_rin.ogg"
    rin "「看清那个焦痕黄铜钟栓上的徽章了吧？那是乐院创立赞助家族——『绯樱家』的樱花家徽。」"
    voice "audio/voice/rin/v0172_rin.ogg"
    rin "「而且，在主齿轮架的正下方，藏着克莱因首席专用的密匣。想要打开它，必须按照石碑上那首《五钟谐振铭》的提示，以绝对正确的顺序依次敲响眼前这五枚琉璃悬钟！」"

    show shiori neutral at pos_left, speaking_focus
    voice "audio/voice/shiori/v0173_shiori.ogg"
    shiori "「先以赤樱镇深海之底，再召苍霜定无声之核；薰月悬于苍霜与琥珀之隙，绯蔷终归最高处的星穹……」"
    voice "audio/voice/shiori/v0174_shiori.ogg"
    shiori "「凛，把调音槌递给我吧。这一次，由我们来敲响真正的共鸣！」"

    hide shiori
    hide rin

    ## --- 核心玩法：五枚琉璃悬钟音律解谜 ---
    call run_bell_puzzle()

    ## --- 展示解谜成功 CG03 与收获的两大终极物证 ---
    $ set_scene_meta(location="青铜齿轮钟室 · 密匣开启", time_str="15:20", chapter_title="第二幕 · 齿轮与悬钟")
    scene cg_03_rin_clockwork with flash_glass
    play music bgm_daily_snow fadein 1.2 if_changed

    "五道清澈如泉的琉璃钟音在青铜齿轮间层层叠合，化作一道温暖辉煌的五声和弦！"
    "黑曜凛仰起头，琥珀金色的猫瞳中倒映着漫天流转的金色齿轮与五色晶光。她手中的银叉微微嗡鸣，向来筑满尖刺的冷傲面容上，罕见地浮现出一抹几乎令人屏息的专注与温柔。"
    "随着主轴深处传来清脆的解锁声，密封了十三年的青铜密匣缓缓吐出两件尘封的铁证——《「第零声部」指挥手稿》与《克莱因首席的留声铜筒》。"

    scene bg_clockwork_room with dissolve
    show shiori surprised at enter_left, speaking_focus
    show rin thinking at enter_right, dimmed_idle

    "我颤抖着展开那份泛黄的《「第零声部」指挥手稿》。夹在精密声波图谱之间的，竟是一页四岁幼童用蜡笔歪扭画下的五朵小花与音符，而在页脚处，克莱因首席用工整却被泪水晕开的钢笔字写着一行嘱托——"

    voice "audio/voice/klein/v0175_klein.ogg"
    klein "『给忘却名字的白鹭：当你再次听见话语的颜色，请不要独自走回钟里。』"

    play sound sfx_heartbeat
    show shiori sad at pos_left, shake_hit
    voice "audio/voice/shiori/v0176_shiori.ogg"
    shiori "「忘却名字的……白鹭……？难道那个不存在于名册上的『第零声部』，竟然就是……」"

    show rin soft_smile at pos_right, speaking_focus
    voice "audio/voice/rin/v0177_rin.ogg"
    rin "「喂，发什么呆呢，白鹭栞。你的脸色白得像张纸。」"
    "凛伸手轻轻扶住我有些发软的肩膀，又迅速像触电般收回去，耳尖微微泛红，转而举起那枚冰冷的金属圆筒。"
    show rin blush at pos_right
    voice "audio/voice/rin/v0178_rin.ogg"
    rin "「别急着胡思乱想。这枚『留声铜筒』的唱针和发条在昨晚的震荡里卡死了，我带回工坊用我的黄铜怀表发条给它做个替换——等今晚终极审诗圆桌前，我们就能亲耳听见克莱因首席留下的最后声音！」"

    show shiori determined at pos_left, speaking_focus
    voice "audio/voice/shiori/v0179_shiori.ogg"
    shiori "「……谢谢你，凛。那留声铜筒就拜托你修复了。」"

    "走出钟室时，天色已彻底沉入压抑的铅黑。雪雾不知何时化作了夹杂冰粒的狂暴冻雨，狠狠拍打着整座钟楼的彩绘玻璃。"
    "而此刻，我掌心还紧紧攥着刚才在古谱档案阁暗屉里发现的那封被烧掉一角的密信——印着暗红樱花火漆的《绯樱家蜡封密信》。"

    hide shiori
    hide rin
    scene bg_black with curtain_night

    ## --- 暴雨夜礼拜堂：绯樱奏崩弦崩溃（CG06） + 第三场视音联觉辨伪 ---
    $ set_scene_meta(location="琉璃大礼拜堂 · 暴雨夜", time_str="20:15", chapter_title="第二幕 · 崩裂的琴弦")
    play music bgm_tragedy_confession fadein 0.8 if_changed
    scene bg_chapel_night with curtain_night
    show vignette_overlay

    play sound sfx_snow_wind
    "轰隆——！！"
    "惨白的闪电撕裂海崖夜空，冰雹砸在彩绘玫瑰窗上发出仿佛千军万马压境般的乱响。"
    "就在这片狂风暴雨之中，一缕极其凄厉、近乎疯狂自毁的大提琴独奏，竟穿透厚重的石门，撕心裂肺地在大礼拜堂里回荡！"

    "我推开大门。昏暗的烛火在穿堂狂风中东倒西歪，而向来像小太阳般明朗温暖的绯樱奏，此刻正独自坐在祭坛前，双目赤红、面无血色地疯狂拉动琴弓！"
    "那根本不是演奏——那是她在用琴弓一遍遍割开自己的胸膛，试图把满腔的恐惧与罪孽全都倾泻进这无边暴雨里！"

    voice "audio/voice/shiori/v0180_shiori.ogg"
    shiori "「奏！快停下！你的手指在流血——！」"

    play sound sfx_cello_snap
    with flash_crimson
    with vpunch

    $ unlock_cg("cg_06_kanade_cello")
    scene cg_06_kanade_cello with flash_crimson

    "——铮嘣！！！！"
    "一声刺耳欲裂的金属崩断声划破夜空！"
    "承受不住疯狂重压的羊肠缠银 A 弦骤然弹断，如同一道冰冷的银鞭狠狠抽过绯樱奏雪白的指尖！数滴滚烫的殷红血珠瞬间飞溅在黑丝绒裙摆与漫天飘落的乐谱之上！"

    voice "audio/voice/kanade/v0181_kanade.ogg"
    kanade "「啊……呜……断了……连琴弦都不要我了……」"

    "大提琴沉重地歪倒在地，绯樱奏整个人仿佛被抽干了所有力气，跌跪在散落的乐谱与碎烛泪之间，失神地凝视着自己鲜血淋漓的十指。"

    scene bg_chapel_night with dissolve
    show vignette_overlay

    "我急忙冲过去半跪在她身旁，掏出手帕小心翼翼地按住她渗血的指尖。就在低头拾起那截卷曲崩断的银弦时，一道微弱的淡紫色反光刺进了我的眼帘——"
    "在金属琴弦螺旋缠绕的细密缝隙里，竟然死死缠绕着一缕极细、极柔的淡紫银色长发！"

    $ add_evidence("ev_cello_string")

    show shiori surprised at enter_left, speaking_focus
    show kanade worried at enter_right, dimmed_idle

    voice "audio/voice/shiori/v0182_shiori.ogg"
    shiori "「奏……这截断弦上缠着的，是雾岛璃音的头发。对吧？」"

    show kanade surprised at pos_right, shake_hit
    voice "audio/voice/kanade/v0183_kanade.ogg"
    kanade "「什、什么呀小栞！哈哈哈，大概是昨天排练时不小心沾到的吧！别那么严肃啦，我的手指一点也不疼，你看——」"

    "她手忙脚乱地想把手抽回去，脸上硬生生挤出一个比哭还难看的灿烂笑容。然而她那身原本温暖炽热的橙红声波，此刻却已经彻底碎裂成了剧烈颤抖的灼红尖刺！"

    show kanade worried at pos_right, speaking_focus
    voice "audio/voice/kanade/v0184_kanade.ogg"
    kanade "「我只是觉得这雨下得太吵了，想用大提琴把雷声盖过去而已！绯樱家什么都没对我说过，我发誓——档案阁着火的时候，我一直在琴房练琴，连东翼那条走廊都没靠近过半步！」"

    play sound sfx_prism_activate
    with flash_glass
    show shiori awaken at pos_left, speaking_focus

    voice "audio/voice/shiori/v0185_shiori.ogg"
    shiori "「不要再笑着说谎了，奏！你的心音已经在流血了——让我帮你把藏在胸口的那根刺拔出来吧！」"

    hide vignette_overlay
    call run_synesthesia("syn_03_kanade")

    ## --- 绯樱奏的泪崩自白与救赎拥抱 ---
    scene bg_chapel_night with dissolve
    play music bgm_daily_snow fadein 1.5 if_changed
    show kanade broken_crying at pos_right, shake_hit
    show shiori sad at pos_left, dimmed_idle

    voice "audio/voice/kanade/v0186_kanade.ogg"
    kanade "「呜啊……对不起……对不起小栞！！是我！是我点着了古谱档案阁的灯油！！」"
    "防线彻底崩塌的刹那，绯樱奏再也绷不住那张明亮欢快的面具，掩面跪倒在地，发出了压抑已久的嚎啕大哭。"

    voice "audio/voice/kanade/v0187_kanade.ogg"
    kanade "「无声之冬开始前一天，绯樱家给我寄来了那封火漆密信……我直到那时才知道，原来十三年前制造那场惨烈铸钟大火的元凶，竟然就是我的家族——绯樱家！」"
    voice "audio/voice/kanade/v0188_kanade.ogg"
    kanade "「信里说，如果有人翻出《铸钟残录》揭穿真相、或者中断七夜仪式，十三年前靠钟魂续命的我们五个人就会当场心停惨死！我好害怕……我既怕你们知道我是罪人家族的女儿而恨我，又怕大家真的死掉……」"

    show kanade broken_crying at pos_right
    voice "audio/voice/kanade/v0189_kanade.ogg"
    kanade "「所以我才蠢到想去烧掉档案阁里记载献祭的古谱……我没想到璃音正好在上面！她冲过来拉住我的大提琴琴箱想拦我，头发缠进了备用弦里，火却一下子烧起来了……她为了护住我，竟然傻到替我顶罪……」"

    show kanade broken_crying at pos_right, tremor_anxious
    voice "audio/voice/kanade/v0190_kanade.ogg"
    kanade "「我是个胆小鬼……我根本不配做你们的同伴，更不配和大家一起合奏啊……！」"

    show shiori determined at pos_left, speaking_focus
    "窗外暴雨依旧如注，可礼拜堂里那股刺痛右眼的灼红杂音，却在她的痛哭中渐渐化作了澄澈滚烫的泪光。"
    "我走上前，没有指责，没有退缩，而是展开双臂，紧紧抱住了浑身发抖的大提琴首席。"

    show shiori sad at pos_left
    voice "audio/voice/shiori/v0191_shiori.ogg"
    shiori "「别说傻话了，奏。十三年前你才只有五岁——绯樱家旧主犯下的罪孽，凭什么要由你一个人背负？」"
    voice "audio/voice/shiori/v0192_shiori.ogg"
    shiori "「而且，那封密信里一定藏着恶意欺骗你的谎言。璃音冒死护住残卷，凛拼命修复留声铜筒，纱夜独自祈祷赎罪……大家都不是彼此的敌人。真正的秘密，就在明夜的终极审诗圆桌里。」"

    $ add_bond("kanade", 1)
    show kanade gentle at pos_right, speaking_focus
    voice "audio/voice/kanade/v0193_kanade.ogg"
    kanade "「……小栞……你的怀抱，好暖啊……明明手总是冰冰凉凉的，却比烛火还要温暖……」"
    "她在我的肩头轻轻抽泣了片刻，终于抬起染着泪光的翠绿眼眸，重新握紧了缠着白色手帕的右手。"
    voice "audio/voice/kanade/v0194_kanade.ogg"
    kanade "「好……我不再逃避了。无论十三年前的真相有多残酷，我都和你们一起面对！」"

    hide shiori with dissolve
    hide kanade with dissolve
    scene bg_black with curtain_night

    "暴雨渐渐停歇，重新化作无声纷飞的细雪。"
    "距离最终的「终夜审诗」只剩最后一个深夜。四位少女各自怀揣着尚未倾尽的心事，在雪月微光下静候着黎明前的最后一丝宁静。"

    jump act2_bonds_hub
