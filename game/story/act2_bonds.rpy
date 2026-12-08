## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 幕间：终夜前夕 · 四少女心扉私语（Act II Interlude: Midnight Confessions）

default bonds_visited = []

label act2_bonds_hub:
    stop music fadeout 0.8
    scene bg_black with curtain_night
    $ bonds_visited = []
    $ unlock_chapter("act2_bonds")

    $ set_scene_meta(location="少女寝室 · 雪夜长廊", time_str="22:30", chapter_title="幕间 · 终夜前夕的私语")

    centered "{size=+10}{color=#F2D48E}幕间 · 终夜前夕的私语{/color}{/size}\n\n{color=#B8E0F6}Interlude : Whispers Beneath the Snow Moon{/color}"
    pause 0.5

    play music bgm_moonlight_bond fadein 1.4 if_changed
    scene bg_dorm_night with curtain_night
    show snow_overlay

    "狂暴的冻雨终于彻底止息，高窗外重新飘起无声的细雪。惨白的月光穿透蕾丝窗帘，将寝室的胡桃木地板切成明暗交错的琴键。"
    "明日便是最终的「终夜审诗」。克莱因首席留下的铜筒即将修复，十三年前的真相已近在咫尺。"
    "我按着隐隐发酸的右眼，走出寝室长廊——在这座孤立无援的琉璃钟楼里，距离最后的钟响，我还来得及去见两个人，听一听她们卸下防备后最真实的心跳。"

label act2_bonds_loop:
    if len(bonds_visited) >= 2:
        jump act2_bonds_finish

    scene bg_dorm_night with dissolve
    show snow_overlay
    play music bgm_moonlight_bond fadein 1.2 if_changed

    if len(bonds_visited) == 0:
        $ set_scene_meta(location="少女寝室 · 雪夜长廊", time_str="22:40", chapter_title="幕间 · 终夜前夕的私语")
        "夜色还深，我还可以去陪伴两位同伴。此刻，该先走向谁的灯火？"
    else:
        $ set_scene_meta(location="少女寝室 · 雪夜长廊", time_str="23:25", chapter_title="幕间 · 终夜前夕的私语")
        "雪夜已近尾声。在真正踏入终夜审诗之前，我还有最后一次独处的机会——再去见另一位同伴吧。"

    menu:
        "走向烛火未熄的琉璃大礼拜堂，寻找月咏纱夜" if "saya" not in bonds_visited:
            $ bonds_visited = list(bonds_visited) + ["saya"]
            $ night_bond_choice = "saya"
            call bond_scene_saya
            jump act2_bonds_loop

        "登上青铜齿轮钟室阁楼，寻找熬夜修表盘的黑曜凛" if "rin" not in bonds_visited:
            $ bonds_visited = list(bonds_visited) + ["rin"]
            $ night_bond_choice = "rin"
            call bond_scene_rin
            jump act2_bonds_loop

        "前往余烬未熄的古谱档案阁窗台，寻找雾岛璃音" if "rion" not in bonds_visited:
            $ bonds_visited = list(bonds_visited) + ["rion"]
            $ night_bond_choice = "rion"
            call bond_scene_rion
            jump act2_bonds_loop

        "停在散发着松香气息的寝室长廊外，寻找绯樱奏" if "kanade" not in bonds_visited:
            $ bonds_visited = list(bonds_visited) + ["kanade"]
            $ night_bond_choice = "kanade"
            call bond_scene_kanade
            jump act2_bonds_loop


