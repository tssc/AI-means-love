# AI-means-love ❤️

![AI-means-love](../../assets/banner.svg)

[![Validate](https://github.com/tssc/AI-means-love/actions/workflows/validate.yml/badge.svg)](https://github.com/tssc/AI-means-love/actions/workflows/validate.yml)

[EN](../../README.md) · **ZH-CN** · [ZH-TW](../zh-TW/README.md) · [JA](../ja/README.md) · [KO](../ko/README.md) · [ES](../es/README.md) · [FR](../fr/README.md) · [DE](../de/README.md) · [PT](../pt-BR/README.md) · [RU](../ru/README.md)

> **我们的根基：Stay hungry. Stay foolish.** · *Simplicity is the ultimate sophistication.（至繁归于至简）* — Steve Jobs


> **AI，就是「爱」。**
> AI 的发音是「爱」——我们相信，记录人工智能的每一步进步，最终是为了记录人类如何用智能去帮助人、治愈人、连接人。

一个持续更新的 **AI 发展史公开档案**：先系统回填从 1950 年图灵测试至今的关键节点，此后 **每日更新一条** 经核查的 AI 进展。不追热点、不编故事，只做一件有意义的事——把世界进步的样子，一天一天记下来。

## 🌳 AI 族谱

![AI 族谱](../../assets/family-tree.svg)

一棵主干、五个家族——每个模型都有祖先。主干从 1950 年图灵测试长到 AlphaGo；红色的大节点是 **2017 年的 Transformer**，今天活着的模型几乎都是从这场大爆炸里分出来的。五个家族：**GPT · 开源 · 中国 · 创作 · 智能体与科学**。

▶ [看 21 秒漫游视频](../../assets/family-tree-tour.mp4) · [读五个家族的故事 →](FAMILY.md)

## 🎨 Logo 进化史

| 标志 | 过去 → 现在 | 一句话故事 |
|---|---|---|
| OpenAI | 文字 → 结 → 2025 重画的 blossom | 一个数学的结，被重画得更像人 |
| Google DeepMind | 两个实验室 → 一颗火花 | 同一屋檐下的对手，合并成一颗火花 |
| Claude（Anthropic） | 温暖的星芒 | 给安全研究一张人的脸 |
| Meta AI | 蓝紫渐变圆环 | AI 是环绕你已有对话的一圈光 |
| DeepSeek | 深海蓝鲸 | 庞大、安静、来自深海，浮出水面时带着开放权重 |
| Mistral | 像素条纹 | 一半是旗帜，一半是游戏精灵，名字来自法国寒风 |

[读完整的 Logo 故事 →](LOGOS.md)

## 🔐 专题外传：加密资产大劫案史

主时间线只记 AI。这间偏房单独收安全史——也是时间线里那些 AI 网络安全条目的背景：2026 年币安 63 亿美元被盗（史上最大加密盗窃）与此前的八起大案——Bybit、Poly Network、Ronin、Coincheck、Mt. Gox 等。

[读专题页 →](HEISTS.md)

## 这个项目做什么

1. **一部可核查的 AI 编年史** —— `TIMELINE.md`
   每个节点包含：日期、事件、发生了什么、**为什么重要 / 它带来的善**、来源。日期精确到日（能核实到日的），不确定的只写到月，绝不编造。
2. **一份结构化数据** —— `data/events.json`
   同一份历史以机器可读格式保存，未来可以直接生成网页时间轴、图表、视频脚本和每日推送。
3. **每日一记** —— `daily/YYYY-MM-DD.md`
   每天只选当天最值得被历史记住的 **1 条**（宁缺毋滥；没有够格的事件，就如实写「今日无收录」并说明原因）。

## 收录标准（什么才配进史册）

✅ 收录：重要模型/产品正式发布、里程碑论文、重大开源、科学发现（医疗、蛋白质、无障碍等）、影响广泛的政策与治理事件
❌ 不收：未证实的传闻、纯营销稿、单日股价波动、无来源的「据悉」类消息

每条收录必须满足：**官方来源优先 + 至少一个独立来源交叉核对**。详见 `docs/DAILY_UPDATE.md`。

## 使用这份数据

- **浏览**——可搜索的网页时间轴：**https://tssc.github.io/AI-means-love/**（搜索、时代/年份筛选、中英切换）。
- **查询**——零依赖命令行工具：

  ```bash
  git clone https://github.com/tssc/AI-means-love.git
  cd AI-means-love
  python3 tools/aiml.py stats
  python3 tools/aiml.py search Transformer
  python3 tools/aiml.py list --year 2026
  python3 tools/aiml.py export --format csv --out events.csv
  ```

- **在其上构建**——`data/events.json` 是规范数据集，格式契约见 `data/events.schema.json`；每次推送都由 `scripts/validate.py`（结构、计数、五语一致性、日期序）与 pytest 测试在 CI 中自动校验。
- **复用**——这是一份开放数据集：图表、视频、推送、研究都欢迎使用。复用时请保留来源说明（`source_status`），让核查记录随数据一起走。

## 项目结构

```
AI-means-love/
├── README.md / TIMELINE.md   # 英文主版（默认，canonical source）
├── index.html                  # 可搜索网页时间轴（GitHub Pages）
├── i18n/<语言>/               # 各语言 README + TIMELINE 镜像
├── data/
│   ├── events.json        # 结构化事件数据（与 TIMELINE 同步）
│   └── events.schema.json # 数据格式契约（JSON Schema）
├── tools/aiml.py           # 命令行工具：list · search · show · stats · export
├── scripts/validate.py     # 数据校验（CI 自动运行）
├── tests/                  # pytest 测试
├── daily/                  # 每日一记
└── docs/
    ├── DAILY_UPDATE.md  # 每日更新机制、模板与核查规则
    └── I18N.md          # 多语言规范与同步状态
```

多语言：共 10 种语言，英文为源语言。英文、简中、繁中、日语、韩语的时间线已全译（111 节点）；西班牙语、法语、德语、葡萄牙语、俄语的 README 已全译，时间线翻译进行中（暂看英文主版）。同步规则见 `docs/I18N.md`，欢迎翻译 PR。

## 名字的意义

- **AI** 谐音 **爱**：技术向善，不是口号，是每条记录的最后一栏——「它如何让人的生活更好」。
- 这也是本项目与维基百科式时间线的区别：不只记「发生了什么」，也记「这对普通人意味着什么」。

## 参与方式

发现日期错误、遗漏的重要节点、或有更好的来源，欢迎提 Issue / PR：附上日期、出处链接和一句话说明即可。完整的核查规则与数据格式见 [CONTRIBUTING.md](../../CONTRIBUTING.md)，项目变更记录见 [CHANGELOG.md](../../CHANGELOG.md)。

## 许可证

内容与数据（时间线、条目、数据集、文档与图片）采用 [CC BY 4.0](../../LICENSE-CONTENT.md)（署名即可自由使用）；代码（工具、脚本、测试与网页）采用 [MIT](../../LICENSE)。

## 我们推荐的 GitHub 项目

六个和本编年史气质相通的项目——开放、慷慨、对普通人真的有用。星标为 2026 年 10 月数据。

- **[codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)** ★556k — 从零复刻你喜欢的技术来真正理解它——最「求知若饥」的学法。
- **[freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp)** ★457k — 面向全世界的免费编程教育，已帮助 10 万+ 人拿到第一份开发工作。
- **[EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books)** ★400k — 40 多种语言的免费编程书单——知识被分享，而不是被围墙锁住。
- **[ollama/ollama](https://github.com/ollama/ollama)** ★184k — 在自己的电脑上跑 DeepSeek、Qwen、Gemma 等开源模型：AI 属于每个人，隐私留在自己手里。
- **[huggingface/transformers](https://github.com/huggingface/transformers)** ★168k — 现代 AI 的开源中枢：100 万+ 模型权重开放共享，前沿不再被锁在墙内。
- **[openai/whisper](https://github.com/openai/whisper)** ★111k — 开源语音识别：字幕、转写与无障碍——让每个人都能「读」到声音。

*不定期轮换——有值得上榜的项目？欢迎在 Issue 里推荐。*

## 状态

- [x] 历史回填 v1：1950–2026，共 79 个节点（2026-10-26）
- [x] 推送至 GitHub 仓库并公开（2026-10-26，https://github.com/tssc/AI-means-love）
- [x] 多语言：10 种语言，英文为默认源语言（2026-10-26）
- [x] 每日更新机制常态化（每日 21:00 双来源核查后提交）
- [x] v1.0.0：开放数据集 + 命令行工具 + CI 校验 + 可搜索网页时间轴（2026-12-18）
- [ ] 未来：每日一记同步改编为短视频 / 图文

---
*Maintained daily. Because the world is progressing — 世界在进步。*
