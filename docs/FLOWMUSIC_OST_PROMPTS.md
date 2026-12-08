# 《琉璃钟楼的终夜审诗》Flow Music 原声 OST 定制提示词与一键导入指南

> 本作品全部 8 首核心 BGM 均已内置程序化无缝循环版本（位于 `game/audio/bgm/`），确保开箱即玩。
> 若希望升级为 **Google Flow Music** 生成的电影级真实管弦/钢琴/哥特歌剧原声，可直接将以下 8 段专业 Producer 提示词逐条发给 Flow Music（均设计为 **纯音乐 Instrumental**，适合视觉小说循环），将下载的 `.mp3` / `.wav` 按对应文件名放入 `raw_bgm_import/`，再运行 `python tools/import_flowmusic_bgm.py` 即可自动完成响度归一化（-14 LUFS）、淡入淡出无缝化与高质量 OGG 转码替换！

---

## 8 首专属 Flow Music Producer 提示词（直接复制使用）

### 1. `bgm_title` — 终夜序曲 · 琉璃钟楼之夜（主菜单 & 标题主题）
```text
Instrumental only, no vocals. Gothic anime visual novel title theme, D minor, 72 BPM. Starts with delicate crystal glass celesta and music box arpeggios evoking falling snow, then expands with grand melancholic cathedral pipe organ sustained chords, solo felt piano melody, and distant shimmering chime harmonics. Ethereal, tragic yet luminous, mysterious academy atmosphere, clean studio hall reverb, seamless loopable ending.
```

### 2. `bgm_daily_snow` — 落雪回廊 · 寂静白昼（雪雾日常 & 温室茶会）
```text
Instrumental only, no vocals. Gentle Japanese visual novel winter slice-of-life BGM, F major shifting softly to D minor, 80 BPM. Warm intimate felt piano with delicate waltz-like accompaniment, soft plucked harp, subtle warm string quartet pads, occasional faint crystalline wind chime accents. Peaceful, bittersweet nostalgic warmth inside a snowbound gothic conservatory, cozy tea parlor mood, uncluttered mix suitable for reading dialogue.
```

### 3. `bgm_mystery_corridor` — 共鸣长廊 · 裂痕回响（悬疑探索 & 暗流）
```text
Instrumental only, no vocals. Atmospheric gothic mystery anime soundtrack, C minor, 76 BPM. Low brooding cello ostinato, sparse echoing high-register piano notes, subtle glass harmonica drones, faint metallic clock pendulum ticks in the background. Unsettling elegance, cold stained-glass corridor at midnight, quiet psychological tension without harsh jumpscares, clean dialogue-friendly midrange.
```

### 4. `bgm_investigation` — 音骸搜证 · 钟摆推理（自由点触探索）
```text
Instrumental only, no vocals. Clever gothic detective visual novel investigation theme, A minor, 102 BPM. Crisp pizzicato strings and harpsichord rhythmic drive, steady antique pocket-watch ticking percussion, poised analytical piano motif, light cello bassline. Stylish, inquisitive, refined Victorian-anime mystery vibe, keeps momentum engaging while staying unobtrusive behind text.
```

### 5. `bgm_trial_debate` — 审诗圆桌 · 第十三声审判（审诗圆桌多轮质证）
```text
Instrumental only, no vocals. High-stakes anime courtroom debate and gothic witch trial battle theme, E minor, 134 BPM. Urgent baroque pipe organ counterpoint, driving staccato string ensemble sixteenth-note ostinato, dramatic timpani accents, razor-sharp solo violin and piano leads trading phrases, occasional crystalline bell strikes. Intense intellectual duel, electrifying tension, relentless forward momentum.
```

### 6. `bgm_synesthesia` — 视音棱镜 · 伪音共振（视音联觉声波辨伪）
```text
Instrumental only, no vocals. Ethereal surreal anime puzzle theme, B minor, 84 BPM. Shimmering glass harmonica harmonics, slow crystalline synth pads, reversed bell resonances, delicate minimalist piano pulses, subtle sub-bass heartbeat swell. Feels like stepping inside colored soundwaves and frozen time to spot hidden lies, hypnotic and translucent.
```

### 7. `bgm_tragedy_confession` — 焚谱泣音 · 苍穹赤火（悲情自白 & 火灾回忆）
```text
Instrumental only, no vocals. Deeply emotional tragic anime visual novel confession theme, G minor, 66 BPM. Expressive weeping solo cello carrying an aching melody over slow arpeggiated grand piano chords, gradually joined by soaring sorrowful string section swells in the second half. Heartbreaking, cathartic, intimate and devastating, cinematic orchestral polish.
```

### 8. `bgm_dawn_true` — 破晓第五和弦 · 终夜之外（True End & 融雪后日谈）
```text
Instrumental only, no vocals. Hopeful transcendent anime visual novel grand finale theme, D major, 88 BPM. Opens with radiant crystalline bells and bright soaring piano motif mirroring the D minor title theme transformed into major key, blossoming into a sweeping warm orchestral string and harp climax with gentle shimmering chimes. Dawn sunlight breaking through shattered glass snow, emotional salvation and new beginnings.
```

---

## 一键导入脚本使用方式
1. 在项目根目录新建 `raw_bgm_import/` 文件夹，将下载的音频命名为 `bgm_title.mp3`（或 `.wav`）、`bgm_trial_debate.mp3` 等。
2. 运行：`python tools/import_flowmusic_bgm.py`
3. 脚本会使用本机 `ffmpeg` 自动做响度统一（-14 LUFS）并转为高音质 OGG 写入 `game/audio/bgm/`，游戏打开即自动生效！
