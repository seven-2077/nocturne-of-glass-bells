# 开发历程与工程迭代日志 · DEVLOG

记录《琉璃钟楼的终夜审诗（Nocturne of Glass Bells）》从早期可玩版本到 **v2.6.0 全语音旗舰终版** 的完整开发过程、核心决策、踩坑修复与多智能体协同管线沉淀。

---

## 版本演进总览

| 版本 | 里程碑定位 | 核心交付与突破 |
| --- | --- | --- |
| **v2.1** | 基础可玩版 | 完整多周目剧本、审诗推理系统、基础立绘/背景与初版移动端适配 |
| **v2.2** | 视听与移动端全面精修 | 12 首 Flow Music 商用原声、12 张新增 Krea2 美术（共 114 张）、修复移动端对话框溢出、重做丝带快捷栏与 10 幕双层交叉淡入 OP |
| **v2.3-preview** | 原创声优体系上线 | 在 RTX 5060 8GB 本地搭建 **VoiceForge Studio**（`Qwen3-TTS-1.7B` + `IndexTTS-2.5`），原创设计 7 名角色中/日双语声线并上线首批 99 句试听包 |
| **v2.4** | 大规模配音与音乐室大扩容 | 推进至 379/408 句配音；重制 14 套温暖 UI 音效；Flow Music 扩充至 **28 首**原声（含 5 女主专属印象曲与四季扩展曲） |
| **v2.5** | 100% 全角色配音 & 彻底去阴间化 | 全剧 **408 / 408** 句配音首次合龙；彻底定位并根除序幕刺耳棱镜声与鬼啸风声；全部 14 套 UI 音效改用干爽物理瞬态，7 套法庭音效改用高燃巴洛克设计；加入 Android `shortEdges` 全面屏优化 |
| **v2.6.0（旗舰终版）** | 视觉门面重塑 + 全语音统一高表现力 | 原生 **MOSS 模型 + JSON 控位**五主角开机海报；**Nano Banana Pro「月光绘本风」**白鹭栞看板娘图标；绯樱奏重选 **Take 5 阳光声线**并全量重配早期 131 条老参数台词；新增 `cg_18`～`cg_27`（主页轮播扩至 12 张、事件 CG 扩至 27 张）；实装角色对话 vs 旁白双层字体色差区分；产出 Q 版/本体表情包与官方插画集 |

---

## 核心技术与工程复盘

### 1. 本地原创声优工坊（VoiceForge Studio，零第三方人声克隆）
* **硬件约束**：RTX 5060 Laptop 8GB VRAM（Blackwell `sm_120`, CUDA 12.8）。
* **三段式原创声优管线**：
  1. **Stage 1 纯文本捏声（`Qwen3-TTS-12Hz-1.7B-VoiceDesign`）**：完全基于自然语言年龄/音色/气质提示词原创生成 7 位角色声线，规避任何版权风险。针对绯樱奏早期音色偏尖问题，历经两轮 5 版试听，最终甄选 **Take 5（18 岁灵动治愈朝气）** 锁定为正式母版，并将 Take 1 / Take 3 归档为通用储备声线。
  2. **Stage 2 音色锁定与活人感演绎（`IndexTTS-2.5`）**：开启 `Low-VRAM` `bf16` 模式并按说话人分组缓存声纹条件；修复 PyTorch 2.11 `torchaudio.save` 依赖缺失问题（改用 `soundfile` 直写 16-bit PCM）。
  3. **Stage 3 棚录母带精修（FFmpeg 4 核子进程池）**：80Hz 高通去闷 + 220Hz 温暖胸腔 + 3.2kHz 贴麦空气感 + 6.8kHz 去齿音 + 2.2:1 人声压缩 + `-16 LUFS` 响度统一，拆分为 4 核 CPU 并行子进程池，GPU 推理零阻塞等待。
* **解决“人机感 / 急切感不足”的关键升级**：
  * 新增 `urgent_rush` 急促催迫情绪档位（`emo_alpha: 0.84`, `interval_silence: 110ms`），优先识别单感叹号与急切关键词；
  * 实现 `humanize_tts_prosody()` 在 `tts_text` 句内自动注入语气词、长定语与转折气口停顿（同时保证屏幕显示 `raw_text` 一字不变），全剧本生僻字 `栞` 统一标注 `<栞|KAN1>`。

### 2. 音频“去阴间化”与 28 首 Flow Music 原声制作
* 通过 Playwright 自动化管线批量生成 **28 首**纯器乐无损 WAV，按 `60s` 序幕 / `115–145s` 循环长度做无缝淡入淡出与 `-14 LUFS` 母带化，并全部收录至 `screen music_room_screen`。
* 定位并根除了早期纯正弦波高频蜂鸣导致的“阴间感”：移除 `script.rpy:46` 误触发的刺耳棱镜声，将全部 14 套 UI 音效重制为 `<45ms` 干爽物理瞬态（胡桃木按键/软垫微触/Karplus-Strong 卡林巴），并将 7 套法庭音效升级为巴洛克管弦/铜管/实木法槌质感。

### 3. 多模型协同视觉管线（Krea2 + MOSS + Nano Banana Pro）
* **Krea2 锁模体系**：严格锁定 `krea2_turbo_nvfp4 + qwen3vl_4b_fp8_scaled + qwen_image_vae + 4x-UltraSharp`，累计产出立绘、场景、27 张高光 CG、10 张周边表情包（含 RMBG-2.0 透明抠图）与 5 张艺术插画集。
* **原生 MOSS 结构化 JSON 控位**：利用本地 `moss_image_sft_int8_convrot.safetensors + qwen3.5_9b + flux2-vae + MOSS-4步加速LoRA`，通过 `abs_centralized yxyx` JSON 坐标精准锁定五位主角站位、角度与景深，绘出海报级 `android-presplash.jpg`。
* **Google Flow `Nano Banana Pro` 看板娘图标**：绑定白鹭栞原立绘，采用“月光绘本风”去 AI 塑料感提示词产出 2K 满幅手绘图标，针对 Android 自适应图标 66% 安全区做无缝边缘羽化。

### 4. Ren'Py 8.5.3 移动端与体验关键修复
* **对话框溢出修复**：为 `screen say` 的 `text what` / `text who` 显式绑定 `say_dialogue` / `say_label` 样式并自适应缩放 `textbox_bg.png`。
* **角色对话 vs 旁白双层排版**：移除 `screens.rpy` 中强制覆盖文字颜色的硬编码，实现角色暖白正体 + 7 色名牌 vs 旁白月光银蓝文艺衬线体的清晰分层。
* **不可跳过 OP 与加载仪式**：在 `intro_and_loading.rpy` 中通过 `modal True` + 全屏静默点击拦截 + 临时禁用 `config.allow_skipping`，确保开机 OP 与进游戏仪式不被误触跳过。
* **Android 挖孔全面屏优化**：在 `options.rpy` 加入运行时 `jnius` 挂钩启用 `LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES`，并将 `config.gl_clear_color` 设为 `#0B0E17`。
* **中文路径 RAPT 打包方案**：构建前自动同步至纯 ASCII 临时目录并使用便携版 JDK 21 + 纯 ASCII `local.properties`，确保每次发行版均通过官方 `compile=0`、`lint=0` 与 `jarsigner -verify EXIT=0`。