## ============================================================================
## 1. 月咏纱夜 · 烛火下的腕伤与无声赎罪
## ============================================================================
label bond_scene_saya:
    $ set_scene_meta(location="琉璃大礼拜堂 · 深夜烛火", time_str="23:00", chapter_title="幕间 · 纱夜的赎罪")
    hide snow_overlay
    scene bg_chapel_night with curtain_night
    show gold_dust_overlay

    "大礼拜堂里只剩祭坛前两支尚未燃尽的白烛。月咏纱夜没有披她惯常的黑纱斗篷，只穿着单薄的修院礼服，静静坐在第一排长椅上。"
    "听见我的脚步声，她下意识把左手藏进裙摆深处，却因为慢了半拍，露出了那截已然解开黑蕾丝护腕的苍白手腕——一道淡粉色的陈旧烫伤疤痕，宛如冰霜裂纹般横亘在细腻的肌肤上。"

    show saya praying at enter_right, dimmed_idle
    show shiori neutral at enter_left, speaking_focus

    voice "audio/voice/shiori/v0084_shiori.ogg"
    shiori "「纱夜学姐……那道伤，是三年前旧钟楼偏殿失火时留下的吧？」"

    show saya surprised at pos_right, speaking_focus
    show shiori neutral at pos_left, dimmed_idle
    voice "audio/voice/saya/v0085_saya.ogg"
    saya "「……还是被你看见了呢，栞。」"

    show saya guilty at pos_right
    voice "audio/voice/saya/v0086_saya.ogg"
    saya "「三年前那晚，璃音为了抢救古谱冲进着火的偏殿。我冲进去拉她，烧断的烛架砸下来时，我用左手挡了一下……从那以后，我就一直用黑蕾丝把它遮起来，生怕大家看了觉得触目惊心。」"

    show saya sad at pos_right
    voice "audio/voice/saya/v0087_saya.ogg"
    saya "「其实……每当夜深人静，我闭上眼听见火星噼啪作响，脑海里浮现的却不止是三年前那场火。我总是梦见更久以前——满天赤红的大火里，有个银色头发的小女孩抓着我的衣角，而我却因为害怕和浓烟，松开了她的手……」"

    "她的声音很轻，在我的视音视野里化作一缕极淡、却沉重得几乎要坠落地面的暗绯色微光。"

    show shiori sad at pos_left, speaking_focus
    show saya sad at pos_right, dimmed_idle
    voice "audio/voice/shiori/v0088_shiori.ogg"
    shiori "「学姐，所以你才总是那么克制、那么拼命地想替所有人扛下一切吗？哪怕被误会成破坏乐谱的凶手，也甘愿一声不吭地接受审诗……」"

    show saya crying at pos_right, speaking_focus
    voice "audio/voice/saya/v0089_saya.ogg"
    saya "「因为只有站在最前面挡住所有风雪，我才不会再一次松开重要之人的手啊……」"
    "晶莹的泪珠终于滑落圣歌队首席冰冷端庄的脸颊。她颤抖着从心口内袋里取出一件珍藏了十三年的小物件，轻轻递到我的掌心——"

    "那是一条已然褪色的幼年黑色蕾丝发带，布料边缘还留着淡淡的火烤焦痕，内侧用极细的银线绣着一只振翅欲飞的小白鹭。"

    $ add_evidence("ev_silver_ribbon")

    voice "audio/voice/saya/v0090_saya.ogg"
    saya "「这是十三年前我不知为何一直死死攥在手里的旧物……直到看见名册残页上你的姓氏，我才终于明白它原本属于谁。对不起，栞……十三年前，我没能保护好你。」"

    menu:
        "握住月咏纱夜冰凉微颤的左手，我想对她说……"

        "「学姐，谢谢你替我保管它整整十三年——现在，换我来牵紧你的手了。」":
            $ add_bond("saya", 3)
            show shiori blush at pos_left, speaking_focus
            "我没有避开那道淡粉色的烫伤疤痕，反而轻轻合拢掌心，将她冰冷的左腕连同那条黑蕾丝发带一起包裹在自己的温度里。"
            voice "audio/voice/shiori/v0091_shiori.ogg"
            shiori "「你没有抛下我，学姐。你带着这条发带，一直在替我记住那段我忘掉的光阴。明天无论主钟降下什么审判，我都不会让你一个人挡在前面。」"
            show saya blush at pos_right, speaking_focus
            voice "audio/voice/saya/v0092_saya.ogg"
            saya "「栞……你的掌心，和梦里那道温暖的光一模一样……」"
            show saya gentle_smile at pos_right
            voice "audio/voice/saya/v0093_saya.ogg"
            saya "「嗯。这一次，哪怕与整座琉璃钟楼为敌，我也绝不会再放开你的手。」"

        "「不要再把过去当成赎罪的枷锁了，我们一起活过明天吧。」":
            $ add_bond("saya", 2)
            show shiori determined at pos_left, speaking_focus
            voice "audio/voice/shiori/v0094_shiori.ogg"
            shiori "「三年前你救了璃音，昨夜你又想救我们所有人。学姐的温柔从来不是罪孽，而是支撑着大家的光。」"
            show saya gentle_smile at pos_right, speaking_focus
            voice "audio/voice/saya/v0095_saya.ogg"
            saya "「……真拿你没办法呢。明明平日里话那么少，关键时刻却总能说出让人忍不住掉眼泪的话。」"
            "她拭去眼角的泪痕，重新系上黑蕾丝护腕，唇角绽开了一抹真正卸下重担的圣洁微笑。"

    "烛火轻轻跳动了一下。暗绯色的声波不再沉重，而是如温柔的夜曲般与我的呼吸缓缓共振。"
    hide shiori with dissolve
    hide saya with dissolve
    hide gold_dust_overlay
    return


