# 《琉璃钟楼的终夜审诗》（Nocturne of Glass Bells）全资产制作与系统对齐清单

> **文档定位**：美术（ComfyUI Krea2 立绘/背景/CG/道具）、音频（BGM/SFX）、UI 界面与 Ren'Py 引擎程序的唯一权威资产清单（Asset Manifest）。
> **总资产规模**：
> - **角色立绘（透明通道 PNG）**：5 位少女 × 共 **45 张** 独立表情差分立绘
> - **哥特场景背景（1920×1080）**：**12 张**（`bg_*`）
> - **全屏剧情事件 CG + 标题主视觉（1920×1080）**：**9 张**（`cg_title_main` + `cg_01` ~ `cg_08`）
> - **音骸物证图标（512×512 PNG）**：**12 件**（`ev_*`）
> - **音频资产（OGG/WAV）**：**9 首 BGM** + **18 组 SFX**
> - **玩法对齐数据**：5 枚琉璃悬钟解谜表 + 2 场审诗圆桌反驳矩阵 + 3 场视音联觉辨伪表

---

## 一、 全局美术风格锁定与生成规范（ComfyUI Krea2 / Anime Gothic Pipeline）

### 1.1 全局正向风格前缀（Global Style Prefix）
- **立绘统一前缀（Sprite Style Prefix）**：
  `masterpiece, best quality, exquisite Japanese gothic anime visual novel character sprite, delicate crisp lineart, cel-shaded with painterly luminous highlights, translucent porcelain skin, intricate gothic academy lace details, waist-up three-quarter portrait, facing viewer, centered composition, pure solid chroma green background, clean silhouette for alpha matting, no background scenery, no text, no watermark`
- **场景背景统一前缀（BG Style Prefix）**：
  `masterpiece, best quality, Japanese gothic fantasy anime visual novel background art, breathtaking architectural detail, dramatic volumetric lighting, stained glass reflections, atmospheric winter snow mist, cinematic wide-angle 16:9 composition, rich painterly cel-anime aesthetic, strictly no people, no characters, no text, no watermark`
- **事件 CG 统一前缀（CG Style Prefix）**：
  `masterpiece, best quality, breathtaking Japanese gothic anime visual novel event CG illustration, dramatic cinematic lighting, emotional storytelling composition, luminous crystal glass particles, exquisite hair and fabric physics, detailed eyes with jewel-like reflections, widescreen 16:9 composition, no text, no watermark`
- **全局反向提示词（Global Negative Prompt）**：
  `lowres, bad anatomy, bad hands, extra fingers, missing fingers, deformed face, blurry, jpeg artifacts, text, signature, watermark, logo, monochrome sketch, 3d render, realistic photo, western cartoon, chibi, cropped head, cut off top of head, multiple views, character sheet`

### 1.2 资产规格标准
| 资产类别 | 分辨率 | 文件格式 | 存放目录 | Ren'Py 命名规范 |
| :--- | :--- | :--- | :--- | :--- |
| 角色立绘（45张） | 1024×1536（抠图透明背景） | RGBA PNG | `game/images/sprites/<id>/<id>_<expr>.png` | `image shiori neutral = ...` |
| 场景背景（12张） | 1920×1080 | PNG / JPG | `game/images/bg/bg_<name>.png` | `image bg_<name> = ...` |
| 事件 CG（9张） | 1920×1080 | PNG | `game/images/cg/cg_<name>.png` | `image cg_<name> = ...` |
| 音骸物证图标（12件） | 512×512（透明或哥特金框） | RGBA PNG | `game/images/items/ev_<name>.png` | `game/images/items/ev_<name>.png` |
| UI 界面与悬钟图标 | 按需矢量/高清切图 | RGBA PNG | `game/images/ui/` | `gui/` 与 `screens.rpy` 引用 |

---

## 二、 五位角色立绘与表情差分清单（共 45 张独立透明立绘）

### 2.1 白鹭 栞（Shiori Shirasagi）｜ID: `shiori`（7 张）

- **角色外貌锁定提示词（Character Visual Anchor Prompt）**：
  `1girl, Shiori Shirasagi, 17-year-old delicate anime girl, medium-long silver-white hair with soft pale ice-blue tint and gently curled hair tips, black gothic lace ribbon hair ornament on side, luminous glacial ice-blue eyes with subtle heterochromia shimmer and a distinct glowing diamond-shaped crystal highlight in her right eye, refined deep midnight-blue and ivory-white gothic music conservatory uniform, layered pleated collar with black lace trim, gleaming silver tuning fork brooch pinned at cravat, slender graceful posture`

| 序号 | 表情 ID | Ren'Py 标签 | 文件路径 | 表情/姿态英文差分词（Expression Modifier Prompt） |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `neutral` | `shiori neutral` | `game/images/sprites/shiori/shiori_neutral.png` | `calm composed expression, serene gentle gaze, relaxed closed lips, poised hands near waist, cool elegant aura` |
| 2 | `thinking` | `shiori thinking` | `game/images/sprites/shiori/shiori_thinking.png` | `thoughtful analytical expression, slightly furrowed brows, eyes glancing slightly aside, one slender finger lightly resting near chin` |
| 3 | `surprised` | `shiori surprised` | `game/images/sprites/shiori/shiori_surprised.png` | `surprised wide eyes, slight gasp with parted lips, raised eyebrows, subtle recoil posture, startled gaze` |
| 4 | `determined` | `shiori determined` | `game/images/sprites/shiori/shiori_determined.png` | `fierce determined expression, sharp focused gaze straight ahead, firm eyebrows, one hand raised holding a glowing silver tuning fork upright, resolute courtroom stance` |
| 5 | `sad` | `shiori sad` | `game/images/sprites/shiori/shiori_sad.png` | `melancholic sorrowful expression, downcast glistening eyes, knitted brows, faint trembling lips, fragile lonely atmosphere` |
| 6 | `blush` | `shiori blush` | `game/images/sprites/shiori/shiori_blush.png` | `soft shy blush across pale cheeks, slightly averted eyes, delicate embarrassed small smile, hand lightly touching silver brooch` |
| 7 | `awaken` | `shiori awaken` | `game/images/sprites/shiori/shiori_awaken.png` | `awakened synesthesia trance expression, intense glowing ice-blue diamond light radiating from right eye, floating luminous cyan musical soundwave ribbons around shoulders, wind-swept silver hair, breathtaking transcendent aura` |

---

