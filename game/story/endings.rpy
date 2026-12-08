## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 四大结局：破晓的第五和弦 / 无声雪雾的守钟人 / 第十三声裂音 / 琉璃棺中的安魂曲

## ============================================================================
## TRUE END：《破晓的第五和弦》
## ============================================================================
label ending_true:
    stop music fadeout 0.6
    $ set_scene_meta(location="钟楼顶端 · 第五和弦", time_str="01:15", chapter_title="True End · 破晓的第五和弦")
    play music bgm_dawn_true fadein 1.2 if_changed
    scene bg_belfry_top with flash_glass
    show gold_dust_overlay
    show shard_float_overlay

    play sound sfx_prism_activate
    show shiori awaken at enter_center, speaking_focus

    "我高高举起胸前那枚纯银音叉，朝着呼啸的暴风雪用力一震！"
    "清冽澄净的 440Hz 基音不再孤单，而是化作一道璀璨的冰蓝光翼，朝着身旁四位少女骤然铺展——"

    play sound sfx_bell_5
    show kanade bright_smile at pos_far_right, speaking_focus
    voice "audio/voice/kanade/v0235_kanade.ogg"
    kanade "「第一声——绯樱奏的炽热低音！去迎接新的黎明吧，小栞！」"
    "全新的银缠 A 弦在染着微红纱布的指尖下轰然震响，滚烫浓烈的大提琴音浪如熔化的赤金，硬生生顶住了苍穹主钟压下的寒霜气压！"

    play sound sfx_bell_4
    show rion resolved at pos_right, speaking_focus
    voice "audio/voice/rion/v0236_rion.ogg"
    rion "「第二声——雾岛璃音的银月竖琴！把十三年前的悲伤，全都改写成温柔的回声吧！」"
    "银白琴弦如瀑布般倾泻出漫天薰衣草色星辉，将主钟狂暴不协和的吸魂尖啸层层抚平！"

    play sound sfx_bell_3
    show rin soft_smile at pos_left, speaking_focus
    voice "audio/voice/rin/v0237_rin.ogg"
    rin "「第三声——黑曜凛的管风琴共鸣锁死！喂，那口玻璃怪物，尝尝逆转齿轮与反相频率的滋味吧！」"
    "塔身内千百枚青铜齿轮同时发出震撼海崖的怒吼，管风琴雄浑的金芒精准咬住主钟的致命裂纹！"

    play sound sfx_bell_2
    show saya gentle_smile at pos_far_left, speaking_focus
    voice "audio/voice/saya/v0238_saya.ogg"
    saya "「第四声——月咏纱夜的无伴奏破晓圣咏！这一次，我的歌声只为守护此刻身边的你们而唱！」"
    "圣洁、辽阔、足以撕裂云层的深绯女高音直冲苍穹！乌黑长发在暴风中飞扬，十三年来压在她心头的愧疚与锁链在歌声里彻底化作云烟！"

    play sound sfx_bell_1
    show shiori awaken at pos_center, heartbeat_zoom
    voice "audio/voice/shiori/v0239_shiori.ogg"
    shiori "「第五声——白鹭栞，『第零声部』归位！把我们五个人的心跳，融合成超越旧谱的《破晓第五和弦》——！」"

    hide saya
    hide rin
    hide rion
    hide kanade
    hide shiori

    play sound sfx_bell_correct
    with flash_glass
    with vpunch

    "五道迥然不同却彼此托付的声波，在主钟之下轰然相撞、交缠、升华成一束从未存在于任何古谱之上的七彩虹光！"
    "悬浮在钟前的镜中之栞停下了攻击。她凝望着那道温暖炽热到令冰霜融化的五色和弦，冰冷琉璃般的瞳仁中，终于滚落了一颗晶莹滚烫的泪珠。"

    voice "audio/voice/mirror_shiori/v0240_mirror_shiori.ogg"
    mirror_shiori "「……原来如此啊。」"
    voice "audio/voice/mirror_shiori/v0241_mirror_shiori.ogg"
    mirror_shiori "「你没有再独自哭泣，也没有再把我一个人忘在冰冷的钟里……真是比十三年前还要美得多的声音啊。」"
    voice "audio/voice/mirror_shiori/v0242_mirror_shiori.ogg"
    mirror_shiori "「欢迎回来，白鹭栞。把我的那一半记忆——还给你。」"

    play sound sfx_glass_shatter
    with dawn_fade
    with vpunch

    "——轰咔！！！！"
    "宛如一声宣告漫长寒冬彻底终结的礼炮，囚禁了乐院十三年的苍穹琉璃主钟在五重和弦的共振中轰然崩解！"
    "没有伤人的尖锐碎片——巨大的琉璃钟身在黎明的光波里化作亿万颗流光溢彩的晶莹光屑，如逆流而上的星海般飘向逐渐澄澈的天空！"

    "几乎在同一刻，地底深处的共鸣密室之中，厚重的蓝白坚冰化作温润清澈的水珠悄然滑落。玻璃棺内，守候了十三年的克莱因首席微微颤动苍白的睫毛，听着塔顶传来的五重破晓乐章，缓缓睁开眼眸，唇角牵起了一抹如释重负的温柔笑意。"

    ## --- 破晓海崖与大团圆 CG07 ---
    $ set_scene_meta(location="破晓海崖 · 圣塞西莉亚", time_str="06:12", chapter_title="True End · 破晓的第五和弦")
    hide snow_heavy_overlay
    hide shard_float_overlay
    scene bg_cliff_dawn with dawn_fade
    show gold_dust_overlay

    "笼罩蚀声海崖整整七日的浓重雪雾，如同退潮般彻底散尽。"
    "海浪重新发出了宏大而鲜活的咆哮。橘金与玫瑰色交织的朝阳跃出海平线，洒在崩塌了一半的旧钟楼石阶上，将漫天飞舞的琉璃光尘照得宛如金色的雪。"

    $ unlock_cg("cg_07_true_dawn")
    scene cg_07_true_dawn with prism_dissolve
    pause 1.0

    "站在海崖微风里的五位少女，在漫天闪烁的七彩光屑中彼此凝望。"
    "我的右眼不再刺痛。空气中依旧流动着清晰绚丽的声波色彩——那是纱夜舒展如晨光的暗绯、凛带着一点害羞暖意的琥珀金、璃音如双月澄澈的薰衣草紫、以及奏像融雪烛火般跳动的炽烈赤樱。"

    voice "audio/voice/kanade/v0243_kanade.ogg"
    kanade "「喂喂，你们看海面！太阳真的出来啦——！而且通往外界的铁桥积冰也全融化了！」"
    voice "audio/voice/rin/v0244_rin.ogg"
    rin "「哼，吵死了绯樱奏……不过嘛，这回破晓的日出角度，勉强算得上完美无缺的光学奇迹吧。」"
    voice "audio/voice/rion/v0245_rion.ogg"
    rion "「克莱因首席刚才也醒过来了，医务室的修女正扶着她晒太阳呢……她说，想听我们五个再合奏一首真正属于自己的新曲子。」"
    voice "audio/voice/saya/v0246_saya.ogg"
    saya "「嗯，这一次不再是《绝响谱》，也没有什么审诗圆桌了。栞——请再一次为我们敲响那枚银色音叉吧？」"

    voice "audio/voice/shiori/v0247_shiori.ogg"
    shiori "「好。无论去到多远的未来，我们的五重和弦，才刚刚奏响第一个音符。」"

    "晨风拂过五位少女微扬的发梢与笑靥。"
    "十三年的寒冬终究融化在了心跳的温度里，而属于她们的黎明，永不落幕。"

    $ unlock_ending("true_dawn")
    scene bg_black with dawn_fade
    centered "{size=+14}{color=#7FD8E8}TRUE END{/color}{/size}\n\n{size=+10}{color=#F2D48E}《破晓的第五和弦》{/color}{/size}\n\n{color=#D4D8E4}「真正的音乐不属于冰冷的琉璃，它只属于鲜活跳动的心脏。」{/color}\n\n{size=-2}{color=#7CE8FF}✦ 钟摆逆转 · 二周目《逆转回响》（含旧铸钟坊废墟、镜面圣堂与 True End+）及四少女独立后日谈已解锁！{/color}{/size}"
    pause 1.5

    menu:
        "破晓已至，接下来想要前往……"

        "{color=#F2D48E}✦ 步入晨曦中庭，阅读四位少女独立完整后日谈{/color}":
            jump epilogue_hub

        "返回标题主菜单（可开启二周目【逆转回响】或浏览【乐章回溯】）":
            stop music fadeout 1.5
            return


