## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 幕间群像长章：黑蔷薇茶会与制琴工坊（Act I.5 / NG+ Tea Parlor & Atelier）
## 衔接位置：第一幕审诗圆桌之后 -> 本章 -> 第二幕《回声碎裂》

label ngp_tea_parlor_start:
    stop music fadeout 0.9
    scene bg_black with curtain_night

    $ unlock_chapter("ngp_tea_parlor")
    $ set_scene_meta(location="黑蔷薇红茶沙龙", time_str="20:15", chapter_title="幕间 · 黑蔷薇茶会")

    centered "{size=+10}{color=#F2D48E}幕间 · 黑蔷薇茶会与制琴工坊{/color}{/size}\n\n{color=#B8E0F6}Intermezzo : Black Rose Tea Parlor & The Old Atelier{/color}"
    pause 0.6

    play music bgm_tea_parlor fadein 1.4 if_changed
    scene bg_tea_parlor with curtain_night
    show gold_dust_overlay

    "走出弥漫着蜡烟与铁锈寒气的审判厅时，暴风雪仍旧在琉璃高窗之外无声咆哮。"
    "那张从黄金天平暗格弹出的《焦黑的旧乐院名册残页》，像一块烧红后又骤然浸入冰水的炭块，烫在五位少女谁也不愿先开口提及的心口。"
    "「三年前旧钟楼偏殿失火」……「十三年前五个幼童的姓氏缩写」……以及被墨迹粗暴划去的「第零声部」。"
    "紧绷了一整昼夜的神经几乎已到随时会像琴弦般崩断的边缘。就在沉默快要将走廊冻结时，月咏纱夜轻轻拢了拢黑纱披肩，推开了二层东侧一扇雕刻着荆棘蔷薇的胡桃木双开门。"

    "扑面而来的，是久违的干燥雪松木柴火气与暖橘色的炉火微光。"
    "这里是圣塞西莉亚乐院平日里专供高年级首席乐师休憩的「黑蔷薇红茶沙龙」。暗红色天鹅绒扶手椅环绕着熊熊燃烧的大理石壁炉，琉璃落地窗外是漫天银白飞雪，窗内却温暖得宛如被遗忘在冬夜之外的童话孤岛。"

    show saya gentle_smile at enter_center, speaking_focus
    voice "audio/voice/saya/v0362_saya.ogg"
    saya "「各位，距离天亮还有很长的时间。就算想要查清三年前与十三年前的旧案，若是先让自己在寒气里倒下了，便正中这座钟楼的下怀。」"
    voice "audio/voice/saya/v0363_saya.ogg"
    saya "「我用壁炉边的铜壶现煮了一壶锡兰红茶，加了烘焙过的焦糖肉桂与干玫瑰花瓣——在去古谱档案阁之前，请先在这里暖一暖冻僵的指尖吧。」"

    "银制茶滤倾斜而下，琥珀色的滚烫茶汤落入描金骨瓷杯中，瞬间升起一缕氤氲芬芳的白汽。"
    "在我的「视音症」视野里，壁炉木柴噼啪爆裂的声响化作一簇簇暖融融的橘金色火花，轻轻包裹住了方才审诗厅里残留的冰冷杂音。"

    hide saya with dissolve
    hide gold_dust_overlay
    $ unlock_cg("cg_12_tea_parlor_warmth")
    scene cg_12_tea_parlor_warmth with prism_dissolve
    pause 0.8

    "温室穹顶外，银白细雪依旧无声飘落；而暖黄复古吊灯垂下的光晕里，月咏纱夜端着冒热气的白瓷红茶杯，微笑着将另一盏盛满暗红玫瑰茶汤的瓷杯轻轻推至我的指尖。"
    "温暖的茶香混着蔷薇干瓣的微甜，顺着呼吸漫进胸腔。连玻璃窗上凝结的霜花，似乎都在这一刻变得柔软而不再冰冷。"

    scene bg_tea_parlor with dissolve
    show gold_dust_overlay
    show saya gentle_smile at pos_far_left, dimmed_idle
    show kanade bright_smile at enter_right, speaking_focus
    voice "audio/voice/kanade/v0364_kanade.ogg"
    kanade "「哇啊——！我就知道纱夜最可靠了！这股肉桂和玫瑰的香味，简直要把我快冻成冰棍的灵魂重新勾回身体里啦！」"

    "绯樱奏几乎是欢呼着扑进壁炉旁最柔软的丝绒沙发里，双手捧住滚烫的瓷杯长长舒了口气。方才在圆桌上听见「十三年前」时她那一瞬苍白发颤的脸色，此刻已被炉火烘得重新泛起健康的绯红。"

    show kanade playful at pos_right, speaking_focus
    voice "audio/voice/kanade/v0365_kanade.ogg"
    kanade "「小凛，别像门神一样站在壁炉栏杆边上抱着胳膊嘛！刚在圆桌上被小栞抓包改了拍号，现在不会还在闹别扭吧？」"

    show kanade neutral at pos_right, dimmed_idle
    show rin annoyed at enter_center, speaking_focus
    voice "audio/voice/rin/v0366_rin.ogg"
    rin "「吵死了，绯樱奏！谁在闹别扭了？我只是在计算这间沙龙的热传导效率——而且，我改拍号是为了阻止主钟在零点发生毁灭性谐振，从声学工程角度来说，那是绝对正确的止损操作！」"

    show rin blush at pos_center
    "黑曜凛虽然嘴上毒舌反击得理直气壮，琥珀金的猫瞳却飞快地朝我这边瞥了一眼，耳尖在橘红火光的掩映下透出一抹极不自然的绯色。"
    voice "audio/voice/rin/v0367_rin.ogg"
    rin "「……不过，白鹭栞那个家伙，确实眼力毒辣得让人火大。连零点三毫米制图笔压在凝固蜡迹上的微米级墨层都能看出来，你右眼里装的到底是晶体还是显微镜？」"

    show shiori smile at enter_left, speaking_focus
    show rin neutral at pos_center, dimmed_idle
    voice "audio/voice/shiori/v0368_shiori.ogg"
    shiori "「只是刚好看见了它原本的样子而已。而且……多亏了凛把拍号改成八七拍，昨晚主钟才没有在第一声就震碎整座礼拜堂吧？」"
    voice "audio/voice/shiori/v0369_shiori.ogg"
    shiori "「谢谢你，凛。也谢谢纱夜学姐为我们泡的红茶。」"

    "听见我的道谢，壁炉边竟罕见地静了半拍。"
    "紧接着，四双颜色各异的眼眸齐刷刷落在了我的脸上。"

    show kanade surprised at pos_right, speaking_focus
    voice "audio/voice/kanade/v0370_kanade.ogg"
    kanade "「诶——！？等等等等！小栞刚才是不是笑了！？真的笑了对吧！？」"

    show rin surprised at pos_center, speaking_focus
    voice "audio/voice/rin/v0371_rin.ogg"
    rin "「咳……你这人平日里总绷着一张像冰雕一样的脸，突然露出这种表情，反倒显得有点犯规啊……」"

    show rion blush at pos_far_right, speaking_focus
    voice "audio/voice/rion/v0372_rion.ogg"
    rion "「嗯……白鹭同学笑起来的时候，就像冬日里突然穿过彩绘玻璃的一束冰蓝色阳光。刚才空气里那些冰冷的杂音，好像瞬间全都融化了呢。」"

    show saya gentle_smile at pos_far_left, speaking_focus
    voice "audio/voice/saya/v0373_saya.ogg"
    saya "「是呀。平日里大家各自在琴房、管风琴台与古谱阁忙碌，其实很少有机会像这样，五个乐师没有任何课业与考核地坐在一起喝一杯热茶呢。」"

    show shiori blush at pos_left, speaking_focus
    voice "audio/voice/shiori/v0374_shiori.ogg"
    shiori "「……我平时有那么严肃吗？」"
    "我不自觉地抬手轻轻碰了碰微微发烫的嘴角。从小因为「视音症」总能看清话语背后的微刺与隐瞒，我很少在旁人面前毫无防备地展露笑意。"
    "可此刻，在这间飘满雪松木香与红茶热气的沙龙里，环绕在耳畔的四道声波——深绯的温柔、琥珀金的嘴硬、薰衣草紫的诗意、赤樱的滚烫——竟然全都如此澄澈而令人安心。"

    show rion reading at pos_far_right, speaking_focus
    show shiori neutral at pos_left, dimmed_idle
    voice "audio/voice/rion/v0375_rion.ogg"
    rion "「说起来，这间黑蔷薇沙龙在圣塞西莉亚的古建筑图纸上，原本并不叫茶室哦。」"
    show rion mysterious_smile at pos_far_right
    voice "audio/voice/rion/v0376_rion.ogg"
    rion "「一百二十年前建院之初，第一任院长把这里称作『调心室』。因为古人相信，再精准的绝对音感，如果乐师的心跳彼此背离，奏出的和弦也不过是冰冷的噪音。所以每次大型合奏前，乐师们都要先在这里共享同一壶茶、同一炉火。」"

    show kanade bright_smile at pos_right, speaking_focus
    voice "audio/voice/kanade/v0377_kanade.ogg"
    kanade "「『调心室』啊……真好听的名字！那我提议，不管外面雪雾有多厚、不管钟楼到底藏着什么鬼怪规矩，今夜这壶茶，就是我们五个人的『绝不背叛契约茶』！」"

    show rin smirk at pos_center, speaking_focus
    voice "audio/voice/rin/v0378_rin.ogg"
    rin "「哼，真是个幼稚的命名。不过看在月咏纱夜把方糖烤得恰到好处的份上——」"
    "凛故意板着脸端起瓷杯，却还是极其干脆地朝圆桌中央伸出手，杯沿在暖光下清脆一碰。"

    play sound sfx_bell_1
    "叮——！"
    "五只描金骨瓷杯在壁炉暖光中轻轻相击，发出比任何名贵乐器都要悦耳的清越瓷响。"
    "纱夜浅笑着啜饮一口，顺手替体寒的璃音在膝头多盖了一条暗蓝格纹羊毛毯；奏则手舞足蹈地讲起去年冬天她偷偷在礼拜堂角落烤栗子、结果被克莱因首席用纯银音叉当场敲醒的糗事，连向来不苟言笑的凛都被逗得嘴角微微抽动，憋笑憋得耳根通红。"

    hide saya with dissolve
    hide kanade with dissolve
    hide rin with dissolve
    hide rion with dissolve
    show shiori neutral at pos_center, breath_idle

    ## --- 二周目专属既视感异变（NG+ 细思极恐伏笔！） ---
    if current_loop >= 2:
        play sound sfx_prism_activate
        with flash_glass
        show shiori surprised at pos_center, shake_hit

        "——就在我低头啜饮热茶的那一刹那，世界忽然诡异地失声了半秒！"
        "晃动的琥珀色红茶表面，清晰倒映出沙龙壁炉上方那座精巧的黄铜挂钟。"
        "可倒影里的那根细长分针，竟然不是顺时针走向九点，而是正咔哒、咔哒、以一种令人脊背发寒的精准韵律——逆时针向后倒退着走动！！"

        play sound sfx_heartbeat
        show shiori thinking at pos_center
        voice "audio/voice/shiori/v0379_shiori.ogg"
        shiori "「……怎么回事？茶面里的指针……在逆转？」"
        "我猛地抬起头直视壁炉上方的实体挂钟——挂钟的指针却分明停在正常的位置，平稳向前行进。"
        "可那股贯穿灵台、仿佛早已亲历过这杯红茶的温度、甚至提前知道明天古谱档案阁将会燃起烈焰的强烈既视感，却像一把冰冷的银钥匙，狠狠插进了我的记忆深处。"

        show shiori cold_glare at pos_center
        "「不对……这已经不是我们第一次坐在壁炉边喝这壶红茶了。」"
        "「这一次的轮回里，有什么隐藏在钟楼更深处的门扉，正借着逆转的钟摆悄然裂开缝隙——不仅是古谱档案阁，还有被遗忘在十三年前废墟里的『旧铸钟坊』与『镜面圣堂』……」"

        "我默默压下瞳仁深处掠过的凛冽寒光，没有惊动正谈笑的同伴，只将这份跨越轮回的警示牢牢刻入心底。"

    ## --- 茶会后半段：自由选择前往「高塔露台」或「旧日制琴工坊」 ---
    show shiori neutral at pos_center
    "一壶热茶见底，炉火渐趋柔和。紧张的气氛终于真正松缓下来，少女们各自起身舒展久坐的肩颈。"
    "纱夜与璃音相约去沙龙外侧的「彩色琉璃观雪露台」透一口夜风；而奏正拉着满脸嫌弃却没甩开手的凛，兴冲冲地往走廊尽头的「旧日制琴工坊」走去，说是要顺路检查大提琴和管风琴风箱的松香与备件。"

    $ tea_party_done = True

    menu:
        "距离回房休整还有半个小时，此刻我想跟随谁的脚步……"

        "推开高塔拱门，随纱夜与璃音去「彩色琉璃观雪露台」吹风":
            call tea_parlor_balcony_route

        "穿过木屑芬芳的回廊，随奏与凛探访「旧日制琴工坊」":
            call tea_parlor_atelier_route

    ## --- 收束：温馨余韵后无缝进入第二幕 ---
    play music bgm_tea_parlor fadein 1.2 if_changed
    scene bg_tea_parlor with curtain_night
    show gold_dust_overlay
    $ set_scene_meta(location="黑蔷薇红茶沙龙", time_str="21:30", chapter_title="幕间 · 黑蔷薇茶会")

    "重新回到黑蔷薇沙龙熄灭壁炉余烬时，外头已彻底沉入静谧的深蓝夜幕。"
    "短暂的温暖像一枚藏进冬衣内袋的暖炉石，让五位少女原本濒临崩断的心弦重新寻回了支点。"
    "我们约定明早去古谱档案阁彻底查清名册残页的真相，彼此道过晚安后各自回房。"
    "只是那时的我们谁也没有料到——明晨等待着古谱档案阁的，并非尘封的书香，而是冲天而起的赤红烈焰。"

    hide gold_dust_overlay
    scene bg_black with curtain_night

    jump act2_start


