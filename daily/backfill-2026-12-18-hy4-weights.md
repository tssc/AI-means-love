# 2026-11-20 · 腾讯 Hy4 权重全量放出：770B 旗舰三份检查点可下载，许可证换成带 5000 万美元门槛的自家条款

> 状态：回填条目，Han 2026-12-18 点选并批准，2026-12-18 提交（时间线第 84 条）。
>
> 备稿说明：① 本条为 2026-11-04「腾讯 Hy4 正式版」条的权重落地续篇（Kimi K3.1 Pro 权重先例）：正式版发布时权重未放出，本条记 11 月 20 日的放出。② **许可证更正**：起草线索原记「Apache 2.0」，经 LICENSE 原文核对为误——正式版权重使用 Tencent Hy License v1.0（Apache 派生、含第 10 节附加商业条款），Apache 2.0 是 8 月 preview 的协议；部分中文报道误抄旧口径，本稿以 LICENSE 原文为准。③ 日期：官方账号 @TencentHunyuan 于 2026 年 11 月 20 日 03:52 UTC（北京时间 11:52）宣布，Hugging Face 文件修改时间为同日 03:05 UTC，事件日记 2026-11-20。④ 配图：腾讯混元官方模型卡基准图，外链见文首图注。

![Hy4 官方基准对比图（图：腾讯混元 Hy4 模型卡）](https://huggingface.co/tencent/Hy4/resolve/main/assets/benchmark.jpg)

- **日期**：2026-11-20（官方宣布日，北京时间 11:52；Hugging Face 文件 03:05 UTC 上架）
- **类别**：开源
- **主角**：腾讯混元（Tencent Hy Team）

## 发生了什么

2026 年 11 月 20 日，腾讯混元团队放出 Hy4 的全量权重：指令版 Hy4、FP8 量化版 Hy4-FP8 与预训练底座 Hy4 base 三份检查点，同步上架 Hugging Face（tencent/Hy4 等仓库）、ModelScope 与 GitCode（AtomGit），系统卡同日公开。这兑现了 11 月 4 日正式版发布时「权重稍后放出」的承诺，间隔 16 天；较小的 Hy4 Flash 权重已于 11 月 17 日先行放出。官方账号 @TencentHunyuan 于 03:52 UTC（北京时间 11:52）发帖宣布，Hugging Face 仓库文件修改时间为同日 03:05 UTC，仓库公开且无访问门槛。

规格与 11 月 4 日发布时一致（模型卡）：原生多模态混合专家模型，语言骨干 770B 总参数、每 token 激活文本 49B 加视觉 1.23B；78 层（第 1 层为稠密 FFN，其余 77 层为 MoE），每层 256 个路由专家加 1 个共享专家、每 token 激活 top-8 路由专家与共享专家；上下文 1,048,576 个 token；视觉编码器 ViT 为 1.23B 参数；内置 3.3B 参数的 DFly2 投机解码草稿模型。注意力采用门控 DeepSeek 稀疏注意力（Gated DSA）加 IndexCache，残差通路使用 iHC。文件体积按发布日清点：BF16 指令版约 1.55TB、FP8 版约 0.79TB、base 约 1.54TB（腾讯未公布官方准数）。部署方面，官方提供 vLLM 与 SGLang 预构建镜像（vllm/vllm-openai:hy4、lmsysorg/sglang:hy4），模型卡示例以 FP8、8 卡张量并行服务；微调管线支持 DeepSpeed、LLaMA-Factory 与 ms-swift，另有 GGUF 压缩版供端到端测试。

许可证是这条新闻的另一半。正式版权重使用 Tencent Hy License v1.0：一份由 Apache License 2.0 改写而来的自定义协议，文件开篇明言「本许可证不是 Apache License 2.0」。与 Apache 的差别集中在新增的第 10 节「附加商业条款」：经营模型即服务（MaaS，向第三方远程提供推理或微调访问）者，若任意连续 12 个月全球总营收超过 5000 万美元（不论收入是否来自该模型），或在任意自然月活超过 1 亿的产品或服务中使用该模型，须另行取得腾讯书面授权（可经邮件）；纯内部使用、且不向第三方提供模型或输出的，不触发该条款（第 10.3 节）。8 月 28 日的 Hy4 preview 权重用的是 Apache 2.0，正式版换了协议，Hugging Face 页面的许可证字段因此标为 other。个人、研究者与中小团队自部署、微调、蒸馏，不受第 10 节影响；受影响的是大型云厂商与 API 平台。

成绩方面，模型卡给出基座的少样本预训练评测（腾讯自测）：MMLU 91.6、MMLU-Pro 73.9、SuperGPQA 62.7、C-Eval 95.0、SimpleQA 57.2、U-MATH 71.6、MBPP-plus 74.0，多项略高于同表列出的 DeepSeek-V4-Pro 基座；卡内附免责说明，称基座在中期训练中见过大量合成指令数据，少样本评测中偶有格式失配、可能扭曲分数。指令版的内部评测（腾讯自报）称：与腾讯金融科技合作的 579 个真实金融任务上，213 位金融从业者给出均分 3.04/4，为同表开放权重模型最高；内部评测中幻觉率由 preview 的 15.76% 降至 5.45%。模型卡同时自认短板：与顶级闭源模型相比，在研究级数学、长周期编程、模型自我改进与高级视觉问答上仍有明显差距。系统卡随权重同日发布，点名红队玄武、Keen、朱雀与独立评估方 FangcunLeap、alice_dot_io；腾讯在系统卡中自评未发现证据表明 Hy4 显著降低了网络或生物危害的门槛——这是发布方的自评，不是第三方保证，卡内亦写明权重公开后官方 API 的护栏不会被继承。

## 为什么值得被历史记住

本时间线 11 月 4 日记 Hy4 正式版时，权重「稍后放出」；同日 Moonshot 放出 Kimi K3.1 Pro 权重，立下先例：发布与权重是两件事，历史要分开记。11 月 20 日这一步把腾讯旗舰从 API 商品变成可下载的底座——770B 多模态 MoE 把长上下文、视觉理解与电脑操作放进同一套开放权重，中国开放权重前沿的桌面上再添一席，与 DeepSeek、Kimi、GLM 同档竞争。腾讯混元的旗舰线至此全线开放：Hy3 preview、Hy3、Hy4 preview、Hy4 与 Hy4 Flash 的权重均已放出。

第二层意义在许可证。开放权重的门槛正在从「下不下得到」转向「以什么条件使用」：Hy License 第 10 节把大型 MaaS 排除在自动许可之外，与 Kimi 的 2000 万美元线、本时间线 12 月 2 日亚马逊 Ergo 的 2000 万美元线同属一类「开放但设防」的设计；DeepSeek 的 MIT 仍是例外。权重免费、显存不免费——1.55TB 的 BF16 与 8 卡起步的官方部署示例决定了，这套权重首先是机构的底座，而非个人的玩具；「开源」一词在 2026 年的含义，已被这些附加条款逐家重新定义。

## 它带来的善

对开发者与研究者，善在选择权：旗舰级多模态权重可自托管、可微调，私有数据不必出门；预训练底座加完整微调管线，让中小团队能在国产旗舰上做继续训练与蒸馏，而第 10 节对内部使用与中小规模商用的豁免使这条路不被许可条款堵住。系统卡与权重同日公开、红队与独立评估具名、短板自认写进模型卡，是开放发布里少见的完整交代——使用者不必只凭发布方的宣传判断这套权重能做什么、不能做什么。

## 限定（已在稿中注明）

- 许可证不是 Apache 2.0、也不是 OSI 认定的开源协议：Tencent Hy License v1.0 为 Apache 派生自定义协议，第 10 节对大型 MaaS 设另行书面授权门槛（任意连续 12 个月全球总营收超 5000 万美元，或产品月活超 1 亿）；8 月 preview 的 Apache 2.0 口径已被部分中文报道误抄到正式版，本稿以 LICENSE 原文为准。
- 全部性能数字为腾讯自测，未经独立复现：基座分数附卡内免责说明（合成指令数据可能扭曲少样本分数）；指令版无公开的少样本分数表，金融任务与幻觉率数字为腾讯内部评测。第三方 Artificial Analysis 智能指数约 35（读数见于 11 月 20 日前后的报道，各家读数 34.6–35 不一），与腾讯自测不可直接互证。
- 文件体积（约 1.55/0.79/1.54TB）为发布日文件清点与社区估算，腾讯未公布官方准数，FP8 体积在社区有 786GB 与 924GB 两说；8 卡张量并行是官方示例配置，不是最低硬件保证，单台 8×H100 装不下 FP8 的判断为第三方估算。
- 部署生态在起草时未完全跟上：Transformers 支持的 PR 50903 尚未合并（需从 PR 分支安装）；独立的本地复现与基准复测尚不存在。
- 系统卡的危害结论（未发现显著降低网络或生物危害门槛的证据）为腾讯自评；权重一旦公开，托管 API 的护栏不随权重转移，腾讯在卡内已明言。

## 来源

- 官方：Hugging Face 模型卡 tencent/Hy4（规格、三份权重、部署与微调说明、系统卡链接、许可证声明、基准表与免责说明）：https://huggingface.co/tencent/Hy4
- 官方：LICENSE 原文（Tencent Hy License v1.0，第 10 节附加商业条款）：https://huggingface.co/tencent/Hy4/blob/main/LICENSE
- 官方：Hy4 系统卡：https://hy.tencent.ai/Hy4_system_card.pdf
- 官方宣布：腾讯混元官方 X 账号 @TencentHunyuan，2026 年 11 月 20 日 03:52 UTC（北京时间 11:52）发帖「Today, we're releasing the open weights for Hy4」（经 AI Frontier Post、Sulat 等报道转引原文）
- 独立报道：AI Frontier Post，2026 年 11 月 20 日（宣布时间、三份检查点与体积、许可证第 10 节解读、OSWorld 2.1 与 Terminal Bench 对照数字）：https://aifrontierpost.com/articles/tencent-hy4-open-weights-released/
- 独立报道：LLM Matchmaker，2026 年 11 月 20 日（Hugging Face 文件修改时间 03:05 UTC、仓库公开无门槛、系统卡红队与独立评估名单、AA 智能指数 35）：https://llmmatchmaker.com/blog/tencent-hy4-weights
- 独立报道：All Agent 百科，2026 年 11 月 22 日核验（许可证第 10 节与 Pandaily、The Hype 的独立解读交叉核对、82 页系统卡、体积数字来源说明）：https://www.allagent.wiki/blog/tencent-hunyuan-hy4-weights-tencent-hy-license/
- 独立报道：掘金《Hy4 权重解析》，2026 年 11 月 24 日更新（部署显存门槛估算、AA 34.6 读数）：https://juejin.cn/post/7711276019252707355

---

## English version (canonical)

# 2026-11-20 · Tencent releases the Hy4 weights in full: three 770B checkpoints downloadable, under a home-grown licence with a $50 million gate

- **Date**: 2026-11-20 (official announcement day, 11:52 Beijing time; Hugging Face files modified 03:05 UTC)
- **Category**: Open source
- **Protagonist**: Tencent Hunyuan (Tencent Hy Team)

## What happened

On November 20, 2026, the Tencent Hy Team released the full weights of Hy4: three checkpoints — the instruction-tuned Hy4, the FP8-quantised Hy4-FP8, and the pre-trained Hy4 base — posted simultaneously to Hugging Face (the tencent/Hy4 repositories), ModelScope and GitCode (AtomGit), with the system card published alongside. The release kept the promise made at the full launch on November 4, when the weights were said to follow, sixteen days earlier; the smaller Hy4 Flash had received its weights on November 17. The official @TencentHunyuan account announced the release at 03:52 UTC (11:52 Beijing time), and the Hugging Face files carry a modification time of 03:05 UTC that day; the repositories are public and ungated.

The specifications match the November 4 launch (model card): a natively multimodal mixture-of-experts model whose language backbone holds 770B total parameters, activating 49B text parameters plus 1.23B vision parameters per token; 78 layers (a dense FFN first, then 77 MoE layers), each MoE layer carrying 256 routed experts and one shared expert with top-8 routing; a context length of 1,048,576 tokens; a 1.23B-parameter vision encoder; and a built-in 3.3B-parameter DFly2 drafter for speculative decoding. Attention uses gated DeepSeek sparse attention with IndexCache, and the residual pathway uses iHC. By launch-day file tallies the checkpoints run to about 1.55TB for the BF16 instruct model, 0.79TB for the FP8 build and 1.54TB for the base model (Tencent has published no official sizes). For deployment, official prebuilt vLLM and SGLang images are provided (vllm/vllm-openai:hy4, lmsysorg/sglang:hy4), the model card's serving example running FP8 at tensor-parallel 8; the fine-tuning pipeline supports DeepSpeed, LLaMA-Factory and ms-swift, and a GGUF build is offered for end-to-end testing.

The licence is the other half of the story. The full-release weights ship under the Tencent Hy License v1.0, a custom licence derived from the Apache License 2.0 whose opening lines state plainly: "This License is not the Apache License, Version 2.0." The difference concentrates in a new Section 10, Additional Commercial Terms: a model-as-a-service operator — one giving third parties remote access to inference or fine-tuning — must obtain a separate written licence from Tencent if its aggregate worldwide gross revenue exceeds US$50 million in any consecutive 12-month period (whether or not the revenue derives from the model), or before using the model in a product or service with more than 100 million monthly active users in any calendar month. Use solely for internal purposes, with neither the model nor its outputs made available to third parties, is exempt (Section 10.3). The August 28 Hy4 preview shipped under Apache 2.0; the full release changed the terms, and the Hugging Face licence field accordingly reads "other". Individuals, researchers and smaller teams self-hosting, fine-tuning or distilling are untouched by Section 10; large cloud vendors and API platforms are its target.

On performance, the model card gives few-shot pre-training benchmarks for the base model (Tencent-reported): MMLU 91.6, MMLU-Pro 73.9, SuperGPQA 62.7, C-Eval 95.0, SimpleQA 57.2, U-MATH 71.6 and MBPP-plus 74.0, several rows ahead of the DeepSeek-V4-Pro base listed alongside; the card carries its own disclaimer that the base model saw large amounts of synthetic instruction data during mid-training and may fail the expected answer format in few-shot evaluation, distorting scores. Internal evaluations of the instruct model (Tencent-reported) put Hy4 first among the open-weight models compared on 579 real financial tasks scored by 213 finance professionals with Tencent Financial Technology, at an average of 3.04 of 4, and cut the hallucination rate from the preview's 15.76% to 5.45%. The card also states its own limits: a notable gap remains against top proprietary models on research-level mathematics, long-horizon coding, model self-improvement and advanced visual question answering. The system card, published the same day, names red teams Xuanwu, Keen and Zhuque and independent evaluators FangcunLeap and alice_dot_io; Tencent's own assessment in the card is that it found no evidence Hy4 significantly lowers the barrier to cyber or biological harm — the publisher's self-assessment, not a third-party guarantee, with the card noting that safeguards on the hosted API do not carry over once weights are public.

## Why it deserves to be remembered

When this chronicle recorded the Hy4 full launch on November 4, the weights were promised for later; the same day, Moonshot's release of the Kimi K3.1 Pro weights set the precedent that a launch and its weights are two events, to be recorded separately. November 20 turns Tencent's flagship from an API product into a downloadable foundation: a 770B multimodal MoE putting long context, vision and computer use into one set of open weights, taking a seat at the Chinese open-weight frontier alongside DeepSeek, Kimi and GLM. With it, Tencent's Hy flagship line is open end to end — Hy3 preview, Hy3, Hy4 preview, Hy4 and Hy4 Flash all have public weights.

The second layer of significance is the licence. The gate on open weights is moving from whether you can download them to the conditions under which you may use them: Hy License Section 10 excludes large model-as-a-service businesses from the automatic grant, in the same family of "open but fenced" designs as Kimi's $20 million line and the $20 million line in Amazon's Ergo release recorded here on December 2; DeepSeek's MIT licence remains the exception. The weights are free; the memory is not — a 1.55TB BF16 checkpoint and an eight-GPU serving example make this an institution's foundation before it is an individual's toy, and what "open source" means in 2026 is being redefined licence by licence.

## The good it brings

For developers and researchers, the good is choice: a flagship-grade multimodal model that can be self-hosted and fine-tuned, so private data need not leave the building; a pre-trained base with a complete fine-tuning pipeline lets smaller teams continue training and distilling on a domestic flagship, and Section 10's exemptions for internal use and smaller-scale commerce keep that road open. A system card published the same day as the weights, named red teams and independent evaluators, and limitations stated on the model card itself are a fuller accounting than open releases usually give — users need not rely on the publisher's promotion alone to judge what the weights can and cannot do.

## Limits (stated in the record)

- The licence is neither Apache 2.0 nor an OSI-recognised open-source licence: the Tencent Hy License v1.0 is an Apache-derived custom licence whose Section 10 requires a separate written licence for large MaaS operators (over US$50 million revenue in any consecutive 12 months, or over 100 million monthly active users). Some Chinese reporting copied the preview's Apache 2.0 terms onto the full release; this entry follows the LICENSE text.
- Every performance figure is Tencent-reported and not independently reproduced: the base scores carry the card's own disclaimer about synthetic instruction data distorting few-shot results; no few-shot table is published for the instruct model, and the finance-task and hallucination figures are internal evaluations. Third-party Artificial Analysis readings put the intelligence index at about 35 (readings of 34.6–35 reported around November 20), which neither confirms nor refutes Tencent's own numbers.
- Checkpoint sizes (about 1.55/0.79/1.54TB) are launch-day file tallies and community estimates; Tencent has published no official sizes, and community estimates for the FP8 build range from 786GB to 924GB. Eight-way tensor parallelism is the official serving example, not a minimum-hardware guarantee; the judgement that a single 8×H100 node cannot hold the FP8 build is a third-party estimate.
- The deployment ecosystem had not fully caught up at drafting time: Transformers support sat in unmerged PR 50903, and no independent local reproductions or benchmark replications existed.
- The system card's harm conclusion (no evidence of significantly lowering cyber or biological harm barriers) is Tencent's self-assessment; once weights are public, hosted-API safeguards do not transfer with them, as the card itself states.

## Sources

- Official: Hugging Face model card tencent/Hy4 (specifications, three checkpoints, deployment and fine-tuning notes, system-card link, licence statement, benchmark tables and disclaimer): https://huggingface.co/tencent/Hy4
- Official: LICENSE text (Tencent Hy License v1.0, Section 10 Additional Commercial Terms): https://huggingface.co/tencent/Hy4/blob/main/LICENSE
- Official: Hy4 System Card: https://hy.tencent.ai/Hy4_system_card.pdf
- Official announcement: Tencent Hunyuan's X account @TencentHunyuan, November 20, 2026, 03:52 UTC (11:52 Beijing time), "Today, we're releasing the open weights for Hy4" (quoted in AI Frontier Post, Sulat and other reporting)
- Independent reporting: AI Frontier Post, November 20, 2026 (announcement time, three checkpoints and sizes, Section 10 reading, OSWorld 2.1 and Terminal Bench comparisons): https://aifrontierpost.com/articles/tencent-hy4-open-weights-released/
- Independent reporting: LLM Matchmaker, November 20, 2026 (Hugging Face file time 03:05 UTC, public ungated repositories, system-card red teams and independent evaluators, AA index 35): https://llmmatchmaker.com/blog/tencent-hy4-weights
- Independent reporting: All Agent wiki, verified November 22, 2026 (Section 10 cross-checked against Pandaily and The Hype readings, 82-page system card, sourcing of size figures): https://www.allagent.wiki/blog/tencent-hunyuan-hy4-weights-tencent-hy-license/
- Independent reporting: Juejin, "Hy4 weights analysis", updated November 24, 2026 (deployment memory estimates, AA 34.6 reading): https://juejin.cn/post/7711276019252707355

---

## 五语时间线新增行（已于 2026-12-18 回填写入）

### EN（根目录 TIMELINE.md，2026-11-20 Anthropic 纳斯达克上市行之后插入）
| 2026-11-20 | Tencent releases the Hy4 weights in full: three 770B checkpoints downloadable, under a home-grown licence with a $50 million gate | Tencent Hunyuan released the full Hy4 weights: the instruction-tuned model, an FP8 build and the pre-trained base, posted to Hugging Face, ModelScope and GitCode with the system card the same day, keeping the promise made at the November 4 full launch. The natively multimodal MoE holds 770B total parameters, activating 49B text plus 1.23B vision per token, with a 1,048,576-token context; launch-day file tallies put the checkpoints at about 1.55/0.79/1.54TB. The weights ship under the Tencent Hy License v1.0, not Apache 2.0: Section 10 requires a separate written licence for large model-as-a-service operators with over US$50 million revenue in any consecutive 12 months or over 100 million monthly active users, with purely internal use exempt. Base few-shot scores (MMLU 91.6, C-Eval 95.0) are Tencent-reported with the card's own disclaimer, not independently reproduced, and the card states a remaining gap to closed frontier models on research-level mathematics, long-horizon coding, self-improvement and advanced visual question answering. | A launch and its weights are two events, recorded separately (the Kimi precedent of November 4): this step turns Tencent's flagship from an API product into a downloadable foundation, a 770B multimodal MoE competing with DeepSeek, Kimi and GLM, and completes the open-weight Hy flagship line. The licence shows the gate on open weights moving from whether you can download them to the conditions of use: Section 10's $50 million line belongs to the same "open but fenced" family as the $20 million lines of Kimi and Ergo, with DeepSeek's MIT the exception; the weights are free but the memory is not, and an eight-GPU serving example makes this an institution's foundation first. |

### ZH-CN（i18n/zh-CN/TIMELINE.md，2026-11-20 Anthropic 纳斯达克上市行之后插入）
| 2026-11-20 | 腾讯 Hy4 权重全量放出：770B 旗舰三份检查点可下载，许可证换成带 5000 万美元门槛的自家条款 | 腾讯混元放出 Hy4 全量权重：指令版、FP8 版与预训练底座同步上架 Hugging Face、ModelScope 与 GitCode，系统卡同日公开，兑现 11 月 4 日正式版发布时的承诺。模型为 770B 总参、激活 49B 文本加 1.23B 视觉的原生多模态 MoE，上下文 1,048,576；文件体积按发布日清点约 1.55/0.79/1.54TB。权重使用 Tencent Hy License v1.0 而非 Apache 2.0：第 10 节规定任意连续 12 个月全球总营收超 5000 万美元、或产品月活超 1 亿的大型 MaaS 经营者须另行取得腾讯书面授权，纯内部使用豁免。基座少样本评测 MMLU 91.6、C-Eval 95.0 等数字为腾讯自测并附卡内免责说明，未经独立复现；模型卡自认与闭源前沿在研究级数学、长周期编程、自我改进与高级视觉问答上仍有差距。 | 发布与权重是两件事，历史要分开记（11 月 4 日 Kimi 先例）：这一步把腾讯旗舰从 API 商品变成可下载的底座，770B 多模态 MoE 与 DeepSeek、Kimi、GLM 同档竞争，混元旗舰线至此全线开放。许可证则显示开放权重的门槛正从「下不下得到」转向「以什么条件使用」：第 10 节的 5000 万美元线与 Kimi、Ergo 的 2000 万美元线同属「开放但设防」，DeepSeek 的 MIT 仍是例外；权重免费、显存不免费，8 卡起步的部署示例决定它首先是机构的底座。 |

### ZH-TW（i18n/zh-TW/TIMELINE.md，2026-11-20 Anthropic 那斯達克上市行之後插入）
| 2026-11-20 | 騰訊 Hy4 權重全量放出：770B 旗艦三份檢查點可下載，授權條款換成帶 5,000 萬美元門檻的自家條款 | 騰訊混元放出 Hy4 全量權重：指令版、FP8 版與預訓練底座同步上架 Hugging Face、ModelScope 與 GitCode，系統卡同日公開，兌現 11 月 4 日正式版發布時的承諾。模型為 770B 總參數、每 token 啟用 49B 文字加 1.23B 視覺的原生多模態 MoE，上下文 1,048,576；檔案體積按發布日清點約 1.55/0.79/1.54TB。權重使用 Tencent Hy License v1.0 而非 Apache 2.0：第 10 節規定任意連續 12 個月全球總營收超過 5,000 萬美元、或產品月活超過 1 億的大型 MaaS 經營者須另行取得騰訊書面授權，純內部使用豁免。基座少樣本評測 MMLU 91.6、C-Eval 95.0 等數字為騰訊自測並附卡內免責說明，未經獨立複現；模型卡自認與封閉前沿在研究級數學、長週期程式設計、自我改進與高階視覺問答上仍有差距。 | 發布與權重是兩件事，歷史要分開記（11 月 4 日 Kimi 先例）：這一步把騰訊旗艦從 API 商品變成可下載的底座，770B 多模態 MoE 與 DeepSeek、Kimi、GLM 同級競爭，混元旗艦線至此全線開放。授權條款則顯示開放權重的門檻正從「下載得到與否」轉向「以什麼條件使用」：第 10 節的 5,000 萬美元線與 Kimi、Ergo 的 2,000 萬美元線同屬「開放但設防」，DeepSeek 的 MIT 仍是例外；權重免費、顯示記憶體不免費，8 卡起步的部署範例決定它首先是機構的底座。 |

### JA（i18n/ja/TIMELINE.md、2026-11-20 Anthropic ナスダック上場行の後に挿入）
| 2026-11-20 | テンセント、Hy4の重みを全面公開：770B旗艦の3チェックポイントをダウンロード可能に、ライセンスは5,000万ドルの閾値付き自社条項へ | テンセント混元はHy4の重みを全面公開した。インストラクションチューニング版、FP8版、事前学習ベースモデルをHugging Face、ModelScope、GitCodeに同時掲載し、システムカードも同日公開。11月4日の正式版発表時の約束を果たした。モデルは総パラメータ770B、トークンごとにテキスト49B＋視覚1.23Bを活性化するネイティブマルチモーダルMoEで、コンテキスト長は1,048,576。ファイル容量は公開日の集計で約1.55/0.79/1.54TB。重みはApache 2.0ではなくTencent Hy License v1.0で提供され、第10条は、連続12か月の世界総収益が5,000万ドルを超える、または製品の月間アクティブユーザーが1億を超える大規模MaaS事業者にテンセントの書面許諾を別途求め、純粋な社内利用は免除される。ベースモデルのfew-shot評価（MMLU 91.6、C-Eval 95.0）はテンセントの自己測定で、カード内の免責説明付き、独立再現は未実施。モデルカードは研究レベルの数学、長期コーディング、自己改善、高度な視覚的質問応答でクローズドなフロンティアモデルとの差を認めている。 | 発表と重み公開は別の出来事であり、歴史は分けて記録する（11月4日のKimiの先例）。この一歩でテンセントの旗艦はAPI商品からダウンロード可能な基盤となり、770BマルチモーダルMoEはDeepSeek、Kimi、GLMと同格で競合し、混元旗艦ラインは全面公開となった。ライセンスは、オープンウェイトの障壁が「ダウンロードできるか」から「どの条件で使えるか」へ移っていることを示す。第10条の5,000万ドル基準はKimiやErgoの2,000万ドル基準と同じ「開放だが柵付き」の設計で、DeepSeekのMITは例外のまま。重みは無料でもメモリは無料ではなく、8GPU起歩の提供例が示すように、これはまず機関の基盤である。 |

### KO（i18n/ko/TIMELINE.md, 2026-11-20 Anthropic 나스닥 상장 행 뒤에 삽입）
| 2026-11-20 | 텐센트 Hy4 가중치 전면 공개: 770B 플래그십 체크포인트 3종 다운로드 가능, 라이선스는 5,000만 달러 문턱의 자체 조항으로 | 텐센트 훈위안은 Hy4 가중치를 전면 공개했다. 인스트럭션 튜닝 모델, FP8 빌드, 사전학습 베이스 모델을 Hugging Face, ModelScope, GitCode에 동시 게시하고 시스템 카드도 같은 날 공개해 11월 4일 정식 출시 당시의 약속을 지켰다. 모델은 총 770B 파라미터에 토큰당 텍스트 49B와 비전 1.23B를 활성화하는 네이티브 멀티모달 MoE로, 컨텍스트 길이는 1,048,576이다. 파일 용량은 공개일 집계 기준 약 1.55/0.79/1.54TB. 가중치는 Apache 2.0이 아닌 Tencent Hy License v1.0으로 제공되며, 제10조는 연속 12개월 전 세계 총수익이 5,000만 달러를 넘거나 제품 월간 활성 사용자가 1억을 넘는 대형 MaaS 사업자에게 텐센트의 별도 서면 허가를 요구하고 순수 내부 사용은 면제한다. 베이스 모델의 퓨샷 평가(MMLU 91.6, C-Eval 95.0)는 텐센트 자체 측정으로 카드 내 면책 설명이 붙어 있으며 독립 재현은 되지 않았다. 모델 카드는 연구 수준 수학, 장기 코딩, 자기 개선, 고급 시각 질의응답에서 폐쇄형 프론티어 모델과의 격차를 인정한다. | 출시와 가중치 공개는 별개의 사건이며 역사는 나누어 기록한다(11월 4일 Kimi의 선례). 이 단계로 텐센트의 플래그십은 API 상품에서 다운로드 가능한 기반이 되었고, 770B 멀티모달 MoE는 DeepSeek, Kimi, GLM과 동급으로 경쟁하며 훈위안 플래그십 라인은 전면 공개됐다. 라이선스는 오픈 웨이트의 문턱이 '다운로드할 수 있는가'에서 '어떤 조건으로 쓸 수 있는가'로 이동하고 있음을 보여준다. 제10조의 5,000만 달러 기준은 Kimi와 Ergo의 2,000만 달러 기준과 같은 '개방하되 울타리 친' 설계이며 DeepSeek의 MIT는 예외로 남는다. 가중치는 무료지만 메모리는 무료가 아니고, 8 GPU 서빙 예시가 보여주듯 이는 우선 기관의 기반이다. |

---

## data/events.json 新增条目（已于 2026-12-18 回填写入）

```json
{
  "date": "2026-11-20",
  "title": "腾讯 Hy4 权重全量放出：770B 旗舰三份检查点可下载，许可证换成带 5000 万美元门槛的自家条款",
  "era": "个人智能体时代",
  "summary": "腾讯混元放出 Hy4 全量权重：指令版、FP8 版与预训练底座同步上架 Hugging Face、ModelScope 与 GitCode，系统卡同日公开，兑现 11 月 4 日正式版发布时的承诺。模型为 770B 总参、激活 49B 文本加 1.23B 视觉的原生多模态 MoE，上下文 1,048,576；文件体积按发布日清点约 1.55/0.79/1.54TB。权重使用 Tencent Hy License v1.0 而非 Apache 2.0：第 10 节规定任意连续 12 个月全球总营收超 5000 万美元、或产品月活超 1 亿的大型 MaaS 经营者须另行取得腾讯书面授权，纯内部使用豁免。基座少样本评测 MMLU 91.6、C-Eval 95.0 等数字为腾讯自测并附卡内免责说明，未经独立复现；模型卡自认与闭源前沿在研究级数学、长周期编程、自我改进与高级视觉问答上仍有差距。发布与权重是两件事，历史要分开记（11 月 4 日 Kimi 先例）：这一步把腾讯旗舰从 API 商品变成可下载的底座，770B 多模态 MoE 与 DeepSeek、Kimi、GLM 同档竞争，混元旗舰线至此全线开放。许可证则显示开放权重的门槛正从「下不下得到」转向「以什么条件使用」：第 10 节的 5000 万美元线与 Kimi、Ergo 的 2000 万美元线同属「开放但设防」，DeepSeek 的 MIT 仍是例外；权重免费、显存不免费，8 卡起步的部署示例决定它首先是机构的底座。",
  "source_status": "backfill draft 2026-12-18, picked by Han 2026-12-18, dual-source verified; approved by Han 2026-12-18 and submitted 2026-12-18 (timeline entry 84 after backfill insertion); official Hugging Face model card tencent/Hy4, LICENSE text (Tencent Hy License v1.0 Section 10) and Hy4 system card, with the @TencentHunyuan announcement of 2026-11-20 03:52 UTC; independent AI Frontier Post, LLM Matchmaker, All Agent wiki and Juejin coverage; licence is Apache-derived custom, not Apache 2.0 (correcting the preview terms some reporting copied); all benchmarks Tencent-reported, not independently reproduced; checkpoint sizes are launch-day tallies, no official sizes published",
  "title_en": "Tencent releases the Hy4 weights in full: three 770B checkpoints downloadable, under a home-grown licence with a $50 million gate",
  "summary_en": "Tencent Hunyuan released the full Hy4 weights: the instruction-tuned model, an FP8 build and the pre-trained base, posted to Hugging Face, ModelScope and GitCode with the system card the same day, keeping the promise made at the November 4 full launch. The natively multimodal MoE holds 770B total parameters, activating 49B text plus 1.23B vision per token, with a 1,048,576-token context; launch-day file tallies put the checkpoints at about 1.55/0.79/1.54TB. The weights ship under the Tencent Hy License v1.0, not Apache 2.0: Section 10 requires a separate written licence for large model-as-a-service operators with over US$50 million revenue in any consecutive 12 months or over 100 million monthly active users, with purely internal use exempt. Base few-shot scores (MMLU 91.6, C-Eval 95.0) are Tencent-reported with the card's own disclaimer, not independently reproduced, and the card states a remaining gap to closed frontier models on research-level mathematics, long-horizon coding, self-improvement and advanced visual question answering. A launch and its weights are two events, recorded separately (the Kimi precedent of November 4): this step turns Tencent's flagship from an API product into a downloadable foundation, a 770B multimodal MoE competing with DeepSeek, Kimi and GLM, and completes the open-weight Hy flagship line. The licence shows the gate on open weights moving from whether you can download them to the conditions of use: Section 10's $50 million line belongs to the same \"open but fenced\" family as the $20 million lines of Kimi and Ergo, with DeepSeek's MIT the exception; the weights are free but the memory is not, and an eight-GPU serving example makes this an institution's foundation first."
}
```
