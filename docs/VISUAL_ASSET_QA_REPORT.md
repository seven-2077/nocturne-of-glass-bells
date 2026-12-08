# 《琉璃钟楼的终夜审诗》（Nocturne of Glass Bells）视觉资产生产与质检报告

> **生产引擎**：本地 ComfyUI (`http://127.0.0.1:8188`) + 锁定核心底模（`krea2_turbo_nvfp4.safetensors` + `qwen3vl_4b_fp8_scaled.safetensors [type=krea2]` + `qwen_image_vae.safetensors`）+ `4x-UltraSharp.pth` + `RMBG-2.0`
> **显存调度规范**：RTX 5060 8GB 严格单张顺序排队，跨 preset 与批次间隔调用 `POST /free` (`{"unload_models": true, "free_memory": true}`) 释放显存碎片。
> **最终入库规模**：**114 张商业级视觉资产**（2 张既有基准定稿 + 112 张新产定稿，含 20 背景 + 18 CG + 5 全身宣传立绘 + 50 透明差分立绘 + 21 开机/加载/轮播图），格式尺寸与像素质量 **100% 校验通过**。

---

## 一、 角色基准 Seed 锁定与质感策略

| 角色 ID | 中文名 | Preset | 锁定基准 Seed | 哭泣差分强化策略 | 入库立绘数 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `shiori` | 白鹭 栞 | `sprite_gothic_a` | `7742026` | `shiori_crying` 使用 `shiori_sad_raw.png` img2img (`denoise=0.62`, Seed `7745555`) | **12 张** (7 基础 + 5 扩展) |
| `saya` | 月咏 纱夜 | `sprite_gothic_a` | `7812026` (`cand1` 胜出) | `saya_crying` img2img (`denoise=0.62`, Seed `7815555`) | **10 张** |
| `rin` | 黑曜 凛 | `sprite_gothic_a` | `7832026` (`cand1` 胜出) | — | **10 张** |
| `rion` | 雾岛 璃音 | `sprite_gothic_a` | `7852026` (`cand1` 胜出) | `rion_crying` img2img (`denoise=0.62`, Seed `7855555`) | **9 张** |
| `kanade` | 绯樱 奏 | `sprite_gothic_a` | `7872026` (`cand1` 胜出) | `kanade_broken_crying` 基于 `kanade_worried_raw.png` img2img (`denoise=0.65`, Seed `8075555`) | **9 张** |

---

## 二、 生成统计与淘汰重画记录

- **既有保留基准**：2 张（`bg_chapel_night.png`、`shiori_neutral.png`）
- **本轮累计生成总次数**：**103 次**
- **最终确认入库新资产**：**85 张**（连同 2 张既有基准共 **87 张**）
- **淘汰/重画/修复记录（共 18 次废图淘汰，已彻底清理废弃文件）**：
  1. **阶段 A（背景）— 淘汰重画 1 次**：
     - `bg_clockwork_room.png`：初版 `9022026` 仅生成 4 枚悬钟，与五钟音律谜题不符；重写对称五拱五钟提示词并以 `9022027` 重画，精确呈现 5 枚对应色彩琉璃悬钟。
  2. **阶段 B（事件 CG）— 淘汰重画 4 次**：
     - `cg_01_glass_coffin.png`：初版 `8022026` 出现 6 名对称克隆 NPC 少女；重画 `8022027` 聚焦玻璃冰棺中的守门人与前置暗影背影。
     - `cg_04_trial_clash.png`：初版 `8052026` 多名角色发色/瞳色/服饰辨识度不足；重画 `8052027` 明确五位少女各自签名服饰与发色瞳色。
     - `cg_06_kanade_cello.png`：初版 `8072026` 琴弓悬空血线穿模且情绪偏木然 → `8072027` 与 `8072028` 修复了手部与断弦但仍未落泪 → 最终版 `8075555` 前置哭泣语义，达成泪流满面 + 断弦 + 双手五指完好。
  3. **阶段 C（45 张基础立绘）— 淘汰重画 12 次 + 局部透明孔洞修复 2 例**：
     - 4 位女主 `neutral` 候选二选一淘汰 4 张（如 `rion_cand2` 左侧双马尾环内存在未抠净白底空隙，选定干净无残留的 `cand1`）。
     - `saya` 淘汰重画 4 次：`gentle_smile` 玫瑰发饰镜像移位、`praying` 因瞳孔锚点词导致闭眼失败（移除 `eyes_base` 改为闭眼睫毛词后通过）、`crying` 初次与二次干脸无泪后改为 img2img `7815555` 出真泪。
     - `rion` 淘汰重画 3 次：`reading` 因服装锚点自带怀抱书本导致双书重叠（将书本从服装移至默认姿态解决）、`crying` 因词含 `bittersweet smile` 压制哭相（去 `smile` 并经 img2img `7855555` 出泪水）。
     - `kanade` 淘汰重画 1 次：`broken_crying` 受中性笑脸种子牵引仍带笑意，改用 `kanade_worried_raw.png` 配合 img2img `8075555` 修复为泪眼愁容；`kanade_gentle` 脸颊处 RMBG 击穿的 106px 细小孔洞已精确修复。
     - `shiori_sad` 下唇处 RMBG 击穿的 51px 细小孔洞已精确修复。
  4. **阶段 D（21 张高规格扩建）— 淘汰重画 1 次**：
     - `promo_rin.png`：初版 `7132026` 因提示词 `cat-like eyes` 误生猫耳；移除该词并显式声明 `human ears, NOT animal ears` 后以 `7132027` 重画通过。