### 2.2 月咏 纱夜（Saya Tsukuyomi）｜ID: `saya`（10 张）

- **角色外貌锁定提示词（Character Visual Anchor Prompt）**：
  `1girl, Saya Tsukuyomi, 18-year-old regal gothic anime girl, waist-length glossy jet-black straight hair in classical hime cut with blunt sidelocks, dark crimson velvet rose and delicate gold filigree hairpin, deep crimson-red eyes with intricate cross-shaped starlight highlights, aristocratic black and gold-trimmed gothic abbey choir dress, translucent sheer black chiffon shoulder cape, black lace wrist cuff on left wrist, saintly refined elegance`

| 序号 | 表情 ID | Ren'Py 标签 | 文件路径 | 表情/姿态英文差分词（Expression Modifier Prompt） |
| :--- | :--- | :--- | :--- | :--- |
| 8 | `neutral` | `saya neutral` | `game/images/sprites/saya/saya_neutral.png` | `serene dignified expression, calm composed crimson eyes, graceful poised posture, hands lightly folded in front` |
| 9 | `gentle_smile` | `saya gentle_smile` | `game/images/sprites/saya/saya_gentle_smile.png` | `warm saintly gentle smile, softly curved eyes, tender maternal warmth, head slightly tilted gracefully` |
| 10 | `praying` | `saya praying` | `game/images/sprites/saya/saya_praying.png` | `eyes gently closed in silent prayer, slender hands clasped together over chest, devout solemn expression, faint ethereal candlelight glow` |
| 11 | `surprised` | `saya surprised` | `game/images/sprites/saya/saya_surprised.png` | `widened shocked crimson eyes, slightly parted lips, one hand raised defensively near chest, rare break in composure` |
| 12 | `cold_glare` | `saya cold_glare` | `game/images/sprites/saya/saya_cold_glare.png` | `chilling cold glare, narrowed sharp crimson eyes, stern aristocratic frown, intimidating protective aura, shadow across upper brow` |
| 13 | `sad` | `saya sad` | `game/images/sprites/saya/saya_sad.png` | `deeply sorrowful expression, mournful lowered gaze, subtle frown of quiet grief, hand gently gripping her left lace wrist cuff` |
| 14 | `crying` | `saya crying` | `game/images/sprites/saya/saya_crying.png` | `heartbroken crying expression, glistening tears streaming down pale cheeks, trembling lips, anguished reddened crimson eyes` |
| 15 | `blush` | `saya blush` | `game/images/sprites/saya/saya_blush.png` | `delicate rosy blush on cheeks, shy flustered smile, eyes glancing away softly, fingers lightly touching dark red rose hair ornament` |
| 16 | `guilty` | `saya guilty` | `game/images/sprites/saya/saya_guilty.png` | `tormented guilty expression, pained apologetic eyes looking downwards, furrowed brows, shoulders slightly drawn inward under heavy remorse` |
| 17 | `shadow` | `saya shadow` | `game/images/sprites/saya/saya_shadow.png` | `ominous shadowed upper face, glowing crimson pupils piercing through dark gloom, enigmatic unreadable half-smile, unsettling gothic suspense mood` |

---

### 2.3 黑曜 凛（Rin Kokuyou）｜ID: `rin`（10 张）

- **角色外貌锁定提示词（Character Visual Anchor Prompt）**：
  `1girl, Rin Kokuyou, 17-year-old sharp-witted gothic anime girl, cool smoky-gray-violet short bob haircut with one long slender side braid fastened by a small antique bronze gear hairclip, sharp cat-like amber-gold eyes with fine clock-dial ring highlights inside the iris, tailored ink-black gothic waistcoat over crisp white blouse with white lace jabot cravat, short dark shoulder cloak, ornate antique brass pocket watch chain draped across waistcoat, refined gothic steampunk clockmaker aesthetic`

| 序号 | 表情 ID | Ren'Py 标签 | 文件路径 | 表情/姿态英文差分词（Expression Modifier Prompt） |
| :--- | :--- | :--- | :--- | :--- |
| 18 | `neutral` | `rin neutral` | `game/images/sprites/rin/rin_neutral.png` | `cool aloof neutral expression, sharp analytical amber eyes, arms lightly crossed, confident upright stance` |
| 19 | `smirk` | `rin smirk` | `game/images/sprites/rin/rin_smirk.png` | `confident sarcastic smirk, raised eyebrow, mischievous sharp cat-like gaze, one hand dangling her antique brass pocket watch` |
| 20 | `annoyed` | `rin annoyed` | `game/images/sprites/rin/rin_annoyed.png` | `irritated exasperated expression, furrowed brows, sharp side-eye glare, slight frown, impatient sigh posture` |
| 21 | `surprised` | `rin surprised` | `game/images/sprites/rin/rin_surprised.png` | `caught off guard surprised expression, wide amber eyes, slight open mouth, momentarily flustered posture` |
| 22 | `thinking` | `rin thinking` | `game/images/sprites/rin/rin_thinking.png` | `deep calculating thinking expression, narrowed eyes staring at open brass pocket watch in palm, intense logical focus` |
| 23 | `serious` | `rin serious` | `game/images/sprites/rin/rin_serious.png` | `grim serious expression, piercing razor-sharp gaze forward, tightly set jaw, one hand pointing accusingly or resting on waistcoat` |
| 24 | `blush` | `rin blush` | `game/images/sprites/rin/rin_blush.png` | `tsundere flustered blush spreading across cheeks and ear tips, looking sharply away with embarrassed frown, hand fiddling with side braid` |
| 25 | `vulnerable` | `rin vulnerable` | `game/images/sprites/rin/rin_vulnerable.png` | `rare fragile vulnerable expression, lowered trembling gaze, brows knitted in hidden fear of loss, gripping her pocket watch tightly against chest` |
| 26 | `angry` | `rin angry` | `game/images/sprites/rin/rin_angry.png` | `fierce angry expression, blazing golden eyes, sharp shouting open mouth, tense dynamic posture, cloak fluttering slightly` |
| 27 | `soft_smile` | `rin soft_smile` | `game/images/sprites/rin/rin_soft_smile.png` | `rare genuine soft gentle smile, relaxed warm amber eyes, subtle blush of relief, dropping all sarcastic armor` |

---

### 2.4 雾岛 璃音（Rion Kirishima）｜ID: `rion`（9 张）