## ============================================================================
## NORMAL END：《无声雪雾的守钟人》
## ============================================================================
label ending_normal:
    stop music fadeout 0.8
    $ set_scene_meta(location="钟楼顶端 · 银色光环", time_str="01:18", chapter_title="Normal End · 无声雪雾的守钟人")
    play music bgm_tragedy_confession fadein 1.4 if_changed
    scene bg_belfry_top with curtain_night
    show snow_overlay

    "我没有回头。哪怕身后传来四道几乎撕裂暴风雪的泣喊，我依然温柔却坚定地挣开了她们抓紧我衣袖的手，独自走向苍穹琉璃主钟正下方那道孤寂的银色光环。"

    show saya crying at pos_far_left, shake_hit
    voice "audio/voice/saya/v0248_saya.ogg"
    saya "「不要——！栞！求你停下！不是说好再也不放开手了吗！？」"

    show kanade broken_crying at pos_far_right, shake_hit
    voice "audio/voice/kanade/v0249_kanade.ogg"
    kanade "「小栞笨蛋！快回来啊！不要一个人替我们去死啊！！」"

    show rin vulnerable at pos_left
    voice "audio/voice/rin/v0250_rin.ogg"
    rin "「……白鹭栞！你这个违背约定的大骗子……！」"

    show rion crying at pos_right
    voice "audio/voice/rion/v0251_rion.ogg"
    rion "「白鹭同学……你的那半个梦，明明还没分给我啊……」"

    hide saya
    hide kanade
    hide rin
    hide rion

    show shiori sad at pos_center, speaking_focus
    voice "audio/voice/shiori/v0252_shiori.ogg"
    shiori "「别哭呀，大家。我不是去赴死——我只是暂时接替克莱因首席，替你们守住这扇门罢了。」"
    voice "audio/voice/shiori/v0253_shiori.ogg"
    shiori "「去吧。铁桥的坚冰正在融化，带克莱因首席离开蚀声海崖，去外面的世界继续演奏属于你们的歌。我会一直在这里，听着海风里的回声等你们。」"

    play sound sfx_prism_activate
    with flash_glass

    "镜中之栞静静拥抱了我。冰冷而温柔的银蓝结界自足底缓缓升起，将整口主钟的狂暴残响彻底锁死在透明琉璃幕墙之内。"
    "暴风雪骤然停歇。冰封的铁桥发出轰鸣，缓缓降下通往自由的道路。四位泣不成声的少女，最终被醒来的克莱因首席含泪搀扶着，一步三回头地撤离了海崖。"

    hide shiori with dissolve
    scene bg_courtyard_snow with curtain_night
    show snow_overlay
    $ set_scene_meta(location="蚀声海崖 · 翌年冬至", time_str="00:00", chapter_title="Normal End · 无声雪雾的守钟人")

    "一年又一年过去了。"
    "蚀声海崖依旧常年笼罩在轻柔无声的淡白雪雾里。我坐在温暖静谧的琉璃穹顶之内，陪伴着不再狂暴的主钟，偶尔擦拭领口那枚泛着微光的纯银音叉。"
    "可我从未感到真正的孤独。"

    play sound sfx_bell_1
    "因为每逢冬至子夜，当海风吹散薄雾的刹那，遥远的对岸灯塔方向，总会乘风飘来四道交织在一起、无比熟悉而滚烫的旋律——"
    "圣洁辽阔的女高音、精准雄浑的管风琴、清澈如月的竖琴、还有炽热奔涌的大提琴低音。"

    "她们从未忘记过我，也从未停止寻找彻底打碎这座钟楼的终极乐章。"
    "透明的琉璃幕墙之后，银发少女轻轻扬起唇角，举起掌心的银色音叉，隔着漫天雪雾敲出了一声温柔清越的回响。"

    $ unlock_ending("normal_keeper")
    scene bg_black with curtain_night
    centered "{size=+14}{color=#F2D48E}NORMAL END{/color}{/size}\n\n{size=+10}{color=#B8E0F6}《无声雪雾的守钟人》{/color}{/size}\n\n{color=#D4D8E4}「雪雾隔断了海崖，却隔不断乘风而来的四重和弦。我会在这里，静候你们归来。」{/color}\n\n{size=-2}{color=#7CE8FF}✦ 二周目《逆转回响》已于主菜单与【乐章回溯】中解锁——逆转钟摆，去寻回旧铸钟坊与镜面圣堂的完整真相吧。{/color}{/size}"
    pause 1.5
    stop music fadeout 2.0
    return