---

## 三、 最终确认入库的 87 张视觉资产完整清单

### 3.1 哥特场景背景（`game/images/bg/*.png`，共 20 张，1920×1080 RGB PNG）
1. `game/images/bg/bg_chapel_night.png`（既有基准）
2. `game/images/bg/bg_chapel_day.png` (`9072026`)
3. `game/images/bg/bg_corridor_glass.png` (`9082026`)
4. `game/images/bg/bg_courtyard_snow.png` (`9092026`)
5. `game/images/bg/bg_clockwork_room.png` (`9022027`)
6. `game/images/bg/bg_archive_library.png` (`9032026`)
7. `game/images/bg/bg_archive_fire.png` (`9112026`)
8. `game/images/bg/bg_glass_coffin_vault.png` (`9042026`)
9. `game/images/bg/bg_roundtable_trial.png` (`9052026`)
10. `game/images/bg/bg_dorm_night.png` (`9062026`)
11. `game/images/bg/bg_belfry_top.png` (`9102026`)
12. `game/images/bg/bg_cliff_dawn.png` (`9122026`)
13. `game/images/bg/bg_stained_balcony.png` (`9132026`)
14. `game/images/bg/bg_underground_organ.png` (`9142026`)
15. `game/images/bg/bg_tea_parlor.png` (`9152026`)
16. `game/images/bg/bg_violin_atelier.png` (`9162026`)
17. `game/images/bg/bg_bell_foundry_ruin.png` (`9172026`)
18. `game/images/bg/bg_mirror_sanctum.png` (`9182026`)
19. `game/images/bg/bg_snow_harbor_pier.png` (`9192026`)
20. `game/images/bg/bg_dawn_courtyard.png` (`9202026`)

### 3.2 剧情事件 CG 与主视觉（`game/images/cg/*.png`，共 18 张，1920×1080 RGB PNG）
1. `game/images/cg/cg_title_main.png` (`8012026`)
2. `game/images/cg/cg_01_glass_coffin.png` (`8022027`)
3. `game/images/cg/cg_02_saya_prayer.png` (`8032026`)
4. `game/images/cg/cg_03_rin_clockwork.png` (`8042026`)
5. `game/images/cg/cg_04_trial_clash.png` (`8052027`)
6. `game/images/cg/cg_05_rion_flames.png` (`8062026`)
7. `game/images/cg/cg_06_kanade_cello.png` (`8075555`)
8. `game/images/cg/cg_07_true_dawn.png` (`8092026`)
9. `game/images/cg/cg_08_bad_doll.png` (`8082026`)
10. `game/images/cg/cg_09_mirror_duet.png` (`8102026`)
11. `game/images/cg/cg_10_foundry_memory.png` (`8112026`)
12. `game/images/cg/cg_11_epilogue_concert.png` (`8122026`)
13. `game/images/cg/cg_12_tea_parlor_warmth.png` (`8212026`, v2.2 温室暖灯茶会)
14. `game/images/cg/cg_13_midnight_staircase.png` (`8222026`, v2.2 午夜螺旋阶梯对峙)
15. `game/images/cg/cg_14_forbidden_score.png` (`8232026`, v2.2 烛火古书阁密探)
16. `game/images/cg/cg_15_rooftop_snow_duet.png` (`8242026`, v2.2 屋顶雪夜合奏)
17. `game/images/cg/cg_16_stained_glass_verdict.png` (`8252027`, v2.2 审诗圆桌高燃指证)
18. `game/images/cg/cg_17_shiori_moonlight_solo.png` (`8262026`, v2.2 白鹭栞主视觉旗舰插画)