- **角色外貌锁定提示词（Character Visual Anchor Prompt）**：
  `1girl, Rion Kirishima, 16-year-old ethereal fragile gothic anime girl, soft pale lavender-silver wavy hair styled in low twin tails adorned with silver crescent moon hairpins, dreamy translucent lavender-violet eyes with delicate glowing crescent moon highlights, ivory-white and midnight-blue velvet ruffled gothic dress with layered lace cuffs and ribbon bows, gently hugging an antique leather-bound parchment music tome against her chest, poetic doll-like mysterious aura`

| 序号 | 表情 ID | Ren'Py 标签 | 文件路径 | 表情/姿态英文差分词（Expression Modifier Prompt） |
| :--- | :--- | :--- | :--- | :--- |
| 28 | `neutral` | `rion neutral` | `game/images/sprites/rion/rion_neutral.png` | `quiet dreamy neutral expression, soft distant lavender eyes, delicate serene posture hugging old parchment scorebook` |
| 29 | `mysterious_smile` | `rion mysterious_smile` | `game/images/sprites/rion/rion_mysterious_smile.png` | `enigmatic poetic faint smile, half-lidded knowing eyes, head tilted slightly, hauntingly tranquil aura` |
| 30 | `reading` | `rion reading` | `game/images/sprites/rion/rion_reading.png` | `quietly absorbed in reading an open aged parchment manuscript held in both hands, downcast lashes, gentle studious poise` |
| 31 | `surprised` | `rion surprised` | `game/images/sprites/rion/rion_surprised.png` | `delicate startled expression, widened lavender eyes, tiny gasp, clutching the old music book closer to her chest` |
| 32 | `fear` | `rion fear` | `game/images/sprites/rion/rion_fear.png` | `terrified trembling expression, contracted pupils, pale face, shoulders hunched slightly, fearful wide eyes staring ahead` |
| 33 | `crying` | `rion crying` | `game/images/sprites/rion/rion_crying.png` | `silent heartbreaking tears overflowing from lavender eyes, trembling bittersweet smile mixed with sorrow, teardrops sparkling on pale cheeks` |
| 34 | `weak` | `rion weak` | `game/images/sprites/rion/rion_weak.png` | `frail exhausted expression, half-closed weary eyes, pale complexion, one hand weakly resting near collar as if short of breath` |
| 35 | `blush` | `rion blush` | `game/images/sprites/rion/rion_blush.png` | `gentle shy pink blush on pale cheeks, eyes peeking warmly over the top edge of her parchment book, tender affectionate smile` |
| 36 | `resolved` | `rion resolved` | `game/images/sprites/rion/rion_resolved.png` | `unexpectedly fierce resolute expression, crystal-clear luminous lavender gaze straight ahead, steady composed lips, quiet unshakable courage` |

---

### 2.5 绯樱 奏（Kanade Hizakura）｜ID: `kanade`（9 张）

- **角色外貌锁定提示词（Character Visual Anchor Prompt）**：
  `1girl, Kanade Hizakura, 18-year-old vibrant passionate gothic anime girl, lush burgundy-wine long wavy hair with warm rose-brown highlights tied in a high side ponytail with a large dark velvet ribbon bow, sparkling emerald-green crystal-clear eyes with dual musical-note and diamond highlights, rich burgundy and black velvet gothic music academy dress accented with ornate gold braided epaulettes and lace trim, lively expressive posture`

| 序号 | 表情 ID | Ren'Py 标签 | 文件路径 | 表情/姿态英文差分词（Expression Modifier Prompt） |
| :--- | :--- | :--- | :--- | :--- |
| 37 | `neutral` | `kanade neutral` | `game/images/sprites/kanade/kanade_neutral.png` | `friendly relaxed neutral expression, bright clear emerald eyes, soft pleasant smile, open approachable posture` |
| 38 | `bright_smile` | `kanade bright_smile` | `game/images/sprites/kanade/kanade_bright_smile.png` | `radiant beaming joyful smile, sparkling energetic emerald eyes, cheerful upbeat pose with one hand raised warmly like candlelight in winter` |
| 39 | `playful` | `kanade playful` | `game/images/sprites/kanade/kanade_playful.png` | `teasing playful wink with one eye closed, cheeky lively grin, tilted head, lighthearted charming gesture` |
| 40 | `surprised` | `kanade surprised` | `game/images/sprites/kanade/kanade_surprised.png` | `dramatically surprised expression, wide sparkling eyes, open mouth gasp, hands raised in startled reaction` |
| 41 | `worried` | `kanade worried` | `game/images/sprites/kanade/kanade_worried.png` | `anxious worried expression, furrowed brows, troubled emerald eyes glancing sideways, fingers nervously clasping her sleeve` |
| 42 | `angry` | `kanade angry` | `game/images/sprites/kanade/kanade_angry.png` | `passionate fiery angry expression, fierce emerald glare, indignant shouting mouth, protective defiant posture` |
| 43 | `broken_crying` | `kanade broken_crying` | `game/images/sprites/kanade/kanade_broken_crying.png` | `emotionally shattered weeping expression, heavy tears streaming down face, trembling open mouth sobbing, red-rimmed devastated emerald eyes, clutching chest in agony` |
| 44 | `blush` | `kanade blush` | `game/images/sprites/kanade/kanade_blush.png` | `warm lively blush across cheeks, bright bashful grin, playful embarrassed gaze, touching her velvet ribbon bow` |
| 45 | `gentle` | `kanade gentle` | `game/images/sprites/kanade/kanade_gentle.png` | `deeply tender compassionate expression, soft moist emerald eyes, warm reassuring smile full of quiet devotion and strength` |

---

## 三、 12 张 1920×1080 哥特场景背景清单（`bg_*`）