## ============================================================================
## BAD END A：《第十三声裂音》
## ============================================================================
label bad_end_a_13th_crack:
label ending_bad_a:
    stop music fadeout 0.4
    $ set_scene_meta(location="审诗圆桌审判厅 · 裁决失衡", time_str="??:??", chapter_title="Bad End A · 第十三声裂音")
    play music bgm_tragedy_confession fadein 0.5 if_changed
    scene bg_roundtable_trial with flash_crimson
    show shard_float_overlay
    show vignette_overlay

    play sound sfx_gavel
    with vpunch

    "——轰隆！！"
    "悬于圆桌正中的巨型黄铜审诗天平彻底失去了平衡，沉重地砸落在黑曜石桌面之上！"
    "错误的指认与碎裂的信任化作最锋利的毒刃。少女们苍白惊惶的面庞在熄灭的烛烟里渐渐模糊，空气中所有声波都在这一瞬崩解成了令人耳膜欲裂的猩红噪点。"

    bell_decree "『审诗失衡，共鸣彻底断绝。伪音未能涤清——第十三声终焉裂音，即刻降临！』"

    play sound sfx_clock_13
    with flash_crimson
    with vpunch

    play sound sfx_glass_shatter
    with flash_glass
    with hpunch

    "苍穹琉璃主钟提前奏响了毁灭性的第十三声裂音！"
    "百米穹顶的彩绘玻璃如冰冷的刀雨倾盆坠落。我拼命想要呼喊纱夜、凛、璃音和奏的名字，可张开嘴唇的一瞬，却发现整座礼拜堂已被抽成了绝对死寂的真空——连心跳声都彻底消失了。"
    "无声之冬永远定格在了这一秒。此后千百年，海崖漆黑的雪夜里，唯有那一声空洞、破碎、永不停歇的第十三声钟鸣，一遍遍回荡在无人应答的废墟之上。"

    $ unlock_ending("bad_13th_crack")
    hide shard_float_overlay
    hide vignette_overlay
    scene bg_black with curtain_night
    centered "{size=+14}{color=#E05A78}BAD END A{/color}{/size}\n\n{size=+10}{color=#E05A78}《第十三声裂音》{/color}{/size}\n\n{color=#B8B2A4}「猜忌撕碎了最后的共鸣防线，所有的呼喊都在裂音中归于永恒死寂。」{/color}\n\n{size=-2}{color=#7CE8FF}✦ 钟摆仍可逆转——二周目《逆转回响》已于主菜单与【乐章回溯】中解锁，更多真相正等待重写。{/color}{/size}"
    pause 1.5
    stop music fadeout 2.0
    return