## ============================================================================
## 2. 黑曜凛 · 齿轮阁楼上的热茶与傲娇托付
## ============================================================================
label bond_scene_rin:
    $ set_scene_meta(location="青铜齿轮钟室 · 阁楼工坊", time_str="23:05", chapter_title="幕间 · 凛的发条")
    hide snow_overlay
    scene bg_clockwork_room with curtain_night
    show gold_dust_overlay

    "沿着铁梯爬上钟室一隅的狭小工坊，提灯昏黄的光晕正笼罩着一张堆满精密齿轮、镊子与机械图纸的橡木工作台。"
    "黑曜凛正戴着单边放大镜片，神情无比专注地将自己那枚心爱的黄铜怀表拆解开来，小心翼翼地把一根纤细的蓝钢游丝装进克莱因首席的留声铜筒里。"
    "台灯旁还冒着热气地摆着两只粗糙的锡杯，里头泡着浓苦的伯爵红茶。"

    show rin thinking at enter_right, dimmed_idle
    show shiori neutral at enter_left, speaking_focus

    voice "audio/voice/shiori/v0096_shiori.ogg"
    shiori "「凛……你把自己的怀表拆掉了吗？那不是你从不离身的宝贝？」"

    show rin surprised at pos_right, speaking_focus
    voice "audio/voice/rin/v0097_rin.ogg"
    rin "「呜哇——！你走路怎么跟猫一样没声音啊白鹭栞！差点让我把游丝镊歪了！」"

    show rin annoyed at pos_right
    voice "audio/voice/rin/v0098_rin.ogg"
    rin "「什么宝贝不宝贝的，怀表不过是计量时间的铁壳子罢了。比起明天能救命的留声铜筒，拆一根游丝算什么损失——诺，右边那杯红茶还没凉，要喝就自己拿，别傻站着吹冷风。」"

    "她嘴上依旧带着惯常的锋利毒舌，可我的视音视野却忠实地映出——那道原本笔直冷硬的琥珀金声波，此刻正带着一圈慌乱又柔和的暖色微颤。"

    show shiori neutral at pos_left, speaking_focus
    show rin neutral at pos_right, dimmed_idle
    voice "audio/voice/shiori/v0099_shiori.ogg"
    shiori "「谢谢。……凛，这三年来，你其实一直很害怕吧？」"

    show rin blush at pos_right, shake_hit
    voice "audio/voice/rin/v0100_rin.ogg"
    rin "「哈！？谁、谁害怕了！我可是纯粹的机械唯物主义者，怎么可能怕这种装神弄鬼的玻璃塔——」"

    "她反驳到一半，手指却忽然停在了散落的黄铜齿轮之上。工坊里只剩下巨大主轴缓慢转动的低沉滴答声。"
    show rin vulnerable at pos_right, speaking_focus
    voice "audio/voice/rin/v0101_rin.ogg"
    rin "「……好吧，算你猜对了。」"
    voice "audio/voice/rin/v0102_rin.ogg"
    rin "「三年前旧偏殿烧起来的时候，滚烫的铜管差点砸在我眼前。那时候我就突然觉得……这世上所有美丽又脆弱的东西，不管是管风琴、乐谱，还是每天一起吵吵闹闹的笨蛋同伴，只要一个齿轮卡死，就会在眨眼间全化作灰烬。」"

    show rin vulnerable at pos_right
    voice "audio/voice/rin/v0103_rin.ogg"
    rin "「所以我拼命算频率、改拍号、嘴硬骂你们太天真……我以为只要把所有情感都当成无用的误差剔除掉，就算真的失去谁，我也不会痛。结果——还是彻底失败了啊。」"

    "冷傲的机械钟表匠微微低下头，琥珀色眼瞳里时钟刻度般的高光在暖灯下柔和得像融化的蜜糖。"

    menu:
        "接过那杯温热的红茶，我看着微微低头的黑曜凛……"

        "「别说失败了，凛。正是因为你默默算了三年，我们才能活到现在。」":
            $ add_bond("rin", 3)
            show shiori blush at pos_left, speaking_focus
            voice "audio/voice/shiori/v0104_shiori.ogg"
            shiori "「改拍号救了第一夜的大家，带我解开五钟暗格，现在又拆了自己的怀表修复铜筒……凛明明比谁都在意大家，却总把功劳藏在毒舌后面。」"
            show rin blush at pos_right, speaking_focus
            voice "audio/voice/rin/v0105_rin.ogg"
            rin "「笨、笨蛋！谁要你突然一本正经地总结这些啊！真是毫无效率的煽情！」"
            "她耳根红得几乎要滴出血来，却突然凑近半步，拿起精致的黄铜小镊子，极其轻柔地替我扶正了领口微微歪斜的银色音叉胸针。"
            show rin soft_smile at pos_right
            voice "audio/voice/rin/v0106_rin.ogg"
            rin "「听好了，白鹭栞。明天上了审诗圆桌，你要是敢一个人逞强把所有担子往自己肩上扛……我就拿我这堆拆下来的青铜零件把你敲醒。我们五个，一个零件都不许少。」"

        "「既然发条已经装进铜筒里了，明天我们就一起把那口破钟拆掉吧。」":
            $ add_bond("rin", 2)
            show shiori determined at pos_left, speaking_focus
            voice "audio/voice/shiori/v0107_shiori.ogg"
            shiori "「机械也好、音律也罢，只要我们站在同一边，就没有解不开的死结。」"
            show rin smirk at pos_right, speaking_focus
            voice "audio/voice/rin/v0108_rin.ogg"
            rin "「哼，这话听着还算有点逻辑。留声铜筒的唱针已经校准完毕——明天就让那座装神弄鬼的破钟，见识一下真正调音师与钟表匠的联手吧！」"
            show rin soft_smile at pos_right
            "她嘴角勾起一抹发自内心的浅笑，与我轻轻碰了碰手里温热的锡杯。"

    hide shiori with dissolve
    hide rin with dissolve
    hide gold_dust_overlay
    return