| 序号 | 背景 ID | 中文场景名 | 主要登场幕次 | 文件路径 | ComfyUI 英文生成提示词（结合 BG Style Prefix） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `bg_chapel_night` | 琉璃大礼拜堂・子夜烛火 | Act 1 序曲、Act 2 暴雨夜、Bad End B | `game/images/bg/bg_chapel_night.png` | `grand gothic cathedral music chapel interior at midnight, soaring ribbed stone arches, towering stained glass windows frosted with winter snow, hundreds of flickering ivory pillar candles lining the aisle, antique mahogany conductor podium and grand pipe organ in the distance, deep indigo shadows and warm amber candlelight contrast, floating dust motes` |
| 2 | `bg_chapel_day` | 琉璃大礼拜堂・雪雾微光 | Act 1 初次调查、Act 2 日间 | `game/images/bg/bg_chapel_day.png` | `grand gothic cathedral music chapel interior in overcast winter daylight, pale silver-blue snow mist light filtering through massive colorful stained glass rose windows, polished dark marble floor reflecting pastel rainbow shards, antique music stands and extinguished candelabra, serene cold melancholic atmosphere` |
| 3 | `bg_corridor_glass` | 琉璃共鸣长廊・彩绘玻璃 | Act 1 调查、幕间转场 | `game/images/bg/bg_corridor_glass.png` | `long soaring gothic conservatory corridor lined with towering pointed-arch stained glass windows depicting musical angels and bells, pale moonlight and icy snow mist shining through translucent cobalt and crimson glass onto checkered black-and-ivory stone tiles, slender glass resonance chimes hanging from vaulted ceiling, fractured glass shards glimmering on floor` |
| 4 | `bg_courtyard_snow` | 雪雾修院中庭・枯玫瑰与石像 | Act 1 调查、Normal End | `game/images/bg/bg_courtyard_snow.png` | `secluded gothic abbey courtyard enveloped in dense luminous winter snow mist under a pale crescent moon, frozen stone fountain with weeping angel statue holding a harp, snow-dusted withered dark crimson rose vines climbing wrought-iron arches, towering glass bell tower silhouette looming in misty background` |
| 5 | `bg_clockwork_room` | 青铜齿轮钟室・悬吊琉璃钟 | Act 2 齿轮探索与悬钟解谜 | `game/images/bg/bg_clockwork_room.png` | `colossal gothic clockwork belfry mechanism chamber, interlocking giant antique bronze gears, brass pendulums and iron chains, five ornate translucent crystal glass hanging bells of distinct subtle hues (ice blue, crimson, amber, lavender, ruby) suspended symmetrically from arched beams, warm golden lantern shafts piercing cold blue mist` |
| 6 | `bg_archive_library` | 古谱档案阁・螺旋书架与烛台 | Act 2 前段调查 | `game/images/bg/bg_archive_library.png` | `labyrinthine circular gothic music archive library, towering dark mahogany spiral bookshelves packed with ancient parchment scrolls and leather-bound sheet music tomes, wrought-iron spiral staircase, warm brass candelabras glowing softly on oak reading tables, floating golden dust in dim mysterious light` |
| 7 | `bg_archive_fire` | 古谱档案阁・余烬与焚毁现场 | Act 2 火灾危机与辨伪 | `game/images/bg/bg_archive_fire.png` | `smoldering aftermath of a devastated gothic music archive library fire, charred collapsed mahogany bookshelves, glowing orange embers and drifting ash particles in thick smoky air, burnt sheet music pages scattered across scorched stone floor, flickering residual flames casting dramatic crimson-orange light against cold moonlight from shattered skylight` |
| 8 | `bg_glass_coffin_vault` | 地下共鸣密室・冰封玻璃棺 | Act 1 密室发现与调查 | `game/images/bg/bg_glass_coffin_vault.png` | `subterranean circular gothic resonance vault made of black basalt stone, an ornate transparent crystal-glass coffin resting on a raised dais at center surrounded by swirling freezing cyan ice mist and frost crystals, faint glowing golden dust runes shimmering along curved stone wall, eerie ethereal cold blue illumination` |
| 9 | `bg_roundtable_trial` | 审诗圆桌审判厅・哥特穹顶与天平 | Act 1 & Act 3 审诗圆桌 | `game/images/bg/bg_roundtable_trial.png` | `dramatic circular gothic trial chamber beneath a vast stained-glass dome, ornate obsidian and gold round table with five high-backed velvet chairs, colossal hovering antique brass scales of poetic judgment suspended at center above glowing acoustic geometric runes, twelve tall flickering candelabra, high-contrast theatrical chiaroscuro lighting` |
| 10 | `bg_dorm_night` | 少女寝室・蕾丝窗帘与雪夜月光 | Act 2 深夜独处羁绊 | `game/images/bg/bg_dorm_night.png` | `cozy elegant gothic boarding academy girl's dormitory bedroom at snowy midnight, tall arched window draped with billowing translucent ivory lace curtains, silvery moonlight streaming over a carved dark wood desk with antique lamp, tea set, violin case and sheet music, soft snow falling outside, intimate warm-and-cool serene atmosphere` |
| 11 | `bg_belfry_top` | 钟楼顶端・巨型琉璃主钟与暴风雪 | Act 3 最终决战 | `game/images/bg/bg_belfry_top.png` | `open-air summit of a colossal gothic glass bell tower amidst a raging midnight snowstorm, enormous breathtaking translucent sapphire-crystal main bell suspended from blackened stone arches, cracks of blinding cyan acoustic light pulsing across the giant glass bell, swirling blizzards and lightning-lit storm clouds over sheer sea cliffs below` |
| 12 | `bg_cliff_dawn` | 破晓海崖・云开见日与碎裂琉璃光尘 | True End 终幕 | `game/images/bg/bg_cliff_dawn.png` | `breathtaking coastal cliff overlooking a calm shimmering winter sea at golden dawn, heavy storm clouds parting to reveal radiant rose-gold sunrise beams, ruined gothic glass bell tower silhouette behind, millions of iridescent shattered crystal glass dust particles floating and sparkling in the warm morning breeze, triumphant hopeful catharsis` |

---

## 四、 9 张 1920×1080 关键剧情事件 CG 与标题主视觉清单（`cg_*`）