## ============================================================================
## 分支 A：彩色琉璃观雪露台（月咏纱夜 & 雾岛璃音）
## ============================================================================
label tea_parlor_balcony_route:
    $ set_scene_meta(location="彩色琉璃观雪露台", time_str="20:50", chapter_title="幕间 · 月下观雪露台")
    hide gold_dust_overlay
    scene bg_stained_balcony with curtain_night
    show snow_overlay

    "推开沉重的琉璃拱门，高塔之外凛冽却清甜的夜风瞬间拂过发梢。"
    "这座凌空探出海崖的观雪露台，由高耸的尖拱彩绘花窗与镂空玄武岩栏杆围合而成。半透明的蓝紫琉璃折射着苍白月色，脚下百米处便是被结晶雪雾完全掩埋的黑色峭壁与失声之海。"
    "月咏纱夜正替雾岛璃音细心系好围巾的丝绒流苏，两人听见脚步声，不约而同转过身来。"

    show saya gentle_smile at enter_left, speaking_focus
    show rion neutral at enter_right, dimmed_idle

    voice "audio/voice/saya/v0380_saya.ogg"
    saya "「栞也出来透气了吗？刚喝完热茶直接吹风容易着凉，快站到彩窗背风这一侧来吧。」"

    show rion mysterious_smile at pos_right, speaking_focus
    show saya gentle_smile at pos_left, dimmed_idle
    voice "audio/voice/rion/v0381_rion.ogg"
    rion "「从这里往下看，海崖上的雪雾就像一片冻结的银色海洋……白鹭同学，你听见了吗？风穿过彩色玻璃缝隙的声音，像不像有人在很远的地方轻轻哼着摇篮曲？」"

    show shiori neutral at enter_center, speaking_focus
    voice "audio/voice/shiori/v0382_shiori.ogg"
    shiori "「嗯……在我的眼睛里，那是淡蓝与银白交织的长波，非常柔和，和刚才审诗厅里的压迫感完全不同。」"

    "我扶住冰凉的石栏，望向远方漆黑如墨的海平面。如果雪雾没有封锁海崖，站在这个高度，原本应该能看见外海灯塔闪烁的微光吧。"

    show saya sad at pos_left, speaking_focus
    show shiori thinking at pos_center, dimmed_idle
    voice "audio/voice/saya/v0383_saya.ogg"
    saya "「……真希望时间能停留在这样的夜晚啊。没有审诗天平，没有冰封的玻璃棺，也没有十三年前那些令人喘不过气的旧事。」"
    voice "audio/voice/saya/v0384_saya.ogg"
    saya "「三年前旧偏殿起火的那一晚，我也曾拉着浑身发抖的璃音站在这个露台上。那时候我发誓，以后绝不再让学院里的任何一个人流泪……结果还是没能守住。」"

    show rion weak at pos_right, speaking_focus
    show saya sad at pos_left, dimmed_idle
    voice "audio/voice/rion/v0385_rion.ogg"
    rion "「纱夜学姐，那不是你的错。三年前如果不是你拼命冲进火海把我拽出来，我早就连同那些旧羊皮谱一起化作灰烬了。」"
    show rion resolved at pos_right
    voice "audio/voice/rion/v0386_rion.ogg"
    rion "「其实我一直觉得很奇怪——为什么克莱因首席明知道古谱阁里藏着禁忌史料，却偏偏把档案阁的钥匙交给了我，又把指挥台交给了白鹭同学，把管风琴钥匙交给了凛……」"

    show shiori thinking at pos_center, speaking_focus
    voice "audio/voice/shiori/v0387_shiori.ogg"
    shiori "「璃音的意思是……克莱因首席或许并不是想瞒着我们，而是在等我们自己准备好去推开那扇门？」"

    show saya surprised at pos_left, speaking_focus
    voice "audio/voice/saya/v0388_saya.ogg"
    saya "「等我们自己准备好……？如果真是那样，首席大人这十三年来，究竟一个人背负了怎样的孤单呢……」"

    menu:
        "月光与彩绘玻璃的光斑落在两位少女恬静却隐含忧色的侧脸上，我轻声回应……"

        "轻拍纱夜微凉的手背，肯定她三年来温柔的守护":
            $ add_bond("saya", 2)
            $ add_bond("rion", 1)
            show shiori smile at pos_center, speaking_focus
            voice "audio/voice/shiori/v0389_shiori.ogg"
            shiori "「纱夜学姐，你已经守住了很多东西。三年前守住了璃音，今晚又用一壶热茶守住了大家差点崩断的心弦。接下来，请让我们一起替你分担吧。」"
            show saya blush at pos_left, speaking_focus
            voice "audio/voice/saya/v0390_saya.ogg"
            saya "「栞……真是的，明明你才是比我小一岁的后辈，为什么总是这么擅长安抚人心呢？」"
            show saya gentle_smile at pos_left
            "纱夜柔和地弯起深绯色眼瞳，反手轻轻握了握我的指尖，微风拂过她发间的暗红蔷薇，带来一缕宁静的暖意。"

        "向璃音询问摇篮曲的古史，承诺陪她一起面对明天的档案阁":
            $ add_bond("rion", 2)
            $ add_bond("saya", 1)
            show shiori smile at pos_center, speaking_focus
            voice "audio/voice/shiori/v0391_shiori.ogg"
            shiori "「璃音，明早去古谱档案阁时，我会一直站在你身边的。无论那本古籍里写着多残酷的诗行，我们一起把它读完。」"
            show rion blush at pos_right, speaking_focus
            voice "audio/voice/rion/v0392_rion.ogg"
            rion "「……嗯。有白鹭同学在身边，连风声听起来都不再冰冷了呢。那首摇篮曲……其实是我模糊记忆里，小时候似乎听过的一段哼唱。」"
            show rion mysterious_smile at pos_right
            "她轻轻靠在彩绘玻璃柱旁，银月发夹折射出梦幻而安定的微光。"

    if current_loop >= 2:
        show shiori thinking at pos_center
        "就在转身准备离开露台时，我借着二周目敏锐至极的视音视野，隐约捕捉到悬崖下方海雾深处传来一声极低、极遥远的青铜闷响——那方向并非塔顶，而是位于钟楼东南侧断崖底部的荒废石屋群。"
        voice "audio/voice/shiori/v0393_shiori.ogg"
        shiori "「……东南断崖底下的废墟？那是……早在十三年前就废弃封死的『旧铸钟坊』吗？」"
        "我暗暗记下了那个方向。"

    hide shiori with dissolve
    hide saya with dissolve
    hide rion with dissolve
    hide snow_overlay
    return