### 3.3 全身宣传立绘海报（`game/images/promo/*.png`，共 5 张，1024×1536 RGB PNG）
1. `game/images/promo/promo_shiori.png` (`7112026`)
2. `game/images/promo/promo_saya.png` (`7122026`)
3. `game/images/promo/promo_rin.png` (`7132027`)
4. `game/images/promo/promo_rion.png` (`7142026`)
5. `game/images/promo/promo_kanade.png` (`7152026`)

### 3.4 五位角色透明背景表情立绘（`game/images/sprites/<id>/*.png`，共 50 张，920×1040 RGBA PNG）
- **白鹭 栞 (`shiori`, 12 张)**：`shiori_neutral`, `shiori_thinking`, `shiori_surprised`, `shiori_determined`, `shiori_sad`, `shiori_blush`, `shiori_awaken`, `shiori_smile`, `shiori_crying`, `shiori_cold_glare`, `shiori_holding_fork`, `shiori_gothic_cloak`
- **月咏 纱夜 (`saya`, 10 张)**：`saya_neutral`, `saya_gentle_smile`, `saya_praying`, `saya_surprised`, `saya_cold_glare`, `saya_sad`, `saya_crying`, `saya_blush`, `saya_guilty`, `saya_shadow`
- **黑曜 凛 (`rin`, 10 张)**：`rin_neutral`, `rin_smirk`, `rin_annoyed`, `rin_surprised`, `rin_thinking`, `rin_serious`, `rin_blush`, `rin_vulnerable`, `rin_angry`, `rin_soft_smile`
- **雾岛 璃音 (`rion`, 9 张)**：`rion_neutral`, `rion_mysterious_smile`, `rion_reading`, `rion_surprised`, `rion_fear`, `rion_crying`, `rion_weak`, `rion_blush`, `rion_resolved`
- **绯樱 奏 (`kanade`, 9 张)**：`kanade_neutral`, `kanade_bright_smile`, `kanade_playful`, `kanade_surprised`, `kanade_worried`, `kanade_angry`, `kanade_broken_crying`, `kanade_blush`, `kanade_gentle`