## ============================================================================
## BAD END B：《琉璃棺中的安魂曲》
## ============================================================================
label ending_bad_b:
    stop music fadeout 0.8
    $ set_scene_meta(location="地下共鸣密室 · 永恒安魂曲", time_str="01:30", chapter_title="Bad End B · 琉璃棺中的安魂曲")
    play music bgm_tragedy_confession fadein 1.4 if_changed
    scene bg_glass_coffin_vault with curtain_night
    show snow_overlay
    show vignette_overlay

    "或许从十三年前那场大火起，我们就早已是被钟楼写好结局的乐符。"
    "放弃反抗的那一刻，暴风雪竟奇异地平息了。我们五人顺从地走回静谧冰冷的礼拜堂与地下密室，在微弱的幽蓝月光下各自就位，端正而圣洁地奏完了《七夜绝响谱》的最后一个休止符。"

    play sound sfx_prism_activate
    "没有熊熊烈火，没有嘶吼与鲜血，只有一种近乎残酷的、美得令人窒息的宁静。"
    "清澈冰凉的蓝白色晶体顺着我紧握银音叉的指尖悄然攀升，拂过纱夜祈祷的合十双手、停驻在凛微微垂落的怀表链上、包裹住璃音轻抚竖琴的纤指、凝固了奏颊边最后半滴温热的泪珠。"

    $ unlock_cg("cg_08_bad_doll")
    scene cg_08_bad_doll with prism_dissolve
    pause 1.2

    "意识沉入永恒冰眠之前，我听见苍穹主钟发出了心满意足的悠长叹息。"
    "在永不破晓的圣塞西莉亚钟楼之内，五位花季少女保持着演奏、祈祷与安详微笑的绝美姿态，化作了世间最晶莹、最脆弱、也最死寂的透明琉璃人偶。"
    "再也不会有人受伤，再也不会有谎言与裂音——因为在这具华丽的琉璃棺中，连时间本身，都已彻底停止了心跳。"

    $ unlock_ending("bad_requiem")
    hide snow_overlay
    hide vignette_overlay
    scene bg_black with curtain_night
    centered "{size=+14}{color=#C9A6F2}BAD END B{/color}{/size}\n\n{size=+10}{color=#C9A6F2}《琉璃棺中的安魂曲》{/color}{/size}\n\n{color=#B8B2A4}「一音不差地奏毕旧谱，五颗年轻的心脏在永恒的幽蓝月光下凝固成琉璃。」{/color}\n\n{size=-2}{color=#7CE8FF}✦ 钟摆仍可逆转——二周目《逆转回响》已于主菜单与【乐章回溯】中解锁，去打破这段凝固的命运吧。{/color}{/size}"
    pause 1.5
    stop music fadeout 2.0
    return