## ============================================================================
## 分支 B：旧日制琴工坊（绯樱奏 & 黑曜凛）
## ============================================================================
label tea_parlor_atelier_route:
    $ set_scene_meta(location="旧日制琴工坊", time_str="20:50", chapter_title="幕间 · 制琴工坊的松香")
    hide gold_dust_overlay
    scene bg_violin_atelier with curtain_night
    show gold_dust_overlay

    "穿过弥漫着陈年雪松木屑与淡淡琥珀松香的木质回廊，尽头便是乐院最古老的「旧日制琴工坊」。"
    "斑驳的橡木长桌上整齐挂满弯刀、木刨、琴码、羊肠弦与半成品的枫木大提琴背板；温暖的黄铜吊灯低低垂落，照亮空气中缓缓浮沉的细密木尘，宛如一座凝固了百年光阴的匠人圣殿。"
    "推开门时，正撞见绯樱奏举着一块金黄透明的松香，兴致勃勃地往黑曜凛的鼻尖凑。"

    show kanade playful at enter_left, speaking_focus
    show rin annoyed at enter_right, dimmed_idle

    voice "audio/voice/kanade/v0394_kanade.ogg"
    kanade "「来嘛来嘛小凛，闻一闻！这可是上等的阿尔卑斯冷杉松香，比你工坊里那股刺鼻的润滑机油好闻一百倍吧！」"

    show rin annoyed at pos_right, speaking_focus
    show kanade playful at pos_left, dimmed_idle
    voice "audio/voice/rin/v0395_rin.ogg"
    rin "「拿开！绯樱奏，再把那块黏糊糊的树脂往我脸上蹭，我就把你的大提琴琴码锯掉两毫米，让你明天的低音全部跑调！」"

    show kanade bright_smile at pos_left, speaking_focus
    voice "audio/voice/kanade/v0396_kanade.ogg"
    kanade "「哇啊好恶毒的钟表匠！小栞快救命呀，小凛要公然谋害乐院首席大提琴手啦！」"

    show shiori smile at enter_center, speaking_focus
    voice "audio/voice/shiori/v0397_shiori.ogg"
    shiori "「看来就算在『无声之冬』里，工坊里也完全不会缺少热闹的声音呢。」"

    show rin blush at pos_right, speaking_focus
    voice "audio/voice/rin/v0398_rin.ogg"
    rin "「咳……你这家伙什么时候进来的？别站着看笑话，我只是顺路帮这个笨蛋检查一下大提琴弦轴有没有因为寒潮干裂罢了。」"

    "凛嘴上嫌弃得厉害，手上的动作却无比专业细致——她戴上麂皮指套，用特制黄铜测厚卡尺仔细量过大提琴琴颈的弧度，又顺手把几根备用银缠 A 弦用防潮油纸包好，塞进了奏的琴箱夹层。"

    show kanade gentle at pos_left, speaking_focus
    show rin neutral at pos_right, dimmed_idle
    voice "audio/voice/kanade/v0399_kanade.ogg"
    kanade "「嘿嘿，我就知道小凛刀子嘴豆腐心。以前每次寒冬琴弦绷得太紧，也是小凛偷偷帮我把音柱重新校直的。」"
    "奏轻轻抚摸着泛着温润枣红光泽的枫木琴身，眼底忽然掠过一丝转瞬即逝的落寞与沉重。"

    show kanade worried at pos_left
    voice "audio/voice/kanade/v0400_kanade.ogg"
    kanade "「小栞，小凛……你们说，一件乐器如果当年是用带着罪孽和痛苦的木头做成的，可后来拉琴的人拼尽全力想奏出温暖大家的曲子……那这把琴发出的声音，到底算脏的，还是干净的呢？」"

    "工坊里的玩笑气氛陡然安静下来。黄铜吊灯微微摇曳，奏的声音在我的视音视野里泛起了一圈压抑而脆弱的浅绯微颤。"

    show rin serious at pos_right, speaking_focus
    voice "audio/voice/rin/v0401_rin.ogg"
    rin "「……蠢问题。」"
    "黑曜凛合上卡尺，琥珀金的眼眸锐利却毫无讽刺地直视着绯樱奏。"
    show rin soft_smile at pos_right
    voice "audio/voice/rin/v0402_rin.ogg"
    rin "「从声学物理来说，木头和铜块本身没有善恶。决定一段震动是刺耳的噪音、还是救赎的和弦的，从来只有此刻按在琴弦上的手指与心跳。别为了些莫名其妙的陈年烂账自己吓自己，笨蛋。」"

    show kanade surprised at pos_left, speaking_focus
    voice "audio/voice/kanade/v0403_kanade.ogg"
    kanade "「小、小凛……你刚才是不是罕见地安慰了我一句！？」"

    show rin blush at pos_right, shake_hit
    voice "audio/voice/rin/v0404_rin.ogg"
    rin "「闭嘴！我只是在陈述初中物理常识而已！」"

    menu:
        "看着嘴硬心软的凛与眼眶微红却重新扬起笑意的奏，我走上前轻声说道……"

        "笑着赞同凛的声学论断，也悄悄夸赞她的细心":
            $ add_bond("rin", 2)
            $ add_bond("kanade", 1)
            show shiori smile at pos_center, speaking_focus
            voice "audio/voice/shiori/v0405_shiori.ogg"
            shiori "「凛说得一点也没错。我用这双眼睛看过太多声音——奏拉出的大提琴一直是最温暖澄澈的橘红，而凛藏在毒舌底下的关心，则是比怀表还要可靠的琥珀金。」"
            show rin blush at pos_right, speaking_focus
            voice "audio/voice/rin/v0406_rin.ogg"
            rin "「喂、喂！白鹭栞你别跟着绯樱奏一起起哄啊！谁允许你随便解析别人声音的颜色了！」"
            show rin soft_smile at pos_right
            "她嘴上抗议着别过头，手里却把一块擦拭干净的银质校音块轻轻推到了我的面前。"

        "认真望向绯樱奏，告诉她我永远相信她的琴声":
            $ add_bond("kanade", 2)
            $ add_bond("rin", 1)
            show shiori determined at pos_center, speaking_focus
            voice "audio/voice/shiori/v0407_shiori.ogg"
            shiori "「奏，不管过去发生过什么，我记住的永远是那个在寒夜里像烛火一样照亮大家的绯樱奏。如果有一天你的琴弦真的承受不住重压——记得把烦恼分我一半。」"
            show kanade gentle at pos_left, speaking_focus
            voice "audio/voice/kanade/v0408_kanade.ogg"
            kanade "「小栞……呜，你这样认真地看着我，我差点又要忍不住掉眼泪了啦！」"
            show kanade bright_smile at pos_left
            "她用力揉了揉眼角，重新露出那个耀眼如阳光的灿烂笑容，把一块裹着金箔的冷杉松香郑重地塞进我的制服口袋里。"

    if current_loop >= 2:
        show shiori thinking at pos_center
        "目光掠过工坊最角落的废料木箱时，我忽然顿住了呼吸——木箱深处压着半块刻有七星音叉纹的古老铸铜模印，边缘还残留着十三年前熊熊烈焰炙烤后的玻璃结晶！"
        "那正是『旧铸钟坊』的遗迹线索……二周目的钟楼，果然正在把隐藏最深的真相一点点浮出水面。"

    hide shiori with dissolve
    hide kanade with dissolve
    hide rin with dissolve
    hide gold_dust_overlay
    return