| 序号 | CG ID | 中文标题 | 触发剧情节点 | 文件路径 | 构图与 ComfyUI 英文生成提示词（结合 CG Style Prefix + 对应角色 Anchor） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | `cg_title_main` | 标题主视觉《终夜琉璃之召》 | 标题界面（Title Screen） | `game/images/cg/cg_title_main.png` | `widescreen key visual illustration, Shiori Shirasagi (silver-white medium-long hair with ice-blue tint, black lace ribbon, glowing ice-blue diamond-highlight right eye, deep midnight-blue and ivory gothic academy uniform) standing in foreground right-of-center looking back over shoulder, holding up a glowing pure silver tuning fork radiating delicate cyan soundwave rings; behind her looms the majestic snow-mist shrouded gothic glass bell tower on a cliff under a massive pale moon, falling glowing snow crystals and translucent glass shards, clean negative space on upper left for game title logo` |
| 1 | `cg_01_glass_coffin` | CG01・冰棺中的守门人 | Act 1 Scene 1.2 密室异变 | `game/images/cg/cg_01_glass_coffin.png` | `dramatic cinematic event CG, inside a dark basalt gothic vault filled with swirling cyan frost mist, an elegant older woman conductor in dark silver-trimmed coat lying peacefully frozen inside an ornate transparent crystal glass coffin, frost patterns encasing her, a snapped two-piece pure silver tuning fork pierced into the ice above her heart; in the soft-focus foreground stand silhouetted startled gothic academy girls holding flickering candles, glowing golden dust inscription shimmering faintly on the stone wall behind` |
| 2 | `cg_02_saya_prayer` | CG02・血蜡与月下圣咏 | Act 1 Scene 1.3 中庭偶遇 | `game/images/cg/cg_02_saya_prayer.png` | `poetic emotional event CG, Saya Tsukuyomi (waist-length jet-black hime-cut hair, dark crimson rose gold hairpin, black-and-gold gothic choir dress with sheer black chiffon cape) kneeling in a snow-mist abbey courtyard beneath pale moonlight, eyes gently closed in sorrowful prayer, clutching an antique music score stained with dark crimson melted wax drops tightly to her chest, withered snow-covered red roses framing the foreground, delicate glowing snow falling around her` |
| 3 | `cg_03_rin_clockwork` | CG03・齿轮与悬钟的调律 | Act 2 Scene 2.4 齿轮钟室 | `game/images/cg/cg_03_rin_clockwork.png` | `atmospheric cinematic event CG, low-angle shot inside a monumental gothic clockwork chamber filled with luminous giant antique bronze gears and five glowing suspended crystal bells, Rin Kokuyou (smoky gray-violet short bob with single side braid and bronze gear clip, sharp amber-gold clock-dial eyes, black waistcoat, white lace jabot, brass pocket watch chain) looking upward with intense focused devotion as she strikes a tuning fork beside a glowing crystal bell, warm golden gearlight contrasting cool sapphire bell reflections` |
| 4 | `cg_04_trial_clash` | CG04・审诗圆桌的光纹交锋 | Act 3 Scene 3.1 终极审诗 | `game/images/cg/cg_04_trial_clash.png` | `dynamic high-tension courtroom climax CG, circular gothic trial hall under a soaring dome, five gothic academy girls standing around an obsidian round table beneath towering glowing brass scales; Shiori Shirasagi (silver-blue hair, glowing cyan diamond right eye) pointing forward decisively as luminous cyan and crimson musical waveform ribbons clash and interweave across the air between her and the other four girls (jet-black hime-cut Saya, short gray-violet Rin, lavender twin-tail Rion, burgundy high-side-ponytail Kanade), dramatic flaring candlelight and flying parchment sheets` |
| 5 | `cg_05_rion_flames` | CG05・余烬中的决绝护卷 | Act 2 Scene 2.2 档案阁失火 | `game/images/cg/cg_05_rion_flames.png` | `heart-wrenching dramatic event CG, inside a burning collapsed gothic music archive library engulfed in roaring amber flames and drifting black ash, Rion Kirishima (pale lavender-silver wavy low twin tails, silver crescent moon hairpins, lavender eyes, ivory-and-midnight-blue ruffled gothic dress smeared with soot and singed edges) kneeling amid scorched floor planks, desperately shielding a charred ancient leather chronicle tightly in her arms while crystalline tears stream down her pale soot-stained cheeks, fiercely bittersweet resolved gaze toward camera` |
| 6 | `cg_06_kanade_cello` | CG06・暴雨夜的断弦崩泣 | Act 2 Scene 2.5 礼拜堂崩溃 | `game/images/cg/cg_06_kanade_cello.png` | `visceral emotionally explosive event CG, inside a dark stormy gothic chapel illuminated by cold blue lightning flashing through rain-lashed stained glass windows, Kanade Hizakura (burgundy-rose long wavy high side ponytail with velvet bow, emerald crystal eyes brimming with tears, burgundy-and-black velvet gothic dress with gold epaulettes) collapsed on her knees beside an antique wooden cello, the snapped metallic A-string whipping mid-air with tiny crimson droplets sparkling from her cut fingertips, shattered weeping anguish, flying candle sparks and sheet music` |
| 7 | `cg_07_true_dawn` | CG07・破晓的第五和弦 | True End 终幕大团圆 | `game/images/cg/cg_07_true_dawn.png` | `glorious cathartic True Ending CG, warm golden-rose sunrise breaking through parting winter storm clouds over a crumbling gothic glass bell tower on a sea cliff; all five academy girls standing together bathed in radiant morning light smiling warmly at one another with tears of joy — Shiori (silver-blue hair) at center holding her silver tuning fork, flanked by Saya (black hime-cut), Rin (gray-violet bob), Rion (lavender twin-tails), and Kanade (burgundy side ponytail) — millions of dazzling rainbow crystal glass shards drifting upward like stardust into the clear dawn sky` |
| 8 | `cg_08_bad_doll` | CG08・琉璃棺中的永恒安魂曲 | Bad End B 悲剧终幕 | `game/images/cg/cg_08_bad_doll.png` | `hauntingly gorgeous tragic Bad Ending CG, eternally frozen silent gothic chapel bathed in icy cobalt moonlight; the five gothic academy girls frozen forever in graceful serene performance poses—praying, playing cello, harp, and holding tuning fork—their skin and dresses gradually crystallized into translucent luminous blue-white porcelain glass dolls with faint frost cracks, blank peaceful smiles, surreal eerie crystal dust suspended motionless in timeless silence` |

---

## 五、 12 件「音骸物证」完整档案与图标清单（`ev_*`）

> 图标生成统一前缀：`masterpiece, exquisite Japanese gothic fantasy visual novel item icon, ornate dark-gold filigree border aesthetic, dramatic studio rim lighting, clean centered object on pure dark transparent background, crisp painterly detail, no text`

