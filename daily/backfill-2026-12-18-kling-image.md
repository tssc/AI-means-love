# 2026-11-17 · 快手发布 Kling Image 4.0：原生 8K、单图 2000 字，图像模型第一次把印刷级分辨率做成标配

> 状态：回填条目，Han 2026-12-18 点选并批准，2026-12-18 提交（时间线第 80 条）。
>
> 备稿说明：① 线索更正：起草线索原记「全部数字为快手口径、无基准与定价」，经核查不成立——官方 API 定价已发布，Artificial Analysis 榜单分数存在（测的是 11 月 15 日上榜的预览版）；本稿据实写入并注明口径。② 日期：官方新闻稿与博客均于 2026 年 11 月 17 日发出，Kling AI 于当日 15:04 UTC（北京时间 23:04）在 X 宣布，事件日记 2026-11-17；全体用户开放的日期口径有「发布即开放」与「11 月 18 日开放」两说，稿中注明。③ 配图：Kling 官方博客样图为预签名 CDN 链接，可能失效；本稿改用 IT之家刊载的官方介绍图，外链见文首图注。

![Kling Image 4.0 官方介绍图（图：快手可灵，经 IT之家刊载）](https://img.ithome.com/newsuploadfiles/2026/11/31683a0e-05b3-4ff4-af8a-f5311dc7d69f.png)

- **日期**：2026-11-17（北京时间晚间宣布，23:04；新闻稿与博客同日发出）
- **类别**：发布
- **主角**：快手可灵 AI（Kling AI）

## 发生了什么

2026 年 11 月 17 日晚（北京时间），快手可灵 AI 发布静态图像模型 Kling Image 4.0：Media OutReach 新闻稿《Kling AI Launches Kling Image 4.0 with Photographic Realism and Native 8K Generation》与官方博客《Meet Kling Image 4.0》同日发出（博客发布时间戳 07:48 UTC，Kling AI 于 15:04 UTC、北京时间 23:04 在 X 宣布），Creative Studio、开发者 API 与 fal 同日上线。全体用户开放的时间口径有两说：官方博客称已向全部用户开放，第三方指南称 11 月 18 日对全体用户开放并发布用户指南。须区分：这是静态图像模型，与视频模型 Kling 4.0（10 月 15 日完整版）是两条产品线。

三项核心升级（官方口径）：① 真实感与原生 8K——单图与组图原生输出 2K/4K/8K（默认 2K），长图仅 1K/2K；快手称其为业界首个原生 8K 图像生成（新闻稿原文「for the first time in the industry」），即直接生成 8K 而非放大。② 文字表现——单图内最多生成 2000 字，70+ 预设商用字体，支持简体中文、繁体中文、英文、日文、韩文、西班牙语、葡萄牙语 7 种语言，可上传参考图引导字形与风格；文本输入上限 15000 tokens。③ 连贯组图与长图——一次描述最多生成 10 张风格连贯的系列图（原生 Agentic 能力辅助规划），支持电商详情页与网页设计长图。另有 110+ 预设影调风格、可上传参考图提取色彩与光影风格，最多 10 张参考图。架构为「原生统一理解与生成架构」，视觉理解与图像生成在同一自回归框架内（厂商描述，无更多架构细节公开）；输出嵌 C2PA 来源凭证（第三方实测记录）。模型闭源：无权重、无参数量、无技术报告。

定价（官方 API，积分口径，11 月 17 日起）：单图与组图 2K 每张 16 积分、4K 24 积分、8K 40 积分，参考图与参考元素各 0.8 积分（新开始收费，此前免费）；按资源包折算约 0.063/0.094/0.157 美元每张（第三方换算，与 Artificial Analysis 榜单价 63 美元/千张、66 美元/千张一致）。另有轻量档 Kling Image 4.0 Flash（API）。

独立榜单：Artificial Analysis 图像榜上，Kling Image 4.0 Preview 于 11 月 15 日（或更早）已上榜——即正式发布前两天。ModelBrief 于 11 月 20 日 23:58 UTC 直读榜单：文生图第 7（1181±12，5,635 票）、图像编辑第 6（1183±13，5,678 票）；12 月 5 日读数为文生图第 9（1179±12）、编辑第 6（1184±13），票数累积下读数漂移，两榜均为中文模型最高、较前代提升 253 与 230 Elo。新闻稿原文亦称预览版「在文生图与图像编辑两榜均保持领先」——与榜单实际名次（第 6 至 9 名）有出入，以榜单为准。AA 在固定 2K 方图上打分，不测 8K；LMArena 截至 12 月 14 日未收录该模型。

独立实测：PhotoWorkout 于 11 月 17 至 19 日实测，8K 请求回传 9984×6656（66MP）真实尺寸（foxlab、SpicyAPI、OmniArt、Siray 亦有独立测量）；约 450 字海报近乎逐字正确、约 1400 字高密度海报仅 3 处小错；但 100% 放大下细节偏油画感、非相机级锐度，密集文字输给 GPT Image 2.6，组图相机外形有漂移。画质未做盲测对比。

## 为什么值得被历史记住

图像模型的分辨率竞赛长期停在 1K 至 4K，8K 靠放大补。Kling Image 4.0 第一次把「原生 8K」写成量产模型的标配规格并同日开放 API——出图尺寸经五路独立测量属实（9984×6656），印刷、大屏与后期裁切第一次不必先过超分这一关。单图 2000 字加 70+ 商用字体、连贯组图与整页长图，则把图像模型从「画一张图」推向「交付一整页成品」：海报、电商详情页、网页整页。

第二层意义在发布形态：预览版先上独立榜单，正式版发布同日三路可用（Creative Studio、API、fal），榜单分数与定价都摆在明面上可查可算。与本时间线 12 月 8 日 HappyWan 把视频拉到 45 秒同理，中国生成模型这一代的竞争点从「能不能生成」转向「生成物能不能直接交付使用」——分辨率、字数、整页交付，都是交付规格而非演示效果。

## 它带来的善

对设计师、电商与小商家，善在省掉中间环节：8K 原生出图省掉超分环节，裁切与大屏展示有真细节可用；2000 字排版与整页长图让海报、详情页这类高频商用图从「生成后大改」变成「生成即可用」；按张明码标价（2K 约 0.063 美元）使成本可预期，小商家不必先买工作站或雇设计师才能做印刷级物料。输出嵌 C2PA 来源凭证，有助于生成内容的来源追溯。

## 限定（已在稿中注明）

- 「业界首个原生 8K」「原生」均为快手口径：出图尺寸（9984×6656）经独立测量属实，但「直接生成而非放大」的内部实现无从外部验证，竞品能否以放大达到同等观感亦无盲测对比；100% 放大下细节偏油画感、非相机级锐度（PhotoWorkout）。
- Artificial Analysis 分数测的是 11 月 15 日上榜的预览版而非正式版，且只测固定 2K 方图、不测 8K；两次读数（11 月 20 日文生图第 7、1181 分；12 月 5 日第 9、1179 分）随票数漂移，引用须注明读数日期。新闻稿称预览版「保持领先」，与榜单实际名次有出入，以榜单为准。
- 模型闭源：无参数量、无技术报告、无权重；2000 字、15000 tokens、70+ 字体等规格为官方口径，独立实测覆盖 450 至 1400 字海报，未测满 2000 字上限。美元单价为第三方按积分包换算，非快手美元标价。
- 全体用户开放日期口径有两说（官方博客称发布即开放，第三方指南称 11 月 18 日开放），本稿以发布日 11 月 17 日为事件日。

## 来源

- 官方：Media OutReach 新闻稿，2026 年 11 月 17 日（三项升级、15000 tokens、预览版榜单表述）：https://www.media-outreach.com/news/china/2026/11/17/502070/kling-ai-launches-kling-image-4-0-with-photographic-realism-and-native-8k-generation/
- 官方：Kling AI 博客《Meet Kling Image 4.0》，2026 年 11 月 17 日（原生 8K、2000 字、70+ 字体、7 种语言、组图与长图）：https://kling.ai/blog/kling-image-4-stunningly-realistic-sharp-precise
- 独立报道：IT之家，2026 年 11 月 17 日深夜首报（上线与 API 开放确认、三项升级、原生 Agentic 规划）：https://www.ithome.com/1/028/563.htm?from=tokendh.com
- 独立报道：ModelBrief 发布综述，2026 年 11 月 17 日（事实核查 11 月 21 日；AA 榜单 11 月 20 日直读：文生图第 7、1181±12，编辑第 6、1183±13）：https://modelbrief.app/kling-image-4-0/articles/kling-image-4-0-launch-overview/
- 独立报道：ModelBrief 专题页（API 定价积分与美元换算、PhotoWorkout 实测汇总、12 月 5 日 AA 读数：文生图第 9、1179 分，编辑第 6、1184 分）：https://modelbrief.app/zh/kling-image-4-0/

---

## English version (canonical)

# 2026-11-17 · Kuaishou launches Kling Image 4.0: native 8K and 2,000 characters per image bring print-grade resolution to image models

- **Date**: 2026-11-17 (announced late evening Beijing time, 23:04; press release and blog issued the same day)
- **Category**: Launch
- **Protagonist**: Kuaishou Kling AI

## What happened

On the evening of November 17, 2026 (Beijing time), Kuaishou's Kling AI launched Kling Image 4.0, a still-image model: a Media OutReach press release, "Kling AI Launches Kling Image 4.0 with Photographic Realism and Native 8K Generation", and the official blog post "Meet Kling Image 4.0" appeared the same day (blog timestamp 07:48 UTC; Kling AI announced on X at 15:04 UTC, 23:04 Beijing time), with Creative Studio, the developer API and fal going live alongside. Accounts differ on general availability: the official blog says the model is open to all users, while a third-party guide dates full rollout and the user guide to November 18. It is a still-image model, a separate line from the video model Kling 4.0 (full version October 15).

Three core upgrades (vendor figures): (1) realism and native 8K — single images and image sets output natively at 2K/4K/8K (2K by default), long-form images at 1K/2K only; Kuaishou calls it the industry's first native-8K image generation (the release's words, "for the first time in the industry"), meaning 8K generated directly rather than upscaled. (2) Text rendering — up to 2,000 characters within one image, over 70 preset commercial fonts, seven languages (Simplified Chinese, Traditional Chinese, English, Japanese, Korean, Spanish, Portuguese), reference images to guide glyphs and style, and a 15,000-token input limit. (3) Coherent sets and long-form images — up to 10 stylistically coherent images from one description, planned with native agentic capability, plus long-form output for e-commerce detail pages and web design. There are also over 110 preset tone styles, reference-image extraction of colour and lighting style, and up to 10 reference images. The architecture is described as a natively unified understanding-and-generation framework with visual understanding and image generation in one autoregressive framework (vendor description; no further architectural detail published), and outputs embed C2PA provenance credentials (recorded in third-party testing). The model is closed: no weights, no parameter count, no technical report.