## ============================================================================
## 3. 雾岛璃音 · 余烬窗台与双月倒影的诗语
## ============================================================================
label bond_scene_rion:
    $ set_scene_meta(location="古谱档案阁 · 月光窗台", time_str="23:10", chapter_title="幕间 · 璃音的双月")
    hide snow_overlay
    scene bg_archive_fire with curtain_night
    show snow_overlay

    "白日的烈火早已彻底熄灭，只余木炭微弱的冷灰气息。破碎的天窗与拱形窗框之外，一轮被雪雾晕开的双重银月正高悬在黑蓝夜空之上。"
    "雾岛璃音换了一身干净的浅蓝丝绒披肩，静静坐在冰凉的石窗台边。她膝上放着一把小巧的便携凯尔特竖琴，修长的手指正无声地掠过尚未拨响的银弦。"

    show rion neutral at enter_right, dimmed_idle
    show shiori neutral at enter_left, speaking_focus

    voice "audio/voice/shiori/v0109_shiori.ogg"
    shiori "「璃音？这里风这么大，你的身体还没恢复，怎么又跑回档案阁来了？」"

    show rion mysterious_smile at pos_right, speaking_focus
    show shiori neutral at pos_left, dimmed_idle
    voice "audio/voice/rion/v0110_rion.ogg"
    rion "「因为……只有站在这片灰烬里，才能同时看见两轮月亮呀。」"
    "她轻轻指向窗外——一轮明月悬于夜空，另一轮则清晰地倒映在地面尚未融尽的半块冰蓝琉璃残片之中。"

    show rion weak at pos_right
    voice "audio/voice/rion/v0111_rion.ogg"
    rion "「就像白鹭同学一样呢。一个站在我面前，温柔地拉着我的手；另一个，却被关在百米高的主钟里，独自熬过了十三年的寒冬。」"

    show shiori sad at pos_left, speaking_focus
    show rion weak at pos_right, dimmed_idle
    voice "audio/voice/shiori/v0112_shiori.ogg"
    shiori "「璃音……你早就从《铸钟残录》里，读懂我的身世了吗？」"

    show rion crying at pos_right, speaking_focus
    voice "audio/voice/rion/v0113_rion.ogg"
    rion "「嗯……三年前我就隐约猜到了，今天冲进火海抢出完整残卷时，终于彻底确认了。」"
    voice "audio/voice/rion/v0114_rion.ogg"
    rion "「对不起，白鹭同学……白天我之所以撒谎顶罪，不仅仅是为了保护害怕得发抖的奏。我更自私地希望——只要审诗圆桌草草处决了我，你就永远不必想起十三年前那场大火，不必知道自己当年为了救我们四个，把半个灵魂都留在了钟里……」"

    "淡紫色的微光顺着她的泪水在月色下缓缓流淌，轻盈得仿佛随时会随雪风散去，却又坚韧得令人心疼。"

    menu:
        "走近月光下的窗台，我轻轻握住璃音略显冰凉的指尖……"

        "「别说自私，璃音。如果当年我真的留下了半个梦，那一定是为了今天能再遇见你。」":
            $ add_bond("rion", 3)
            show shiori blush at pos_left, speaking_focus
            voice "audio/voice/shiori/v0115_shiori.ogg"
            shiori "「被你拼命保护着的感觉，其实并不痛苦，反而很温暖。所以，明天无论记起多么可怕的过去，我都不怕——因为有你在身边替我读完这首诗。」"
            show rion blush at pos_right, speaking_focus
            voice "audio/voice/rion/v0116_rion.ogg"
            rion "「……白鹭同学真犯规呢。平日里总是清清冷冷的，说出情诗一样的句子时，竟然连耳尖都红了……」"
            show rion resolved at pos_right
            voice "audio/voice/rion/v0117_rion.ogg"
            rion "「那我们拉钩吧。如果明天破晓真的会降临在蚀声海崖，请把你找回来的那半个梦，分我一点点——我要用竖琴把它写成这世上最温柔的新乐章。」"

        "「我不会让任何人替我牺牲，也不想再丢下你们中的任何一个。」":
            $ add_bond("rion", 2)
            show shiori determined at pos_left, speaking_focus
            voice "audio/voice/shiori/v0118_shiori.ogg"
            shiori "「过去是我忘了你们，可现在我清楚地记着你们每一个人的心音。明天，换我们一起把那座吃人的钟楼改写。」"
            show rion resolved at pos_right, speaking_focus
            voice "audio/voice/rion/v0119_rion.ogg"
            rion "「……嗯。白鹭同学的眼睛，比窗外的双月还要明亮。这一次，我绝不会再独自躲进阴影里了。」"

    "她轻轻拨动竖琴的最低音弦，一缕澄澈悠远的银月琶音融入漫天细雪，仿佛提前奏响了告别漫长寒冬的前奏。"
    hide shiori with dissolve
    hide rion with dissolve
    hide snow_overlay
    return