| 序号 | 物证 ID | 中文名称 | 获取幕次与地点 | 游戏内档案描述（供 UI 展示） | 审诗圆桌 / 辨伪核心用途 | 图标路径与英文 Prompt |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `ev_broken_fork` | **断折的纯银基准音叉** | Act 1・地下共鸣密室 | 刻有「440Hz / A.v.K」的克莱因首席随身纯银音叉。断面并非刀斧砍击，而是呈现出从金属内部向外震裂的罕见结晶纹路。 | Act 1 圆桌第3轮（排除普通凶杀）；Act 3 圆桌第2轮（证明首席以自身共振自封） | `game/images/items/ev_broken_fork.png`<br>`a snapped two-piece antique pure silver tuning fork with crystalline fractured cross-section, faint frost mist clinging to engraved metal, luminous icy blue glow` |
| 2 | `ev_gold_review` | **金粉判词拓片** | Act 1・地下共鸣密室 | 密室石壁浮现的匿名乐评：「五人之中，有一人正在演奏窃来的心跳。」细看之下，金粉微粒严格按照声波干涉的克拉尼几何图样排列。 | Act 1 圆桌第3轮（证明判词非人手书写，乃主钟超低频共振所刻） | `game/images/items/ev_gold_review.png`<br>`dark basalt parchment rubbing featuring shimmering golden dust acoustic Chladni wave geometric patterns and glowing golden music staves, mysterious gothic aesthetic` |
| 3 | `ev_wax_score` | **沾染红蜡的《绝响谱》扉页** | Act 1・琉璃大礼拜堂 | 指挥台上的《七夜绝响谱》首页。滴落有圣歌队专属暗红蔷薇蜜蜡，且第三小节拍号被人用极细的 0.3mm 黑色工程钢笔从 4/4 改为了 7/8——黑墨精准压在凝固红蜡边缘之上。 | Act 1 辨伪1（击破纱夜撒谎）；Act 1 圆桌第1轮（证明滴蜡与改拍分属两人，洗清纱夜改谱嫌疑） | `game/images/items/ev_wax_score.png`<br>`antique ivory parchment sheet music page stained with dark crimson rose wax seal drops and crisp black technical ink corrections over musical staff notes` |
| 4 | `ev_corridor_glass` | **裂纹彩绘玻璃残片** | Act 1・琉璃共鸣长廊 | 子时第 13 声裂音震落的蓝紫色琉璃碎片，断口边缘凝结着只有地下共鸣密室才具备的极寒冷凝霜花。 | Act 1 圆桌第2轮（佐证塔顶主钟与地下密室声学贯通，引出凛的拍频换算） | `game/images/items/ev_corridor_glass.png`<br>`jagged shard of intricate gothic cobalt-and-violet stained glass edged with sparkling blue ice frost crystals and prismatic light refraction` |
| 5 | `ev_burned_roster` | **焦黑的旧乐院名册残页** | Act 1 尾声・审诗天平暗格 | 审诗天平震落出的焦黄名册残片。正面可见被掩盖的「三年前偏殿失火」记录，纸背隐现五个更早年份的幼童姓氏缩写与一行被粗暴划去的词——「第零声部」。 | Act 1 悬念收尾核心证物；衔接 Act 2 火灾历史调查 | `game/images/items/ev_burned_roster.png`<br>`charred edges antique parchment academy roster page with scorched corners, gothic ink calligraphy and a heavily scratched-out mysterious line at bottom` |
| 6 | `ev_brass_pin` | **焦痕黄铜钟栓** | Act 2・青铜齿轮钟室 | 黑曜凛三年前从旧偏殿火场抢救出的古老机械限位栓。经火炙烤的黄铜表面刻着十三年前的铸造纪年与华丽的「绯樱」家徽。 | Act 2 串联「三年前火灾」与「十三年前铸钟原罪」的物理桥梁 | `game/images/items/ev_brass_pin.png`<br>`scorched antique brass clockwork locking pin engraved with ornate sakura crest and roman numerals, soot smudges and faint golden metallic sheen` |
| 7 | `ev_charred_chronicle` | **《铸钟残录》残卷** | Act 2・古谱档案阁余烬 | 雾岛璃音冒着烈火死死护在怀里的古院禁书残卷。零星字句记载了十三年前「声骸铸钟」惨案：主钟需以生魂为楔，唯有以半身记忆封核方能化吞噬为回声。 | Act 2 辨伪2（戳穿璃音顶罪谎言）；Act 3 圆桌第3轮（揭露十三年前火灾真相） | `game/images/items/ev_charred_chronicle.png`<br>`half-burnt ancient leather-bound gothic chronicle book bound with silver clasps, glowing faint embers and delicate scorched parchment pages showing bell diagrams` |
| 8 | `ev_hizakura_letter` | **绯樱家蜡封密信** | Act 2・档案阁暗屉 / 暴雨夜 | 寄给绯樱奏的家族密函，火漆印有绯樱家徽。信中以恶毒谎言威胁：“十三年前铸钟秘辛绝不可外泄，若仪式中断，受钟魂滋养的五人必将同时心停惨死。” | Act 2 辨伪3（逼出奏的真相）；Act 3 圆桌第1轮（还原纵火动机） | `game/images/items/ev_hizakura_letter.png`<br>`creased gothic cream envelope sealed with broken deep-burgundy sakura wax seal, partially singed corner, ominous elegant wax stamp` |
| 9 | `ev_cello_string` | **崩断的染血大提琴A弦** | Act 2・暴雨夜大礼拜堂 | 绯樱奏情绪失控时拉断的羊肠缠银琴弦，沾染着她划破指尖的鲜血；弦芯卷曲处竟缠绕着一缕属于雾岛璃音的淡紫银色发丝。 | Act 2 辨伪3（铁证奏在档案阁与璃音发生拉扯）；Act 3 圆桌第1轮（洗清璃音纵火罪） | `game/images/items/ev_cello_string.png`<br>`coiled snapped metallic silver cello string with tiny crimson blood droplets and a single delicate strand of pale lavender-silver hair intertwined` |
| 10 | `ev_zero_manuscript` | **「第零声部」指挥手稿** | Act 2・齿轮钟室悬钟解谜奖励 | 藏于五钟谐振暗格的泛黄手稿，夹着四岁幼童歪扭的音符涂鸦与克莱因首席的含泪批注：「给忘却名字的白鹭：当你再次听见话语的颜色，请不要独自走回钟里。」 | Act 3 圆桌第3轮（第二重反转核心铁证，唤醒主角视音症与半身记忆）；True End 必备物证 | `game/images/items/ev_zero_manuscript.png`<br>`glowing luminous antique music conductor manuscript tied with silver thread, glowing ice-blue musical notes floating softly above aged parchment` |
| 11 | `ev_copper_cylinder` | **克莱因首席的留声铜筒** | Act 2・齿轮钟室隐藏机械盒 | 由黑曜凛用怀表齿轮修复播放的精密声学铜筒。录下了子时前十分钟首席开启玻璃棺低温阀、折断音叉自封的最后遗言。 | Act 3 圆桌第2轮（第一重反转核心铁证，证明首席是自封守门人）；True End 必备物证 | `game/images/items/ev_copper_cylinder.png`<br>`intricate antique engraved copper phonograph recording cylinder with tiny brass gears and faint luminous cyan acoustic grooves` |
| 12 | `ev_silver_ribbon` | **褪色的幼年黑蕾丝发带** | Act 2 深夜羁绊 / Act 3 审诗前 | 月咏纱夜珍藏十三年的旧物，布料边缘有微弱火烤焦痕，内侧以银线绣着一只振翅的小白鹭。见证五位少女十三年前便已结下的羁绊。 | Act 3 圆桌第3轮（唤醒童年记忆与情感爆发）；True End 必备情感钥匙 | `game/images/items/ev_silver_ribbon.png`<br>`delicate faded antique black gothic lace hair ribbon with faint scorched fringe and tiny gleaming silver embroidered egret feather motif` |

