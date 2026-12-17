# Contributing to AI-means-love

Thank you for helping keep this chronicle accurate. AI-means-love records the
history of AI — what happened, and the good it brings. Every entry must earn
its place with evidence.

## Proposing an entry

Open an issue or a pull request with:

1. **The event** — a model or product release, a landmark paper, a major
   open-source release, a scientific result, a policy or governance event,
   or a documented case of AI doing good.
2. **Two sources** — an official source (the lab, company, court, or
   regulator) plus at least one independent source that cross-checks it.
3. **An exact date** — day precision when verifiable; month precision when
   not. Never invent a date or a number.
4. **Both halves of the story** — what happened, and what it means for
   ordinary people ("the good it brings"). Rumors, pure marketing, stock
   moves, and unsourced claims do not belong here.

Company-reported figures must be labeled as not independently reproduced.
When sources disagree, the official source wins and the disagreement is
noted.

## Data format

Entries live in `data/events.json` (see `data/events.schema.json`) and are
mirrored as rows in the five timelines (`TIMELINE.md` and
`i18n/{zh-CN,zh-TW,ja,ko}/TIMELINE.md`). Entries are inserted **by event
date**, not by submission date.

Before opening a pull request, run the checks:

```bash
python3 scripts/validate.py
python3 -m pytest tests/ -q
```

## Translations

English is the canonical source. Simplified Chinese is kept in sync the
same day; Traditional Chinese, Japanese, and Korean follow in the same
batch when possible. Other languages (es/fr/de/pt/ru) currently carry the
README in full and the timeline framework — timeline translations for
those languages are welcome.

## Corrections

Found an error? Open an issue with the entry date and a source that
supports the correction. Corrections are made openly and recorded in the
commit history.

---

# 参与 AI-means-love

感谢你帮助这部编年保持准确。AI-means-love 记录 AI 的历史——发生了什么，以及
它带来的善。每个节点都要凭证据立足。

## 提议新条目

开 issue 或 pull request，并附上：

1. **事件本身**——模型或产品发布、里程碑论文、重大开源、科学成果、政策与
   治理事件，或有真实数据支撑的向善案例。
2. **两个来源**——官方来源（实验室、公司、法院或监管机构）加至少一个独立
   来源交叉核对。
3. **确切日期**——能核实到日就写到日，核实不到只写到月。绝不编造日期
   或数字。
4. **故事的两半**——发生了什么，以及它对普通人意味着什么（「它带来的
   善」）。传闻、纯营销、股价波动、无源消息不收。

公司自测数字必须标注「未经独立复现」。来源冲突时以官方为准并注明分歧。

## 数据格式

条目存放在 `data/events.json`（格式见 `data/events.schema.json`），并同步
为五版时间线中的行。条目一律**按事件日期插入**，不按提交日期。

提交 pull request 前请先跑检查：

```bash
python3 scripts/validate.py
python3 -m pytest tests/ -q
```

## 发现错误

请开 issue，注明条目日期与支持更正的来源。更正会公开进行并留在提交
历史中。
