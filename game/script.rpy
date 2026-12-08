## 《琉璃钟楼的终夜审诗》 (Nocturne of Glass Bells)
## 主入口与序章：无声之冬的第十三声
## 剧本路由：start -> act1_start -> act2_start -> act2_bonds_hub -> act3_start -> endings

label start:
    if current_loop >= 2:
        jump ngp_start

    stop music fadeout 1.0
    scene bg_black with curtain_night

    $ unlock_chapter("prologue")
    $ set_scene_meta(location="蚀声海崖 · 圣塞西莉亚琉璃钟楼院", time_str="23:30", chapter_title="序章 · 无声之冬的第十三声")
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

    play music bgm_title fadein 1.8 if_changed
    pause 0.4

    centered "{color=#B8E0F6}声音是没有重量的——世人大多这样相信。{/color}"
    centered "{color=#D4D8E4}可他们从未在零下二十度的雪雾里，亲眼见过一句谎言裂开时的模样。{/color}"
    centered "{color=#F2D48E}像一枚被冰水骤然浇透的琉璃杯，在无声处绽开蛛网般锋利的暗红纹路。{/color}"

    play music bgm_title fadein 2.0 if_changed
    scene bg_courtyard_snow with curtain_night
    show snow_overlay
    show vignette_overlay

    "寒流是在傍晚彻底吞没「蚀声海崖」的。"
    "先是断崖下方翻涌的海浪失去了咆哮，接着连松林间惯常呼啸的北风，也被一层泛着冷银色微光的结晶浓雾吸走了所有余响。"
    "抬头望去，以玄武岩为骨、含铅吹制琉璃为肤的「圣塞西莉亚琉璃钟楼院」矗立在苍白月色之下，宛如一座沉睡于深海冰层里的巨大管风琴。"

    show shiori neutral at enter_center

    voice "audio/voice/shiori/v0001_shiori.ogg"
    shiori "「……海雾已经把铁桥与索道彻底封住了。」"

    "我站在覆满薄霜的中庭回廊边，指尖轻触领口那枚微凉的纯银音叉胸针。"
    "十三年一度的「无声之冬」。"
    "乐院古训说，每逢这七个海浪失声的极寒长夜，首席调音师阿斯特蕾亚·冯·克莱因便会遴选五位最具绝对音感的少女留院闭关，在七日终夜合奏失传的《七夜绝响谱》。"
    "据说，只要在第七夜破晓前奏毕全章，塔顶的「苍穹琉璃主钟」便会降下庇佑乐院的「天籁圣音」。"

    show shiori thinking at pos_center, breath_idle

    voice "audio/voice/shiori/v0002_shiori.ogg"
    shiori "「可为什么……越靠近子时，我右眼里的杂音就越刺痛？」"

    "我抬起手，隔着寒风按住微微发烫的右眼睑。"
    "从有记忆起，我就患有一种连乐院医师也无法解释的奇异病症——「视音症」。"
    "别人用耳朵听见的世界，在我眼中却是一片永不停歇的光谱。雪片坠落石阶是极淡的霜白细纹，风穿过彩绘玻璃廊道会拉出湛蓝的丝弦，而人类的每一句言语，都在空气里折射出无法伪装的色泽与波形。"
    "真心是舒展平滑的涟漪；隐瞒是边缘毛躁的暗流；而违心的谎言，则会化作刺痛瞳仁的尖锐锯齿。"

    show shiori sad at pos_center

    "正因为看得太清楚，从小我便习惯站在人群半步之外。"
    "可是此刻，即便四周万籁俱寂，我却仿佛看见从百米高的琉璃塔顶，正有一道肉眼难辨的极细冰蓝光丝，穿透雪雾、穿透玄武岩穹顶，直直垂落在我的心口。"
    "每当海风吹过钟楼，那根无形的丝线便轻轻拨动一下，带着某种令我莫名想落泪的熟悉频率——仿佛在很久很久以前，我曾把什么极其重要的东西，遗忘在了那口巨大的琉璃钟里。"

    play sound sfx_heartbeat
    show shiori surprised at pos_center, heartbeat_zoom

    voice "audio/voice/shiori/v0003_shiori.ogg"
    shiori "「……刚才那一下，不是钟声。是心跳？」"

    "我猛地敛神，深吸一口冰冷刺骨的夜气，压下胸腔里突如其来的悸动。"
    "怀表指针正缓缓逼近二十三点四十五分。大礼拜堂的百支白烛应该已经点亮，其余四位被选中的少女乐师也已在候场。"

    show shiori determined at pos_center

    voice "audio/voice/shiori/v0004_shiori.ogg"
    shiori "「距离子时只剩一刻钟了。克莱因首席或许已经在礼拜堂等我们——走吧。」"

    "我转身推开沉重的黑橡木雕花大门，将无边雪雾关在身后。"
    "那时的我还不知道，这一扇门推开后，等待着我们五人的并非神圣的七日合奏——"
    "而是一场以灵魂为筹码、以谎言为乐谱、直至黎明前绝不休止的终夜审诗。"

    hide shiori with dissolve
    hide snow_overlay
    hide vignette_overlay
    scene bg_black with curtain_night

    $ unlock_chapter("act1")
    jump act1_start