---

## 六、 音频资产清单（BGM & SFX）

### 6.1 原创背景音乐清单（`game/audio/bgm/`，共 9 首）
| 序号 | BGM ID | 文件路径 | 风格与乐器编配 | 对应剧情场景 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `bgm_title_nocturne` | `game/audio/bgm/bgm_title_nocturne.ogg` | 空灵玻璃琴（Glass Harmonica）+ 钢琴夜曲 + 微弱大提琴长音，冷艳凄美 | 标题主界面、序幕开篇 |
| 2 | `bgm_chapel_mystery` | `game/audio/bgm/bgm_chapel_mystery.ogg` | 哥特管风琴低鸣 + 竖琴琶音 + 钟摆微响，静谧诡谲 | 大礼拜堂、琉璃共鸣长廊、日常探索 |
| 3 | `bgm_investigation_clockwork` | `game/audio/bgm/bgm_investigation_clockwork.ogg` | 精准滴答机械节拍 + 羽管键琴 + 悬疑大提琴拨弦 | 自由搜证、地下玻璃棺密室、齿轮钟室解谜 |
| 4 | `bgm_synesthesia_pulse` | `game/audio/bgm/bgm_synesthesia_pulse.ogg` | 心跳低音脉冲 + 空灵晶石合成泛音 + 紧绷弦乐震音 | 3 场「视音联觉辨伪」专属曲 |
| 5 | `bgm_roundtable_trial` | `game/audio/bgm/bgm_roundtable_trial.ogg` | 疾驰巴洛克哥特小提琴 + 庄严女高音无词圣咏 + 定音鼓 | 2 场「审诗圆桌」高燃推理质证 |
| 6 | `bgm_crisis_flames` | `game/audio/bgm/bgm_crisis_flames.ogg` | 狂躁大提琴急板 + 铜管低吼 + 破碎钟声不协和音 | 第十三声裂音异变、古谱档案阁火灾、暴雨夜断弦 |
| 7 | `bgm_bond_snowlight` | `game/audio/bgm/bgm_bond_snowlight.ogg` | 温柔独奏钢琴 + 轻柔大提琴与竖琴二重奏，微暖微酸 | 少女寝室深夜独处羁绊、心灵救赎独白 |
| 8 | `bgm_true_dawn` | `game/audio/bgm/bgm_true_dawn.ogg` | 宏大交响合唱——女高音、管风琴、竖琴、大提琴与清脆琉璃钟共鸣升华 | 钟楼顶端合奏「第五和弦」、True End 破晓 |
| 9 | `bgm_bad_requiem` | `game/audio/bgm/bgm_bad_requiem.ogg` | 缓慢失真八音盒 + 空洞教堂长混响咏叹，极致冰冷凄美 | Normal End 留白尾声、Bad End A & B |

### 6.2 关键音效清单（`game/audio/sfx/`，共 18 组）
| 分类 | SFX ID | 文件路径 | 听觉特征与触发点 |
| :--- | :--- | :--- | :--- |
| 核心钟声 | `sfx_bell_toll` | `game/audio/sfx/sfx_bell_toll.ogg` | 宏大清越的琉璃主钟鸣响（带长玻璃泛音尾音） |
| 核心钟声 | `sfx_bell_13th_crack` | `game/audio/sfx/sfx_bell_13th_crack.ogg` | 刺耳撕裂的第十三声不协和裂音钟鸣 + 琉璃碎裂声 |
| 视音联觉 | `sfx_fork_ring` | `game/audio/sfx/sfx_fork_ring.ogg` | 440Hz 纯银音叉清澈高频蜂鸣（触发视音症/指证开场） |
| 视音联觉 | `sfx_synesthesia_glitch` | `game/audio/sfx/sfx_synesthesia_glitch.ogg` | 尖锐的伪音锯齿电波杂音（捕捉到谎言或解谜敲错） |
| 圆桌质证 | `sfx_evidence_present` | `game/audio/sfx/sfx_evidence_present.ogg` | 清脆有力的水晶撞击 + 低频鼓点（出示音骸反驳成功） |
| 圆桌质证 | `sfx_scale_drop` | `game/audio/sfx/sfx_scale_drop.ogg` | 沉重黄铜天平倾轧撞击声（审诗失误扣心音稳定值/转折） |
| 悬钟音阶 | `sfx_bell_note_c4` | `game/audio/sfx/sfx_bell_note_c4.ogg` | Ⅰ号苍霜钟清脆玻璃钟音（Do / C4, 261.6Hz） |
| 悬钟音阶 | `sfx_bell_note_d4` | `game/audio/sfx/sfx_bell_note_d4.ogg` | Ⅱ号绯蔷钟清脆玻璃钟音（Re / D4, 293.7Hz） |
| 悬钟音阶 | `sfx_bell_note_e4` | `game/audio/sfx/sfx_bell_note_e4.ogg` | Ⅲ号琥珀钟清脆玻璃钟音（Mi / E4, 329.6Hz） |
| 悬钟音阶 | `sfx_bell_note_g4` | `game/audio/sfx/sfx_bell_note_g4.ogg` | Ⅳ号薰月钟清脆玻璃钟音（Sol / G4, 392.0Hz） |
| 悬钟音阶 | `sfx_bell_note_a4` | `game/audio/sfx/sfx_bell_note_a4.ogg` | Ⅴ号赤樱钟清脆玻璃钟音（La / A4, 440.0Hz） |
| 剧情事件 | `sfx_glass_shatter` | `game/audio/sfx/sfx_glass_shatter.ogg` | 漫天大型琉璃晶石崩碎飞溅声（主钟破碎/彩绘玻璃震裂） |
| 剧情事件 | `sfx_clock_tick` | `game/audio/sfx/sfx_clock_tick.ogg` | 沉重古老的青铜齿轮咬合与怀表滴答声 |
| 剧情事件 | `sfx_fire_crackle` | `game/audio/sfx/sfx_fire_crackle.ogg` | 熊熊火焰噼啪燃烧与木梁坍塌声（古谱档案阁火灾） |
| 剧情事件 | `sfx_cello_snap` | `game/audio/sfx/sfx_cello_snap.ogg` | 极度刺耳的大提琴金属琴弦猛然崩断声（CG06 名场面） |
| 剧情事件 | `sfx_cylinder_play` | `game/audio/sfx/sfx_cylinder_play.ogg` | 老式留声铜筒发条上弦 + 沙沙底噪启动声（Act 3 反转） |
| 环境交互 | `sfx_page_turn` | `game/audio/sfx/sfx_page_turn.ogg` | 厚重羊皮纸翻页声（翻阅音骸证物/古谱） |
| 环境交互 | `sfx_wind_blizzard` | `game/audio/sfx/sfx_wind_blizzard.ogg` | 海崖呼啸的冰雪寒风环境音（中庭/钟楼顶端） |

