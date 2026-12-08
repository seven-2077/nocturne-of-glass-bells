# 《琉璃钟楼的终夜审诗》系统接口契约手册（SYSTEM_API.md · v2.0 多周目扩建版）

> **面向读者**：首席编剧子代理 / 剧情脚本编写者  
> **引擎版本**：Ren'Py 8.5.3（1920×1080 基准）  
> **核心原则**：所有资产名、角色变量名、状态变量、多周目 NG+ 机制与 `call` 接口均已在 `game/images_def.rpy` 与 `game/systems/*.rpy` 中完整实现，请严格按本手册精确拼写调用。

---

## 一、 角色变量与立绘表情差分（共 50 张）

### 1.1 角色对象（`Character`）
| 变量名 | 显示名称 | 名称色 | 说明 |
| :--- | :--- | :--- | :--- |
| `shiori` | 白鹭 栞 | `#B8E0F6` | 主角（支持 `shiori neutral "台词"` 语法） |
| `saya` | 月咏 纱夜 | `#E05A78` | 圣歌队首席 |
| `rin` | 黑曜 凛 | `#E6B86A` | 机械钟表匠 |
| `rion` | 雾岛 璃音 | `#C9A6F2` | 古谱管理员 |
| `kanade` | 绯樱 奏 | `#FF7A8A` | 大提琴首席 |
| `klein` / `astrea` | 克莱因首席 | `#D8DCE8` | 留声铜筒/回忆/手记发声 |
| `mirror_shiori` / `echo` | 镜中之栞 | `#7CE8FF` | 第零声部幻影（辨伪/回忆可用 `shiori cold_glare` / `shiori awaken`） |
| `bell_decree` | 【钟楼律令】 | `#F2D48E` | 钟楼系统判词/天平宣布 |
| `narrator` | （无名旁白） | `#EDE8DC` | 直接写 `"旁白文字"` 即可 |

### 1.2 全角色立绘表情名（50 个精确 Tag）
- **`shiori`（12 张，含新增 5 张）**：
  - 基础 7 张：`neutral`, `thinking`, `surprised`, `determined`, `sad`, `blush`, `awaken`
  - 扩充 5 张：`smile`, `crying`, `cold_glare`, `holding_fork`, `gothic_cloak`
- **`saya`（10 张）**：`neutral`, `gentle_smile`, `praying`, `surprised`, `cold_glare`, `sad`, `crying`, `blush`, `guilty`, `shadow`
- **`rin`（10 张）**：`neutral`, `smirk`, `annoyed`, `surprised`, `thinking`, `serious`, `blush`, `vulnerable`, `angry`, `soft_smile`
- **`rion`（9 张）**：`neutral`, `mysterious_smile`, `reading`, `surprised`, `fear`, `crying`, `weak`, `blush`, `resolved`
- **`kanade`（9 张）**：`neutral`, `bright_smile`, `playful`, `surprised`, `worried`, `angry`, `broken_crying`, `blush`, `gentle`

> **站位与演出 Transform（`transforms.rpy`）**：
> `pos_left`, `pos_center`, `pos_right`, `pos_far_left`, `pos_far_right`, `enter_left`, `enter_right`, `enter_center`, `exit_left`, `exit_right`, `speaking_focus`, `dimmed_idle`, `breath_idle`, `shake_hit`, `tremor_anxious`, `heartbeat_zoom`

---

## 二、 场景背景（20 张）、事件 CG（12 张）与宣传海报（5 张）

### 2.1 场景背景名（`scene bg_xxx` 或 `scene bg xxx` 均可）
- **基础主线 12 张**：
  `bg_chapel_night`, `bg_chapel_day`, `bg_corridor_glass`, `bg_courtyard_snow`, `bg_clockwork_room`, `bg_archive_library`, `bg_archive_fire`, `bg_glass_coffin_vault`, `bg_roundtable_trial`, `bg_dorm_night`, `bg_belfry_top`, `bg_cliff_dawn`
- **扩建新增 8 张（日常茶会、制琴工坊、NG+ 废墟/圣堂、后日谈港口/晨庭）**：
  - `bg_stained_balcony`（彩色琉璃观雪露台・月下海崖）
  - `bg_underground_organ`（地下巨型水压管风琴厅・共鸣水池）
  - `bg_tea_parlor`（黑蔷薇红茶沙龙・壁炉暖光）
  - `bg_violin_atelier`（旧日制琴工坊・松香与木屑）
  - `bg_bell_foundry_ruin`（旧铸钟坊废墟・十三年前焦痕炉心）
  - `bg_mirror_sanctum`（镜面回响圣堂・水银镜阵与星象穹顶）
  - `bg_snow_harbor_pier`（蚀声海崖雪港旧栈桥・断缆雾灯）
  - `bg_dawn_courtyard`（晨曦融雪修院中庭・破晓重聚）