### 3.5 开场动画、加载过场帧与主界面戏剧姿势轮播壁纸（`game/images/intro/*.png`，共 21 张，1920×1080 RGB PNG）
1. `game/images/intro/intro_01_bell_dormant.png` (`9512026`, `bg_gothic_snow`) — 苍穹雪夜沉睡琉璃主钟近景仰视
2. `game/images/intro/intro_01b_snow_tower.png` (`9592026`, `bg_gothic_snow`) — 暴风雪午夜惊涛海崖琉璃钟楼全景俯瞰
3. `game/images/intro/intro_02_bell_crack.png` (`9522026`, `bg_gothic_dramatic`) — 同视角主钟迸裂冰蓝绯金光之裂痕
4. `game/images/intro/intro_03_shards_burst.png` (`9532026`, `bg_gothic_snow`) — 漫天棱镜碎片与五线谱金音符、暗红蔷薇爆裂飞舞
5. `game/images/intro/intro_04_tuning_fork_glow.png` (`9542026`, `bg_gothic_night`) — 纯银音叉悬浮星盘荡漾克拉尼共振声波光环
6. `game/images/intro/intro_04b_blood_rose.png` (`9602026`, `bg_gothic_night`) — 冰封黑曜石地面霜纹血红蔷薇与金音符丝线微距
7. `game/images/intro/intro_05_five_silhouettes.png` (`9552026`, `cg_gothic`) — 巨大发光玫瑰窗前五位哥特少女逆光剪影
8. `game/images/intro/intro_06_load_clockwork.png` (`9562026`, `bg_gothic_night`) — 加载过场 1：青铜天文钟齿轮、逆转指针与悬垂琉璃沙漏
9. `game/images/intro/intro_07_load_rose_glass.png` (`9572026`, `bg_gothic_night`) — 加载过场 2：暗红蔷薇荆棘缠绕哥特彩绘玫瑰窗与棱镜雪晶
10. `game/images/intro/intro_08_load_music_box.png` (`9582026`, `bg_dawn_hope`) — 加载过场 3：琉璃莲花古董八音盒与纯银音叉升腾萤火音符
11. `game/images/intro/menu_slide_00_shiori_verdict.png` (`9652027`, `cg_gothic`) — 主菜单轮播·白鹭栞「听音判罪・裂璃回响」（右侧构图·嘘声手势+垂举音叉）
12. `game/images/intro/menu_slide_01_saya.png` (`9612027`, `cg_gothic`) — 主菜单轮播·月咏纱夜「荆棘赎罪・无声圣咏」（右侧构图·轻捻绯红蔷薇回眸）
13. `game/images/intro/menu_slide_02_rin.png` (`9622027`, `cg_gothic`) — 主菜单轮播·黑曜凛「逆转钟摆・机械审律」（右侧构图·高举金怀表透过表链凝视）
14. `game/images/intro/menu_slide_03_rion.png` (`9632027`, `cg_gothic`) — 主菜单轮播·雾岛璃音「银月禁典・焚页低语」（右侧构图·怀抱古谱轻探浮空焦痕乐谱）
15. `game/images/intro/menu_slide_04_kanade.png` (`9642027`, `cg_gothic`) — 主菜单轮播·绯樱奏「赤焰断弦・宿命独奏」（右侧构图·风暴闪电下执弓拉奏大提琴）
16. `game/images/intro/intro_09_moonlit_cathedral.png` (`9712026`, `bg_gothic_snow`, v2.2 OP) — 雪夜满月仰拍哥特琉璃大教堂全景
17. `game/images/intro/intro_10_shiori_hand_bell.png` (`9722026`, `cg_gothic`, v2.2 OP) — 白鹭栞黑丝蕾丝手套纤手伸向悬浮琉璃古钟
18. `game/images/intro/intro_11_shiori_eye_prism.png` (`9732026`, `cg_gothic`, v2.2 OP) — 白鹭栞紫罗兰冰青眼眸倒映琉璃蔷薇与音符特写
19. `game/images/intro/intro_12_five_girls_circle.png` (`9742026`, `cg_gothic`, v2.2 OP) — 巨大月光玫瑰窗大殿内五位少女集结广角
20. `game/images/intro/intro_13_glass_petals_sky.png` (`9752026`, `bg_gothic_snow`, v2.2 OP) — 透明琉璃蔷薇花瓣化作金色音符星河螺旋升空
21. `game/images/intro/intro_14_dawn_belfry_open.png` (`9762026`, `bg_dawn_hope`, v2.2 OP) — 金青破晓晨光穿透琉璃钟塔洒满大厅

---

## 四、 质检拼图预览路径（`raw_renders/`）
- 背景拼图：`raw_renders/qa_bg_sheet.jpg`、`raw_renders/qa_bg_extra_sheet.jpg`
- CG 拼图：`raw_renders/qa_cg_sheet.jpg`、`raw_renders/qa_cg_extra_sheet.jpg`、`raw_renders/qa_v22_cg_sheet.jpg`
- 宣传全身立绘拼图：`raw_renders/qa_promo_sheet.jpg`
- 开场/加载动画与主菜单轮播拼图：`raw_renders/qa_intro_sheet.jpg`、`raw_renders/qa_intro_all_sheet.jpg`、`raw_renders/qa_menu_slides_sheet.jpg`、`raw_renders/qa_v22_intro_sheet.jpg`
- 角色透明棋盘格拼图：`raw_renders/qa_sprite_shiori.jpg`、`raw_renders/qa_shiori_extra_sheet.jpg`、`raw_renders/qa_sprite_saya.jpg`、`raw_renders/qa_sprite_rin.jpg`、`raw_renders/qa_sprite_rion.jpg`、`raw_renders/qa_sprite_kanade.jpg`