---

## 七、 程序系统对接数据结构速查表（Programmers Quick-Spec）

### 7.1 5 枚琉璃悬钟解谜配置（`systems/puzzle_bells.rpy`）
```python
BELL_CONFIG = [
    {"id": 1, "name": "苍霜钟", "note": "Do (C4)", "color": "#7CE8FF", "sfx": "audio/sfx/sfx_bell_note_c4.ogg", "owner": "白鹭 栞"},
    {"id": 2, "name": "绯蔷钟", "note": "Re (D4)", "color": "#E05A78", "sfx": "audio/sfx/sfx_bell_note_d4.ogg", "owner": "月咏 纱夜"},
    {"id": 3, "name": "琥珀钟", "note": "Mi (E4)", "color": "#E6B86A", "sfx": "audio/sfx/sfx_bell_note_e4.ogg", "owner": "黑曜 凛"},
    {"id": 4, "name": "薰月钟", "note": "Sol (G4)", "color": "#C9A6F2", "sfx": "audio/sfx/sfx_bell_note_g4.ogg", "owner": "雾岛 璃音"},
    {"id": 5, "name": "赤樱钟", "note": "La (A4)", "color": "#FF5E78", "sfx": "audio/sfx/sfx_bell_note_a4.ogg", "owner": "绯樱 奏"},
]
BELL_SOLUTION = [5, 1, 4, 3, 2]  # 赤樱 -> 苍霜 -> 薰月 -> 琥珀 -> 绯蔷
```

### 7.2 3 场视音联觉辨伪配置（`systems/synesthesia.rpy`）
| 场次 ID | 对象 ID | 正确伪音索引（0-based） | 波形特征类型 | 正确击破物证 ID | 失败代价 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `syn_01_saya` | `saya` | `2`（第 3 句） | `crimson_jagged`（暗绯裂音） | `ev_wax_score` | 扣 1 点 `harmony`，允许重试 |
| `syn_02_rion` | `rion` | `1`（第 2 句） | `silver_weeping`（银白泣音） | `ev_charred_chronicle` | 扣 1 点 `harmony`，允许重试 |
| `syn_03_kanade` | `kanade` | `3`（第 4 句） | `scarlet_shatter`（灼红颤音） | `ev_cello_string` 或 `ev_hizakura_letter` | 扣 1 点 `harmony`，允许重试 |

### 7.3 2 场审诗圆桌多轮反驳配置（`systems/roundtable.rpy`）
| 审诗场次 | 轮次 | 核心质疑方 | 正确击破动作（物证 ID / 指认对象） | 剧情推进结果 |
| :--- | :--- | :--- | :--- | :--- |
| **Trial 1**（Act 1） | Round 1 | `rin` 指控 `saya` 改谱 | 出示 `ev_wax_score`（墨压红蜡） | 证明涂改在滴蜡之后，洗清纱夜改谱嫌疑 |
| **Trial 1**（Act 1） | Round 2 | 寻找真正改拍者 | 指认 `rin` + 佐证 `ev_corridor_glass` | 逼出凛承认改拍 7/8 是为阻断主钟共振 |
| **Trial 1**（Act 1） | Round 3 | 质疑密室行凶手法 | 出示 `ev_broken_fork` + `ev_gold_review` | 推翻普通谋杀，天平震出 `ev_burned_roster` |
| **Trial 2**（Act 3） | Round 1 | 追责古谱阁纵火案 | 出示 `ev_hizakura_letter` + `ev_cello_string` | 揭穿璃音顶罪、还原奏受威胁纵火真相 |
| **Trial 2**（Act 3） | Round 2 | 冰封首席的真凶是谁 | 推理「首席自封」+ 出示 `ev_copper_cylinder` | **第一重反转**：揭晓首席为十三年守门人 |
| **Trial 2**（Act 3） | Round 3 | 谁演奏了「窃来的心跳」 | 出示 `ev_zero_manuscript` + `ev_charred_chronicle` + `ev_silver_ribbon` | **第二重反转**：揭晓十三年前火灾与栞的半身牺牲 |
| **Trial 2**（Act 3） | Round 4 | 钟楼顶端的终局抉择 | 3 选 1（结合物证数、解谜状态与共鸣度） | 进入 True End / Normal End / Bad End B |

---

## 八、 资产完整性核验清单（QA Checklist）
- [x] 角色立绘总数：`7 (shiori) + 10 (saya) + 10 (rin) + 9 (rion) + 9 (kanade) = 45 张`（全部附带唯一英文 Anchor + 差分 Prompt）
- [x] 场景背景总数：`12 张`（`bg_chapel_night` 至 `bg_cliff_dawn` 全覆盖）
- [x] 事件 CG 与主视觉总数：`9 张`（`cg_title_main` + `cg_01` 至 `cg_08` 全覆盖）
- [x] 音骸物证总数：`12 件`（`ev_broken_fork` 至 `ev_silver_ribbon` 全闭环使用，无废证物）
- [x] 音律解谜（5钟）、视音辨伪（3场）、审诗圆桌（2场共7轮）、四大结局条件全部与 `STORY_BIBLE.md` 100% 一致。