- **纯色兜底**：`bg_black`、`white_flash`

### 2.2 事件 CG 名（12 张，`scene cg_xxx` + `$ unlock_cg("cg_xxx")`）
- **基础 9 张**：`cg_title_main`, `cg_01_glass_coffin`, `cg_02_saya_prayer`, `cg_03_rin_clockwork`, `cg_04_trial_clash`, `cg_05_rion_flames`, `cg_06_kanade_cello`, `cg_07_true_dawn`, `cg_08_bad_doll`
- **多周目扩充 3 张**：
  - `cg_09_mirror_duet`（CG09・镜面双影的二重奏）
  - `cg_10_foundry_memory`（CG10・铸钟炉火中的四岁白鹭）
  - `cg_11_epilogue_concert`（CG11・终夜之外的重逢音乐会）

### 2.3 全身宣传立绘海报（5 张，已内置鉴赏室【宣传海报】Tab）
`promo_shiori`, `promo_saya`, `promo_rin`, `promo_rion`, `promo_kanade`

### 2.4 粒子氛围层与转场
- **Overlay**：`snow_overlay`, `snow_heavy_overlay`, `gold_dust_overlay`, `shard_float_overlay`, `vignette_overlay`
- **Transition**：`flash_glass`, `flash_crimson`, `curtain_night`, `dawn_fade`, `trial_swipe`, `trial_wipe_left`, `prism_dissolve`

---

## 三、 音频常量（BGM 与 SFX）

- **BGM**：`bgm_title` (`bgm_title_nocturne`), `bgm_daily_snow` (`bgm_bond_snowlight`), `bgm_mystery_corridor` (`bgm_chapel_mystery`), `bgm_investigation` (`bgm_investigation_clockwork`), `bgm_trial_debate` (`bgm_roundtable_trial`), `bgm_synesthesia` (`bgm_synesthesia_pulse`), `bgm_tragedy_confession` (`bgm_crisis_flames` / `bgm_bad_requiem`), `bgm_dawn_true` (`bgm_true_dawn`)
- **SFX**：`sfx_bell_1`~`sfx_bell_5` (`sfx_bell_note_c4/d4/e4/g4/a4`), `sfx_clock_13` (`sfx_bell_13th_crack`, `sfx_bell_toll`), `sfx_objection` (`sfx_evidence_present`), `sfx_prism_activate` (`sfx_fork_ring`), `sfx_gavel` (`sfx_scale_drop`, `sfx_clock_tick`), `sfx_bell_wrong` (`sfx_synesthesia_glitch`), `sfx_glass_shatter`, `sfx_evidence_get`, `sfx_page_turn`, `sfx_heartbeat`, `sfx_bell_correct`, `sfx_snow_wind` (`sfx_wind_blizzard`), `sfx_fire_crackle`, `sfx_cello_snap`, `sfx_cylinder_play`

> **动态播放警告**：在自定义 `python:` 块中动态选曲务必使用 `renpy.music.play(_bgm_asset, fadein=0.8, if_changed=True)`，不要直接写 `play music _var`。

---

## 四、 状态变量与多周目（NG+）接口

### 4.1 当周目与跨周目状态变量
| 变量名 | 类型 / 范围 | 说明 |
| :--- | :--- | :--- |
| `harmony` | `0~100`（默认 `100`） | 全院共鸣度（`<= 20` 审诗失衡，`<= 0` 立即崩毁） |
| `res_saya` / `res_rin` / `res_rion` / `res_kanade` | `0~10`（默认 `0`） | 四少女羁绊共鸣值 |
| `evidence_list` | `list`（上限 15） | 已收集音骸物证 ID 列表 |
| `bell_puzzle_solved` | `bool` | 五钟解谜状态 |
| `current_loop` | `1 / 2 / 3` | 当前周目层级（1=一周目、2=二周目NG+、3=三周目） |
| `ngp_mirror_awakened` | `bool` | 是否在二周目击破 `syn_04_mirror` 唤醒镜面真相 |
| `tea_party_done` | `bool` | 是否完成二周目黑蔷薇茶会幕间 |
| `persistent.loop_tier` | `1 / 2 / 3` | 跨周目已解锁最高轮回层级 |
| `persistent.playthrough_count` | `int` | 累计通关次数 |
| `persistent.unlocked_chapters` | `list` | 已解锁可回溯章节 ID |
| `persistent.unlocked_diaries` | `list` | 已解锁里侧手记 ID |
| `persistent.unlocked_epilogues` | `list` | 已达成独立后日谈 ID |