## ============================================================================
## 4. 绯樱奏 · 松香、热可可与卸下面具后的誓言
## ============================================================================
label bond_scene_kanade:
    $ set_scene_meta(location="少女寝室 · 窗畔夜话", time_str="23:15", chapter_title="幕间 · 奏的新弦")
    hide snow_overlay
    scene bg_dorm_night with curtain_night
    show snow_overlay

    "刚回到寝室走廊转角，一股浓郁香甜的热可可香气便混着大提琴松香的微苦钻进了鼻尖。"
    "绯樱奏正抱着两只冒着白汽的陶瓷马克杯靠在窗边，右手的指尖工工整整地缠着白色纱布。平日里总是张扬飞舞的高侧马尾此刻松松垂落肩头，让她少了平日那股喧闹的锋芒，多出几分令人心软的静谧温柔。"

    show kanade worried at enter_right, dimmed_idle
    show shiori neutral at enter_left, speaking_focus

    voice "audio/voice/shiori/v0120_shiori.ogg"
    shiori "「奏？这么晚了还不休息吗？你的手刚才流了那么多血……」"

    show kanade gentle at pos_right, speaking_focus
    show shiori neutral at pos_left, dimmed_idle
    voice "audio/voice/kanade/v0121_kanade.ogg"
    kanade "「嘿嘿，刚去琴房把断掉的 A 弦换上全新的银缠弦啦！顺便借厨房炉子煮了点热可可，想着小栞今晚肯定也睡不着，就端来门口碰碰运气。」"

    "她小心翼翼地把温热的杯子塞进我手心。凑近了才发现，她那双翠绿如琉璃般的眼眸还有些红肿，像雨后被洗得发亮的绿叶。"

    show kanade neutral at pos_right
    voice "audio/voice/kanade/v0122_kanade.ogg"
    kanade "「说起来……我一直很怕被大家讨厌呢。」"
    voice "audio/voice/kanade/v0123_kanade.ogg"
    kanade "「从小在绯樱家，大人们就总对我说：『奏，你要一直保持灿烂的笑容，做人群里最耀眼的那盏灯，这样才配得上乐院创立家族的血脉。』所以我习惯了无论多难过、多害怕，都先大声笑出来，好像只要笑得够响，噩梦就不会追上来一样。」"

    show kanade worried at pos_right
    voice "audio/voice/kanade/v0124_kanade.ogg"
    kanade "「今天在礼拜堂里，把那么丑陋、那么懦弱的眼泪全都哭在你面前……小栞，你会不会觉得，原来绯樱奏根本不像大家以为的那么坚强呀？」"

    "她的声音微微放轻，在我的视野中化作柔和澄澈的暖樱色波纹，没有一丝一毫的伪装与锯齿。"

    menu:
        "捧着滚烫的可可杯，我凝视着卸下阳光面具的绯樱奏……"

        "「不会。能把眼泪交给我看的奏，比强颜欢笑时真实可爱一百倍。」":
            $ add_bond("kanade", 3)
            show shiori blush at pos_left, speaking_focus
            voice "audio/voice/shiori/v0125_shiori.ogg"
            shiori "「一直当照亮别人的烛火，其实很烫也很累吧？以后难过的时候，不必勉强笑出来——就像今晚一样，随时可以靠在我肩上休息。」"
            show kanade blush at pos_right, speaking_focus
            voice "audio/voice/kanade/v0126_kanade.ogg"
            kanade "「呜哇……小栞你突然这么直球地夸我『可爱』，我的心脏差点漏跳一拍啦！」"
            show kanade playful at pos_right
            "她脸颊瞬间染上酒红般绚烂的绯色，随即破涕为笑，张开双臂轻轻把我连同热可可一起拥进暖融融的怀里。"
            show kanade bright_smile at pos_right
            voice "audio/voice/kanade/v0127_kanade.ogg"
            kanade "「决定了！明天上了审诗圆桌和钟楼顶端，就算缠着纱布的手指再疼，我也要拉出这辈子最响亮、最滚烫的大提琴低音，把所有企图把小栞带走的钟声全都轰飞！」"

        "「正因为我们都曾害怕过，明日并肩而立的旋律才会无坚不摧。」":
            $ add_bond("kanade", 2)
            show shiori determined at pos_left, speaking_focus
            voice "audio/voice/shiori/v0128_shiori.ogg"
            shiori "「奏已经换上了新弦，不是吗？家族的过去终究只是过去，明天由你亲手拉响的音符才属于真正的绯樱奏。」"
            show kanade bright_smile at pos_right, speaking_focus
            voice "audio/voice/kanade/v0129_kanade.ogg"
            kanade "「嗯！小栞说得没错！明日之战，就看我用全新的 A 弦给那座傲慢的琉璃主钟一点颜色瞧瞧吧！」"

    "香甜的可可暖意顺着指尖一直漫进胸口。窗外雪月正明，少女们彼此托付的微光，已悄然汇聚成足以抗衡千年冰雾的力量。"
    hide shiori with dissolve
    hide kanade with dissolve
    hide snow_overlay
    return