Pricing (official API, in credits, from November 17): 16 credits per 2K image, 24 per 4K, 40 per 8K for single images and sets, with reference images and reference elements at 0.8 credits each (newly charged, previously free); converted at resource-pack rates this is about $0.063/$0.094/$0.157 per image (third-party conversion, consistent with Artificial Analysis's listed $63 and $66 per 1,000). A lighter Kling Image 4.0 Flash tier is offered on the API.

Independent leaderboards: on the Artificial Analysis image boards, Kling Image 4.0 Preview was already listed by November 15 — two days before the formal launch. ModelBrief read the boards directly at 23:58 UTC on November 20: seventh in text-to-image (1181±12, 5,635 votes) and sixth in image editing (1183±13, 5,678 votes); by December 5 the readings were ninth in text-to-image (1179±12) and sixth in editing (1184±13), drifting as votes accumulated, the highest-ranked Chinese model on both boards and up 253 and 230 Elo over its predecessor. The press release says the preview "maintained its lead" on both boards — at odds with the actual ranks of sixth to ninth; this entry follows the boards. Artificial Analysis scores at a fixed 2K square and does not test 8K; LMArena had not listed the model as of December 14.

Independent testing: PhotoWorkout's tests of November 17–19 confirmed 8K requests returning a true 9984×6656 (66MP) file (foxlab, SpicyAPI, OmniArt and Siray measured the same); a poster of about 450 characters was near-perfect and a dense poster of about 1,400 characters had only three small errors; but at 100% zoom detail looks painterly rather than camera-sharp, dense text loses to GPT Image 2.6, and camera shapes drift within sets. No blind quality comparison was run.

## Why it deserves to be remembered

Image models competed for years at 1K to 4K, with 8K reached by upscaling. Kling Image 4.0 is the first to write native 8K into a production model's standard specification and open an API the same day — the output size independently verified five ways at 9984×6656 — so print, large screens and post-cropping no longer have to pass through an upscaler first. Two thousand characters per image with over 70 commercial fonts, coherent sets and whole-page long-form output move the image model from drawing a picture to delivering a finished page: posters, e-commerce detail pages, web pages.

The second layer of significance is the launch form: a preview on independent leaderboards first, then three routes live on launch day (Creative Studio, API, fal), with scores and prices published where anyone can check them. Like HappyWan stretching video to 45 seconds on December 8 in this chronicle, this generation of Chinese generative models competes not on whether it can generate, but on whether the output can be delivered as-is — resolution, character counts and whole-page output are delivery specifications, not demo effects.

## The good it brings

For designers, e-commerce sellers and small businesses, the good is the removal of intermediate steps: native 8K output skips the upscaler, so cropping and large-screen display have real detail to work with; 2,000-character typesetting and whole-page long-form images turn posters and detail pages from generate-then-rework into generate-and-use; per-image pricing (about $0.063 at 2K) makes costs predictable, so a small merchant need not buy a workstation or hire a designer before producing print-grade material. C2PA provenance credentials embedded in outputs help trace generated content back to its source.

## Limits (stated in the record)

- "First native 8K in the industry" and "native" are Kuaishou's claims: the output size (9984×6656) is independently verified, but whether the image is generated directly rather than upscaled cannot be verified from outside, and no blind comparison tests whether rivals' upscaling matches its look; at 100% zoom the detail is painterly rather than camera-sharp (PhotoWorkout).
- The Artificial Analysis scores measure the preview listed on November 15, not the release version, and only at a fixed 2K square, never at 8K; the two readings (November 20: seventh, 1181; December 5: ninth, 1179) drift with vote counts and must be cited with their dates. The press release's "maintained its lead" conflicts with the actual ranks; this entry follows the boards.
- The model is closed: no parameter count, technical report or weights. Specifications such as 2,000 characters, 15,000 tokens and 70-plus fonts are vendor figures; independent testing covered posters of 450 to 1,400 characters, not the full 2,000-character ceiling. Dollar prices are third-party conversions from credit packs, not Kuaishou dollar list prices.
- Accounts of general availability differ (the blog says open at launch; a third-party guide says November 18); this entry dates the event to the November 17 launch.

## Sources

- Official: Media OutReach press release, November 17, 2026 (three upgrades, 15,000 tokens, preview leaderboard wording): https://www.media-outreach.com/news/china/2026/11/17/502070/kling-ai-launches-kling-image-4-0-with-photographic-realism-and-native-8k-generation/
- Official: Kling AI blog, "Meet Kling Image 4.0", November 17, 2026 (native 8K, 2,000 characters, 70-plus fonts, seven languages, sets and long-form images): https://kling.ai/blog/kling-image-4-stunningly-realistic-sharp-precise
- Independent reporting: IT Home, late November 17, 2026 (launch and API availability confirmed, three upgrades, native agentic planning): https://www.ithome.com/1/028/563.htm?from=tokendh.com
- Independent reporting: ModelBrief launch overview, November 17, 2026 (fact-checked November 21; direct Artificial Analysis reading of November 20: text-to-image seventh at 1181±12, editing sixth at 1183±13): https://modelbrief.app/kling-image-4-0/articles/kling-image-4-0-launch-overview/
- Independent reporting: ModelBrief topic page (API credit pricing and dollar conversion, PhotoWorkout test summary, December 5 AA readings: text-to-image ninth at 1179, editing sixth at 1184): https://modelbrief.app/zh/kling-image-4-0/

---

## 五语时间线新增行（已于 2026-12-18 回填写入）

### EN（根目录 TIMELINE.md，2026-11-17 California v. OpenAI 行之后插入）
| 2026-11-17 | Kuaishou launches Kling Image 4.0: native 8K and 2,000 characters per image bring print-grade resolution to image models | Kuaishou's Kling AI launched the still-image model Kling Image 4.0 on the evening of November 17, with a press release and official blog the same day and Creative Studio, the developer API and fal live alongside (a separate line from the video model Kling 4.0). Vendor specifications: native 2K/4K/8K output for single images and sets (long-form at 1K/2K only), up to 2,000 characters per image, over 70 commercial fonts, seven languages, a 15,000-token input limit, up to 10 coherent set images and 10 reference images, long-form output for e-commerce detail pages and web design, and C2PA credentials embedded in outputs. API pricing is 16/24/40 credits per 2K/4K/8K image (about $0.063/$0.094/$0.157 by third-party conversion). The 8K output size of 9984×6656 was independently measured five ways, but "generated natively, not upscaled" is Kuaishou's claim; Artificial Analysis scores (November 20: seventh in text-to-image at 1181, sixth in editing at 1183) measure the preview listed on November 15 at a fixed 2K square. The model is closed, with no parameter count or technical report. | Image models competed for years at 1K to 4K with 8K reached by upscaling; Kling Image 4.0 is the first to make native 8K a production model's standard specification with an API on launch day, so print, large screens and cropping no longer pass through an upscaler first. Two-thousand-character typesetting and whole-page long-form output move the image model from drawing a picture to delivering a finished page. The launch form also matters: a preview on independent leaderboards first, then three routes live at once, with scores and prices anyone can check — this generation of Chinese generative models competes on whether output can be delivered as-is, not on whether it can be generated at all. |

### ZH-CN（i18n/zh-CN/TIMELINE.md，2026-11-17 加州起诉 OpenAI 行之后插入）
| 2026-11-17 | 快手发布 Kling Image 4.0：原生 8K、单图 2000 字，图像模型第一次把印刷级分辨率做成标配 | 快手可灵 AI 于 11 月 17 日晚发布静态图像模型 Kling Image 4.0，新闻稿与官方博客同日发出，Creative Studio、开发者 API 与 fal 同日上线（与视频模型 Kling 4.0 是两条产品线）。官方规格：单图与组图原生输出 2K/4K/8K（长图仅 1K/2K），单图最多 2000 字，70+ 商用字体、7 种语言，文本输入上限 15000 tokens，一次最多 10 张连贯组图与 10 张参考图，支持电商详情页与网页设计长图；输出嵌 C2PA 凭证。API 定价 2K/4K/8K 每张 16/24/40 积分（约 0.063/0.094/0.157 美元，第三方换算）。8K 出图尺寸 9984×6656 经五路独立测量属实，但「原生生成而非放大」为快手口径；Artificial Analysis 分数（11 月 20 日文生图第 7、1181 分，编辑第 6、1183 分）测的是 11 月 15 日上榜的预览版且只测 2K 方图。模型闭源，无参数量与技术报告。 | 图像模型的分辨率竞赛长期停在 1K 至 4K、8K 靠放大补；Kling Image 4.0 第一次把原生 8K 写成量产模型的标配并同日开放 API，印刷、大屏与裁切不必先过超分。2000 字排版加整页长图把图像模型从「画一张图」推向「交付一整页成品」。发布形态亦值得记：预览版先上独立榜单、正式版三路同日可用，分数与定价都可查可算——中国生成模型这一代的竞争点从「能不能生成」转向「生成物能不能直接交付使用」。 |

### ZH-TW（i18n/zh-TW/TIMELINE.md，2026-11-17 加州起訴 OpenAI 行之後插入）
| 2026-11-17 | 快手發布 Kling Image 4.0：原生 8K、單圖 2,000 字，影像模型第一次把印刷級解析度做成標配 | 快手可靈 AI 於 11 月 17 日晚發布靜態影像模型 Kling Image 4.0，新聞稿與官方部落格同日發出，Creative Studio、開發者 API 與 fal 同日上線（與影片模型 Kling 4.0 是兩條產品線）。官方規格：單圖與組圖原生輸出 2K/4K/8K（長圖僅 1K/2K），單圖最多 2,000 字，70+ 商用字型、7 種語言，文字輸入上限 15,000 tokens，一次最多 10 張連貫組圖與 10 張參考圖，支援電商詳情頁與網頁設計長圖；輸出嵌 C2PA 憑證。API 定價 2K/4K/8K 每張 16/24/40 點數（約 0.063/0.094/0.157 美元，第三方換算）。8K 出圖尺寸 9984×6656 經五路獨立測量屬實，但「原生生成而非放大」為快手口徑；Artificial Analysis 分數（11 月 20 日文生圖第 7、1181 分，編輯第 6、1183 分）測的是 11 月 15 日上榜的預覽版且只測 2K 方圖。模型封閉，無參數數量與技術報告。 | 影像模型的解析度競賽長期停在 1K 至 4K、8K 靠放大補；Kling Image 4.0 第一次把原生 8K 寫成量產模型的標配並同日開放 API，印刷、大螢幕與裁切不必先過超解析。2,000 字排版加整頁長圖把影像模型從「畫一張圖」推向「交付一整頁成品」。發布形態亦值得記：預覽版先上獨立榜單、正式版三路同日可用，分數與定價都可查可算——中國生成模型這一代的競爭點從「能不能生成」轉向「生成物能不能直接交付使用」。 |

### JA（i18n/ja/TIMELINE.md、2026-11-17 カリフォルニア州対OpenAI行の後に挿入）
| 2026-11-17 | 快手、Kling Image 4.0を発表：ネイティブ8K、1枚で2,000文字、画像モデルが初めて印刷級解像度を標準装備に | 快手のKling AIは11月17日夜、静止画モデルKling Image 4.0を発表した。プレスリリースと公式ブログが同日に出され、Creative Studio、開発者API、falも同日公開（動画モデルKling 4.0とは別ライン）。公式仕様は、単一画像とセット画像のネイティブ2K/4K/8K出力（長尺画像は1K/2Kのみ）、1枚あたり最大2,000文字、商用フォント70種超、7言語、入力上限15,000トークン、一貫したセット画像最大10枚と参照画像最大10枚、EC詳細ページとウェブデザイン向け長尺出力、出力へのC2PA証明埋め込み。API価格は2K/4K/8Kで1枚16/24/40クレジット（第三者換算で約0.063/0.094/0.157ドル）。8K出力サイズ9984×6656は5件の独立測定で確認されたが、「アップスケールではなくネイティブ生成」は快手の主張。Artificial Analysisのスコア（11月20日、テキスト→画像7位1181、編集6位1183）は11月15日に掲載されたプレビュー版を固定2K正方形で測ったもの。モデルはクローズドで、パラメータ数も技術レポートも公開されていない。 | 画像モデルの解像度競争は長年1K〜4Kにとどまり、8Kはアップスケール頼みだった。Kling Image 4.0は初めてネイティブ8Kを量産モデルの標準仕様とし、発表同日にAPIを開いた。印刷、大画面、切り抜きがまず超解像を通る必要がなくなった。2,000文字の組版とページ全体の長尺出力は、画像モデルを「絵を描く」から「完成した1ページを届ける」へ進める。発表形態も記録に値する。独立ランキングにプレビューを先に載せ、正式版は3経路同時公開で、スコアも価格も誰でも確認できる。中国の生成モデルこの世代の競争点は「生成できるか」から「生成物がそのまま納品できるか」へ移った。 |

### KO（i18n/ko/TIMELINE.md, 2026-11-17 캘리포니아 대 OpenAI 행 뒤에 삽입）
| 2026-11-17 | 콰이쇼우 Kling Image 4.0 출시: 네이티브 8K, 이미지당 2,000자, 이미지 모델이 처음으로 인쇄급 해상도를 기본 사양으로 | 콰이쇼우의 Kling AI는 11월 17일 저녁 정지 이미지 모델 Kling Image 4.0을 출시했다. 보도자료와 공식 블로그가 같은 날 나왔고 Creative Studio, 개발자 API, fal도 같은 날 공개됐다(비디오 모델 Kling 4.0과는 별도 라인). 공식 사양: 단일 이미지와 세트 이미지의 네이티브 2K/4K/8K 출력(긴 이미지는 1K/2K만), 이미지당 최대 2,000자, 상용 폰트 70종 이상, 7개 언어, 입력 상한 15,000토큰, 일관된 세트 이미지 최대 10장과 참조 이미지 최대 10장, 전자상거래 상세 페이지와 웹 디자인용 긴 이미지 출력, 출력에 C2PA 자격 증명 내장. API 가격은 2K/4K/8K 장당 16/24/40크레딧(제3자 환산 약 0.063/0.094/0.157달러). 8K 출력 크기 9984×6656은 다섯 건의 독립 측정으로 확인됐지만 '업스케일이 아닌 네이티브 생성'은 콰이쇼우의 주장이다. Artificial Analysis 점수(11월 20일 텍스트-이미지 7위 1181, 편집 6위 1183)는 11월 15일 등재된 프리뷰를 고정 2K 정사각형으로 측정한 것이다. 모델은 폐쇄형으로 파라미터 수와 기술 보고서가 공개되지 않았다. | 이미지 모델의 해상도 경쟁은 오랫동안 1K~4K에 머물렀고 8K는 업스케일에 의존했다. Kling Image 4.0은 처음으로 네이티브 8K를 양산 모델의 기본 사양으로 삼고 출시 당일 API를 열었다. 인쇄, 대형 화면, 크롭이 먼저 초해상도를 거칠 필요가 없어졌다. 2,000자 조판과 페이지 전체 긴 이미지는 이미지 모델을 '그림 그리기'에서 '완성된 한 페이지 납품'으로 끌어올린다. 출시 형태도 기록할 가치가 있다. 프리뷰를 독립 리더보드에 먼저 올리고 정식판은 세 경로 동시 공개해 점수와 가격을 누구나 확인할 수 있게 했다. 중국 생성 모델 이 세대의 경쟁점은 '생성할 수 있는가'에서 '생성물이 그대로 납품될 수 있는가'로 이동했다. |

---

## data/events.json 新增条目（已于 2026-12-18 回填写入）

```json
{
  "date": "2026-11-17",
  "title": "快手发布 Kling Image 4.0：原生 8K、单图 2000 字，图像模型第一次把印刷级分辨率做成标配",
  "era": "个人智能体时代",
  "summary": "快手可灵 AI 于 11 月 17 日晚发布静态图像模型 Kling Image 4.0，新闻稿与官方博客同日发出，Creative Studio、开发者 API 与 fal 同日上线（与视频模型 Kling 4.0 是两条产品线）。官方规格：单图与组图原生输出 2K/4K/8K（长图仅 1K/2K），单图最多 2000 字，70+ 商用字体、7 种语言，文本输入上限 15000 tokens，一次最多 10 张连贯组图与 10 张参考图，支持电商详情页与网页设计长图；输出嵌 C2PA 凭证。API 定价 2K/4K/8K 每张 16/24/40 积分（约 0.063/0.094/0.157 美元，第三方换算）。8K 出图尺寸 9984×6656 经五路独立测量属实，但「原生生成而非放大」为快手口径；Artificial Analysis 分数（11 月 20 日文生图第 7、1181 分，编辑第 6、1183 分）测的是 11 月 15 日上榜的预览版且只测 2K 方图。模型闭源，无参数量与技术报告。图像模型的分辨率竞赛长期停在 1K 至 4K、8K 靠放大补；Kling Image 4.0 第一次把原生 8K 写成量产模型的标配并同日开放 API，印刷、大屏与裁切不必先过超分。2000 字排版加整页长图把图像模型从「画一张图」推向「交付一整页成品」。发布形态亦值得记：预览版先上独立榜单、正式版三路同日可用，分数与定价都可查可算——中国生成模型这一代的竞争点从「能不能生成」转向「生成物能不能直接交付使用」。",
  "source_status": "backfill draft 2026-12-18, picked by Han 2026-12-18, dual-source verified; approved by Han 2026-12-18 and submitted 2026-12-18 (timeline entry 80 after backfill insertion); official Media OutReach press release and Kling AI blog of 2026-11-17; independent IT Home 2026-11-17 and ModelBrief launch overview with direct Artificial Analysis readings of 2026-11-20 and 2026-12-05; 8K output size 9984x6656 independently measured, native-generation claim is the vendor's; AA scores measure the November 15 preview at fixed 2K; dollar prices are third-party conversions from credit packs",
  "title_en": "Kuaishou launches Kling Image 4.0: native 8K and 2,000 characters per image bring print-grade resolution to image models",
  "summary_en": "Kuaishou's Kling AI launched the still-image model Kling Image 4.0 on the evening of November 17, with a press release and official blog the same day and Creative Studio, the developer API and fal live alongside (a separate line from the video model Kling 4.0). Vendor specifications: native 2K/4K/8K output for single images and sets (long-form at 1K/2K only), up to 2,000 characters per image, over 70 commercial fonts, seven languages, a 15,000-token input limit, up to 10 coherent set images and 10 reference images, long-form output for e-commerce detail pages and web design, and C2PA credentials embedded in outputs. API pricing is 16/24/40 credits per 2K/4K/8K image (about $0.063/$0.094/$0.157 by third-party conversion). The 8K output size of 9984×6656 was independently measured five ways, but \"generated natively, not upscaled\" is Kuaishou's claim; Artificial Analysis scores (November 20: seventh in text-to-image at 1181, sixth in editing at 1183) measure the preview listed on November 15 at a fixed 2K square. The model is closed, with no parameter count or technical report. Image models competed for years at 1K to 4K with 8K reached by upscaling; Kling Image 4.0 is the first to make native 8K a production model's standard specification with an API on launch day, so print, large screens and cropping no longer pass through an upscaler first. Two-thousand-character typesetting and whole-page long-form output move the image model from drawing a picture to delivering a finished page. The launch form also matters: a preview on independent leaderboards first, then three routes live at once, with scores and prices anyone can check — this generation of Chinese generative models competes on whether output can be delivered as-is, not on whether it can be generated at all."
}
```