### 4.2 剧本可调用辅助函数（`$ ...`）
```renpy
$ set_scene_meta(location="...", time_str="...", chapter_title="...")
$ add_evidence("ev_foundry_bell_core")      # 共 15 件可选 ID
$ has_evidence("ev_mirror_score")
$ add_bond("saya", 2)
$ change_harmony(-10)
$ unlock_cg("cg_09_mirror_duet")            # 共 12 张 CG
$ unlock_ending("true_ngp_beyond")          # 自动升级 persistent.loop_tier 并记录通关数
$ unlock_chapter("ngp_tea_parlor")          # 解锁乐章回溯卡片
$ unlock_diary("diary_klein")               # 解锁里侧手记（diary_klein/saya/rin/rion/kanade）
$ unlock_epilogue("saya")                   # 解锁独立后日谈（saya/rin/rion/kanade/true_plus）
$ start_loop(2)                             # 切换至第 N 周目
$ _ok, _d = check_true_end_eligible()       # 一周目 True End 判定
$ _ngp_ok, _nd = check_true_ngp_eligible()  # 二周目 True End+ 判定
```

**全 15 件音骸物证 ID**：
- 主线 12 件：`ev_broken_fork`, `ev_gold_review`, `ev_wax_score`, `ev_corridor_glass`, `ev_burned_roster`, `ev_brass_pin`, `ev_charred_chronicle`, `ev_hizakura_letter`, `ev_cello_string`, `ev_zero_manuscript`, `ev_copper_cylinder`, `ev_silver_ribbon`
- 二周目新增 3 件：`ev_foundry_bell_core`（铸钟胎芯碎片）, `ev_mirror_score`（镜面逆写绝响总谱）, `ev_outer_sea_seal`（外海七钟楼封蜡）

**全 5 大结局 ID**：
`true_ngp_beyond`（True End+）、`true_dawn`（True End）、`normal_keeper`（Normal End）、`bad_13th_crack`（Bad End A）、`bad_requiem`（Bad End B）

---

## 五、 玩法调用契约与多周目推荐 Label 路由

### 5.1 玩法调用（`call ...`）
- **自由点触搜证（7 个场景）**：
  - 主线 5 处：`inv_act1_vault`, `inv_act1_chapel`, `inv_act1_corridor`, `inv_act2_archive`, `inv_act2_clockwork`
  - NG+ 专属 2 处：`inv_ngp_foundry`（获 `ev_foundry_bell_core` & `ev_outer_sea_seal`）、`inv_ngp_mirror`（获 `ev_mirror_score`）
- **视音联觉辨伪（4 场）**：
  - 主线 3 场：`syn_01_saya`, `syn_02_rion`, `syn_03_kanade`
  - NG+ 专属第 4 场：`syn_04_mirror`（直面镜中之栞，自动置 `ngp_mirror_awakened = True` 并解锁 `cg_09_mirror_duet`）
- **审诗圆桌（2 场）**：`call run_trial("trial_act1")` / `call run_trial("trial_act3")`（返回值 `"passed"` 或 `"failed"`）
- **琉璃悬钟解谜**：`call run_bell_puzzle()`

### 5.2 乐章回溯界面（`chapter_select_screen`）对接推荐 Label 名
为配合 `chapter_select_screen` 与 `CHAPTER_REGISTRY` 无缝直达，二周目及扩写剧本请优先采用以下 Label 命名（主线已有 Label 已全匹配）：
- `label start:`（已有，序章；可通过 `if current_loop >= 2:` 分流二周目开篇回忆或直跳 `ngp_start`）
- `label ngp_start:`（可选，二周目轮回专用开篇入口，未定义时自动回落至 `start` 并保持 `current_loop == 2`）
- `label ngp_tea_parlor_start:`（二周目幕间：黑蔷薇茶会与制琴工坊）
- `label ngp_foundry_mirror_start:`（二周目核心：旧铸钟坊废墟与镜面圣堂探索 + `syn_04_mirror`）
- `label ending_true_ngp_beyond:`（二周目终章 True End+《终夜之外・外海的第七声钟鸣》）
- `label epilogue_hub:`（四少女独立后日谈合集入口）
- **界面接入**：主菜单/导航按钮只需调用 `ShowMenu("chapter_select_screen")` 即可打开乐章回溯与 NG+ 控制中心；`gallery_screen` 已包含【事件 CG (12)】【宣传海报 (5)】【音乐室 (8)】【结局墙 (5)】【里侧手记 (5)】五大鉴赏区。
