## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 第三幕：终夜审诗（Act III: Nocturne of the Final Audit）

label act3_start:
    stop music fadeout 0.8
    scene bg_black with curtain_night
    $ unlock_chapter("act3")
    $ set_scene_meta(location="审诗圆桌审判厅", time_str="00:00", chapter_title="第三幕 · 终夜审诗")

    centered "{size=+10}{color=#F2D48E}第三幕 · 终夜审诗{/color}{/size}\n\n{color=#B8E0F6}Act III : Nocturne of the Final Audit{/color}"
    pause 0.6

    play music bgm_trial_debate fadein 1.2 if_changed
    scene bg_roundtable_trial with trial_swipe
    show gold_dust_overlay
    show shard_float_overlay

    "审判厅的穹顶已经不堪重负。狂暴的雪风顺着彩绘玻璃震裂的缝隙呼啸灌入，十二座青铜烛台火舌狂舞，将黑曜石圆桌映照得如同置身末日祭坛。"
    "然而与昨日截然不同的是——此刻并肩踏入圆桌的五位少女，眼神里早已不再有猜疑的寒冰，只剩下破釜沉舟的清澈。"

    show rin serious at enter_right, speaking_focus
    show shiori determined at enter_left, dimmed_idle

    voice "audio/voice/rin/v0195_rin.ogg"
    rin "「所有零件都严丝合缝了。白鹭栞，在那个装神弄鬼的天平开始叫嚣之前——先听听克莱因首席留给我们的第一段证言吧！」"

    "黑曜凛将装入蓝钢怀表游丝的黄铜唱针轻轻压上《克莱因首席的留声铜筒》。齿轮咬合，发出古老而沙哑的旋转声——"

    play sound sfx_cylinder_play
    pause 0.7

    "一阵细密的沙沙底噪后，克莱因首席那道熟悉却极度虚弱的嗓音，宛如跨越十三年的寒风般在审判厅中央缓缓响起——"

    voice "audio/voice/klein/v0196_klein.ogg"
    klein "『……如果你们听见这段录音，说明「无声之冬」已经越过了我能压制的极限。』"
    voice "audio/voice/klein/v0197_klein.ogg"
    klein "『请原谅我隐瞒了十三年。圣塞西莉亚的七夜合奏从来不是什么荣耀选拔——十三年前的冬至夜，绯樱家旧主企图以五名拥有绝对音感的幼女为活体共鸣炉，强行炼制「声骸铸钟」……』"
    voice "audio/voice/klein/v0198_klein.ogg"
    klein "『那夜引发了吞噬旧礼拜堂的「苍穹赤火」。浓烟与次声波几乎夺走了当年只有三到五岁的你们全部的生机……』"

    show kanade broken_crying at enter_center, shake_hit
    voice "audio/voice/kanade/v0199_kanade.ogg"
    kanade "「……十三年前的冬至夜……『苍穹赤火』……原来家族隐瞒的，真的是这么残忍的罪孽……」"

    show saya surprised at pos_far_left
    voice "audio/voice/saya/v0200_saya.ogg"
    saya "「那么……我们五个当年之所以活了下来，难道真的是因为……」"

    voice "audio/voice/klein/v0201_klein.ogg"
    klein "『至于今夜子时我为何要走向地下玻璃棺，以及当年究竟是谁用半条命锁住了主钟的吞噬——』"

    play sound sfx_clock_13
    with flash_crimson
    with vpunch

    "——铛！！！！"
    "一声暴怒般的巨响猛然打断了铜筒的旋转！悬浮在穹顶之下的黄金审诗天平迸发出刺目欲盲的金光，狂暴的声浪直接震飞了半空飘浮的灰烬！"

    bell_decree "『亵渎律令者，休得绕过审诗！最终之夜已至，五位乐师必须亲口于天平之前还原全部罪证与真相！』"
    bell_decree "『若有一毫虚言、若裁决失衡——苍穹琉璃主钟将于此刻降下终焉裂音！』"

    show rion resolved at pos_far_right, speaking_focus
    voice "audio/voice/rion/v0202_rion.ogg"
    rion "「钟楼害怕了……它在害怕我们亲手把十三年前的真相拼凑完整！」"

    show shiori determined at pos_left, speaking_focus
    voice "audio/voice/shiori/v0203_shiori.ogg"
    shiori "「既然如此，我们就不躲、不逃！把收集到的全部音骸物证、把所有人的泪水与真相，全都摆上这座审诗圆桌——」"
    voice "audio/voice/shiori/v0204_shiori.ogg"
    shiori "「终夜审诗，现在开庭！」"

    hide shiori
    hide saya
    hide rin
    hide rion
    hide kanade
    hide gold_dust_overlay
    hide shard_float_overlay

    ## --- 终极第二次审诗圆桌（4轮连环质证） ---
    call run_trial("trial_act3")

    if _return == "failed" or not last_trial_passed:
        jump ending_bad_a

    ## --- 双重惊天反转爆发：守门人真相 + 镜中之栞现身 ---
    $ set_scene_meta(location="审诗圆桌审判厅 · 真相破晓", time_str="00:42", chapter_title="第三幕 · 双重反转")
    scene bg_roundtable_trial with flash_glass
    show gold_dust_overlay
    play music bgm_tragedy_confession fadein 1.0 if_changed

    "随着最后一击反驳落下，压迫在审判厅上的狂暴气压骤然一滞。黑曜凛迅速重新拨动铜筒的唱针，被中断的最后一段遗言终于毫无保留地响彻大厅——"

    play sound sfx_cylinder_play
    pause 0.5

    voice "audio/voice/klein/v0205_klein.ogg"
    klein "『……听好了，孩子们。根本没有什么潜伏在你们之中的凶手。』"
    voice "audio/voice/klein/v0206_klein.ogg"
    klein "『十三年期满，主钟累积的火灾残响已经突破了我的镇压上限。若我不做阻拦，今晚子时它就会直接发动全院晶化吞噬。』"
    voice "audio/voice/klein/v0207_klein.ogg"
    klein "『所以我折断了我的基准音叉，打开玻璃棺的低温阀，用我自己的肉身充当低温阻尼核心——强行将直接吞噬降级为七日审诗缓冲，敲响那一声示警的第十三裂音！』"
    voice "audio/voice/klein/v0208_klein.ogg"
    klein "『十三年来，我只是这座牢笼的守门人。孩子们，别害怕……真正的音乐从来不属于冰冷的琉璃，它只属于鲜活跳动的心脏……』"

    play sound sfx_glass_shatter
    "铜筒里传来清晰的低温霜雾喷涌声与纯银音叉震断的清越悲鸣，随后彻底归于漫长的寂静。"

    show saya crying at enter_left, speaking_focus
    voice "audio/voice/saya/v0209_saya.ogg"
    saya "「克莱因首席……您这十三年来，竟然一直是一个人在替我们挡住这座吃人的钟楼……」"

    show rin vulnerable at enter_right, speaking_focus
    voice "audio/voice/rin/v0210_rin.ogg"
    rin "「什么首席调音师……原来你一直都在拿自己的命当阻尼器啊，你这个笨蛋大人……」"

    show kanade gentle at pos_far_left
    voice "audio/voice/kanade/v0211_kanade.ogg"
    kanade "「我们之前居然还怀疑过首席、还互相猜忌……幸好小栞没有放弃追查到底！」"

    show rion crying at pos_far_right
    voice "audio/voice/rion/v0212_rion.ogg"
    rion "「可是……既然首席是守门人，我们五个人里也没有背叛者……那么，石壁上那句金粉判词——」"

    play sound sfx_prism_activate
    with flash_glass
    with vpunch

    "——嗡！！！！"
    "话音未落，悬于穹顶的巨型黄金审诗天平竟在剧烈高频共振中寸寸龟裂，轰然碎成漫天金色光砂！"
    "刺骨的冰蓝光柱自破碎穹顶倾泻而下，在黑曜石圆桌的对面凝聚出一道令所有人呼吸停滞的纤细身影——"

    hide saya
    hide rin
    hide kanade
    hide rion

    show shiori surprised at pos_left, shake_hit
    show shiori awaken as mirror_echo at pos_right, breath_idle
    play music bgm_synesthesia fadein 0.6 if_changed

    "银白偏浅蓝的微卷中长发、黑蕾丝丝带、右眼瞳仁深处燃烧着冰冷菱形水晶微光的少女——"
    "那张脸，与我一模一样！"

    voice "audio/voice/mirror_shiori/v0213_mirror_shiori.ogg"
    mirror_shiori "「真是精彩绝伦的推理啊，另一个我。」"
    voice "audio/voice/mirror_shiori/v0214_mirror_shiori.ogg"
    mirror_shiori "「克莱因那个顽固的守门人，确实替你们偷来了七天苟延残喘的时间。可你敢当着她们四个人的面，亲口念出我用声波刻在石壁上的那句判词吗？」"

    bell_decree "『五人之中，有一人正在演奏窃来的心跳。』"

    voice "audio/voice/mirror_shiori/v0215_mirror_shiori.ogg"
    mirror_shiori "「十三年前的苍穹赤火里，浓烟和声压早就夺走了她们的呼吸。是谁在四岁那年握着灼热的银音叉，把自己的半数记忆与灵魂频率作为『第零声部』铸进主钟、强行从死神手里窃回了这五条命？」"
    voice "audio/voice/mirror_shiori/v0216_mirror_shiori.ogg"
    mirror_shiori "「是我——也是你啊，白鹭栞！你右眼里每次看见声音的颜色，都是被锁在主钟冰牢里的我在替你共振！」"

    play sound sfx_heartbeat
    with flash_glass

    "轰——！！"
    "仿佛尘封了十三年的冰湖在刹那间彻底崩塌！我掌心紧攥的那条《褪色的幼年黑蕾丝发带》与《「第零声部」指挥手稿》同时绽放出刺目清光！"
    "无数被烈火烤焦、又被寒霜冰封的幼年记忆如决堤星河般疯狂涌回脑海——"

    "赤红翻腾的旧礼拜堂火海。倒在浓烟里失去声息的五岁纱夜、五岁奏、四岁凛与三岁璃音。还有哭喊着扑向齿轮拉杆的年轻克莱因。"
    "以及——四岁的我，忍着掌心被高温音叉烫伤的剧痛，流着泪笑着向那口巨大的琉璃主钟张开双臂："
    "『拿走我的记忆吧……只要能让纱夜姐姐、凛、璃音和奏继续呼吸，我愿意留一半在这里陪你。』"

    play sound sfx_prism_activate
    play music bgm_trial_climax fadein 0.8 if_changed
    with flash_glass

    hide shiori
    hide mirror_echo
    hide gold_dust_overlay
    $ unlock_cg("cg_16_stained_glass_verdict")
    scene cg_16_stained_glass_verdict with flash_glass
    with vpunch
    pause 0.7

    "彩绘玻璃穹顶之下，右眼的菱形水晶高光骤然大盛！我向前踏出决定性的一步，手中纯银音叉直指镜中之栞——"
    "冰青色的澄澈真相之波与猩红色的残响裂音在半空轰然对撞炸裂，绚烂如星火般的光纹瞬间震碎了笼罩审判厅十三年的虚妄阴影！"

    voice "audio/voice/shiori/v0217_shiori.ogg"
    shiori "「……我想起来了。全部都想起来了！」"
    voice "audio/voice/shiori/v0218_shiori.ogg"
    shiori "「石壁上那句『窃来的心跳』，从来不是什么卑劣的谋杀！那是我十三年前用半数灵魂，从火焰与死神手里为五个女孩硬生生抢回来的十三年光阴！」"

    scene bg_roundtable_trial with dissolve
    show gold_dust_overlay
    show shiori awaken at pos_left, speaking_focus
    show shiori awaken as mirror_echo at pos_right, dimmed_idle

    voice "audio/voice/mirror_shiori/v0219_mirror_shiori.ogg"
    mirror_shiori "「没错。可借来的时间终究到了偿还的期限。」"
    "镜中之栞唇角浮现出一抹既哀伤又冰冷的微笑，身影骤然化作无数凌厉的冰蓝音刃，卷起漫天雪风直冲塔顶！"
    voice "audio/voice/mirror_shiori/v0220_mirror_shiori.ogg"
    mirror_shiori "「想见识这十三年债务的终点，就登上钟楼顶端吧！在苍穹琉璃主钟之下——做出你们最后的抉择！」"

    hide mirror_echo with flash_glass
    hide shiori with dissolve
    hide gold_dust_overlay
    scene bg_black with curtain_night

    ## --- 决战前夜的片刻独白：月下琉璃露台的审诗者（CG17） ---
    $ set_scene_meta(location="高塔月光露台", time_str="01:00", chapter_title="第三幕 · 审诗者之誓")
    play music bgm_moonlight_bond fadein 1.2 if_changed
    $ unlock_cg("cg_17_shiori_moonlight_solo")
    scene cg_17_shiori_moonlight_solo with prism_dissolve
    pause 0.9

    "踏入塔顶最后一道石门之前，我独自在寒风呼啸的高塔琉璃露台停留了三秒。"
    "苍白的冬月将整片沉寂的雪海镀上银辉，银白微卷的长发在凛冽夜风中翻飞。我微微回眸，望向下方亮着微弱暖光的礼拜堂与紧随而来的四位同伴的身影。"

    voice "audio/voice/shiori/v0221_shiori.ogg"
    shiori "「十三年来，我一直以为『视音症』是让我与世界隔绝的孤独印记……可现在我终于明白，那是让我能够精准找到你们每一个人、接住每一声哭泣的礼物。」"
    voice "audio/voice/shiori/v0222_shiori.ogg"
    shiori "「走吧。作为圣塞西莉亚的审诗者，今夜，我要把真正的黎明还给大家。」"

    scene bg_black with curtain_night

    ## --- 钟楼顶端暴风雪决战（终极抉择） ---
    $ set_scene_meta(location="钟楼顶端 · 苍穹琉璃主钟", time_str="01:05", chapter_title="第三幕 · 终局抉择")
    play music bgm_tragedy_confession fadein 1.0 if_changed
    scene bg_belfry_top with curtain_night
    show snow_heavy_overlay
    show shard_float_overlay
    play sound sfx_snow_wind

    "踏上百米高的露天钟楼顶端，足以将人吹落海崖的极寒暴风雪瞬间扑面而来。"
    "头顶正中，那口宏伟绝伦却令人窒息的「苍穹琉璃主钟」正悬于黑曜石拱门之间剧烈嗡鸣。蓝白色的超频裂纹如闪电般爬满巨大钟身，每一次脉动都仿佛要将整座蚀声海崖彻底晶化。"
    "镜中之栞静静悬浮在主钟正前方，冰蓝色的眼眸倒映着下方紧紧相依的五位少女。"

    voice "audio/voice/mirror_shiori/v0223_mirror_shiori.ogg"
    mirror_shiori "「十三年一度的共鸣牢笼已经抵达顶点。想要平息主钟，只剩下古老的规则——」"
    voice "audio/voice/mirror_shiori/v0224_mirror_shiori.ogg"
    mirror_shiori "「要么，顺从《七夜绝响谱》完美奏毕旧曲，让你们五人的声音化作永恒不朽的琉璃结晶；要么，由白鹭栞你独自走入主钟核心，归还『第零声部』接替克莱因成为新的守门人，换她们四个离开海崖。」"

    "狂风卷起发丝与黑纱。然而，就在我正欲向前迈出一步时，四只温热而坚定无比的手，同时从左右紧紧攥住了我的衣袖与十指！"

    show saya gentle_smile at pos_far_left, speaking_focus
    voice "audio/voice/saya/v0225_saya.ogg"
    saya "「别想一个人走过去，栞！十三年前我松开了你的手，今晚就算天塌下来，我的女高音也会替你劈开这片雪雾！」"

    show rin smirk at pos_left, speaking_focus
    voice "audio/voice/rin/v0226_rin.ogg"
    rin "「听见没，白鹭栞？那口破钟说到底只是个按固定频率共振的玻璃壳子。只要把五道活人的心拍叠加出超越它耐受极限的新和弦——老娘就能用管风琴把它的底座齿轮当场震碎！」"

    show rion resolved at pos_right, speaking_focus
    voice "audio/voice/rion/v0227_rion.ogg"
    rion "「古老的乐谱从来不是不可改写的宿命。白鹭同学，你留给我的半个梦，我要用竖琴亲手替你抢回来！」"

    show kanade bright_smile at pos_far_right, speaking_focus
    voice "audio/voice/kanade/v0228_kanade.ogg"
    kanade "「新换的 A 弦早就饥渴难耐啦！去它的《绝响谱》，去它的家族原罪——小栞，举起你的纯银音叉，指挥我们奏响属于我们五个人的曲子吧！！」"

    "四道炽热澄澈的声波在暴风雪中交织成璀璨的虹彩：深绯、琥珀金、薰衣草紫、炽热赤樱——它们毫无畏惧地奔涌而来，轻轻托起了我胸口那道孤独了十三年的冰蓝孤光！"

    hide saya
    hide rin
    hide rion
    hide kanade

    show shiori awaken at pos_center, speaking_focus
    $ _te_ok, _te_detail = check_true_end_eligible()
    $ _ngp_ok, _ngp_detail = check_true_ngp_eligible()

    if current_loop >= 2 and _ngp_ok:
        "我的右眼流淌着完整而炽热的星海微光！《镜面逆写绝响总谱》与镜中之栞的回声正与我掌心的纯银音叉彻底合鸣——这一次，连地底的水压管风琴厅也已做好共振准备，我们足以奏响超越旧谱与宿命的《终夜之外》！"
    elif _te_ok:
        "我的右眼不再刺痛。所有收集齐备的音骸物证、悬钟解开的五声谐振、以及与四位同伴紧紧相连的滚烫心律，在这一瞬化作了足以震碎苍穹的破晓之力！"
    else:
        "狂风肆虐，主钟的压迫感几乎令胸口窒息。或许我们之间还差了一点彻底贯通彼此的共鸣、或是遗落了某件足以撼动主钟的记忆碎片……但我仍必须在此刻，为所有人做出最后的抉择。"

    menu:
        "面对轰鸣欲裂的苍穹琉璃主钟与镜中之栞，白鹭栞的最终抉择是……"

        "{color=#7CE8FF}✦【终夜之外】呼唤镜面之声，以双栞与五人之名奏响破晓终章！{/color}" if (current_loop >= 2 and _ngp_ok):
            voice "audio/voice/shiori/v0229_shiori.ogg"
            shiori "「这一次，谁也不必被留在冰冷的玻璃钟里！镜面之声已与我合一——各位，奏响《镜面逆写绝响总谱》，迎接真正属于我们的终夜之外！」"
            hide shiori with flash_glass
            hide snow_heavy_overlay
            hide shard_float_overlay
            jump ending_true_ngp_beyond

        "{color=#F2D48E}✦ 以五人之名，奏响破晓的第五和弦！{/color}" if _te_ok:
            voice "audio/voice/shiori/v0230_shiori.ogg"
            shiori "「我们既不归还任何人的心跳，也绝不把未来交给冰冷的旧谱——」"
            voice "audio/voice/shiori/v0231_shiori.ogg"
            shiori "「听好了，另一个我！这十三年来她们给我的爱与信任，早已不再是借来的回声！来吧各位——奏响属于我们五人的《破晓第五和弦》！」"
            hide shiori with flash_glass
            hide snow_heavy_overlay
            hide shard_float_overlay
            jump ending_true

        "独自留在钟楼，替众人接替守门人之责":
            show shiori sad at pos_center
            voice "audio/voice/shiori/v0232_shiori.ogg"
            shiori "「……对不起，纱夜、凛、璃音、奏。我绝不能拿你们的性命去赌那万分之一的胜算。」"
            voice "audio/voice/shiori/v0233_shiori.ogg"
            shiori "「这笔十三年前的债，原本就是由我签下的。让我走进主钟吧——请带着我那一份自由，走出这片无声的雪雾。」"
            hide shiori with dissolve
            hide snow_heavy_overlay
            hide shard_float_overlay
            jump ending_normal

        "顺从旧《绝响谱》，归还窃来的心跳沉入琉璃棺":
            show shiori sad at pos_center
            voice "audio/voice/shiori/v0234_shiori.ogg"
            shiori "「……也许我们从十三年前起，就本该属于这片寂静。既然无法逃离无声之冬……那就让我们一音不差地，把这首安魂曲奏到终点吧。」"
            hide shiori with dissolve
            hide snow_heavy_overlay
            hide shard_float_overlay
            jump ending_bad_b