## ============================================================================
## 幕间收束：迈向终夜审诗（兜底确保 ev_silver_ribbon 交接无软锁）
## ============================================================================
label act2_bonds_finish:
    scene bg_corridor_glass with curtain_night
    show snow_overlay
    play music bgm_moonlight_bond fadein 1.2 if_changed
    $ set_scene_meta(location="琉璃共鸣长廊", time_str="23:50", chapter_title="幕间 · 终夜将至")

    "经过高塔外廊的拱形玻璃门时，一缕深沉而滚烫的大提琴试音旋律忽然顺着飘雪的夜风漫了进来。我放轻脚步驻足望去——"

    hide snow_overlay
    $ unlock_cg("cg_15_rooftop_snow_duet")
    scene cg_15_rooftop_snow_duet with prism_dissolve
    pause 0.9

    "银月高悬的钟楼雪夜露台之上，绯樱奏正倚着覆满薄雪的石栏，专注而温柔地拉动换上新弦的大提琴；而平日总是嘴硬嫌吵的黑曜凛，此刻竟静静抱臂靠在身侧的栏杆旁，微微垂眸倾听，冷峻的侧脸在漫天细雪与月辉下泛起一抹极浅却无比安宁的笑意。"
    "没有争执，没有猜忌，唯有大提琴温热的共振与雪片坠落的轻响交织成今夜最动人的前奏。我悄然收起脚步，不忍打扰这片刻的宁静，只将这份温暖牢牢刻进眼底。"

    scene bg_corridor_glass with dissolve
    show snow_overlay

    if not has_evidence("ev_silver_ribbon"):
        "正当我踏出寝室长廊、准备前往审判厅与众人汇合时，月咏纱夜静静迎面走来。她在彩绘玻璃透下的冰蓝月光里停住脚步，神色温柔而带着一丝释然的愧疚。"
        show saya gentle_smile at enter_center, speaking_focus
        voice "audio/voice/saya/v0130_saya.ogg"
        saya "「栞，在最终的审诗圆桌开始之前，有一样我珍藏了十三年的旧物，我想此刻理应物归原主了。」"
        "她轻轻摊开掌心，将一条边缘带着微弱焦痕、内侧以银线绣着振翅小白鹭的褪色黑蕾丝发带，郑重地放进我的手中。"
        $ add_evidence("ev_silver_ribbon")
        show saya sad at pos_center
        voice "audio/voice/saya/v0131_saya.ogg"
        saya "「这是十三年前那场大火里我紧攥不放的记忆碎片。无论待会儿我们将面对怎样的真相……请一定记得，我们五人早在很久以前，就曾紧握过彼此的手。」"
        hide saya with dissolve

    play sound sfx_clock_13
    with flash_glass
    with vpunch

    "——咚！！"
    "整座圣塞西莉亚琉璃钟楼轰然震动！这一次，钟声不再冰冷机械，而是挟裹着仿佛要将整座海崖拖入深渊的狂暴低频嗡鸣！"

    bell_decree "『终夜已至。审诗天平最终降临——请五位乐师即刻赴约，揭晓最后之伪音！』"

    "我将所有收集到的音骸物证妥善贴近心口，深吸一口冰冷的雪夜空气，迈步走向灯火通明、却暗流汹涌的审诗圆桌审判厅。"

    hide snow_overlay
    scene bg_black with curtain_night

    if current_loop >= 2:
        jump ngp_foundry_mirror_start
    else:
        jump act3_start
