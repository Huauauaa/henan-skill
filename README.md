# henan-hua

普通话 ⇄ 河南话翻译 Skill。正向默认郑州—开封通用口语；反向可纠正音近错字与误写。

- 正向：`没有` → `冇`，`我不知道` → `俺不着`
- 反向：`咱俩某以后` → `咱们没有以后`（某 → 冇 → 没有）

## 结构

```
henan-hua/
├── SKILL.md                    触发条件与双向翻译流程
├── references/
│   ├── vocabulary.md           正向词表（普通话 → 河南话）
│   ├── reverse.md              反向词表（含音近错字归一、排除后接）
│   ├── grammar.md              语法、语气、地域差异
│   ├── examples.md             对照例句
│   └── sources.md              《中国语言资源集·河南（词汇卷）》公开框架与使用边界
└── scripts/lookup.py           词条查询与基线替换（仅标准库）
```

## 使用

在 WorkBuddy 中直接说"把这句翻译成河南话"或"这句河南话是什么意思"即可触发。

命令行基线替换：

```bash
python3 henan-hua/scripts/lookup.py --text "我不知道，没有吃饭。"
python3 henan-hua/scripts/lookup.py --reverse "咱俩某以后"
python3 henan-hua/scripts/lookup.py --word 冇
python3 henan-hua/scripts/lookup.py --reverse-list
python3 henan-hua/scripts/lookup.py --self-test
```

脚本输出的是**基线结果**，需按 `grammar.md` / `reverse.md` 润色后交付，尤其不要保留普通话译文里的"哩、咧、嘞"。

## 数据边界

权威参考为《中国语言资源集·河南（词汇卷）》（辛永芬等主编，中国社会科学出版社，2023，ISBN 978-7-5227-2226-9）。公开渠道仅有框架与目录，其 1200 词 × 33 点的对照表正文为付费内容；本技能词表是通用口语对照，不是逐点转录。用户提供书中词条或指定方言点时，以该来源为准。

## 安装

把 `henan-hua/` 复制或链接到 `~/.workbuddy/skills/henan-hua` 即可作为用户级 Skill 使用。本仓库中的版本为准。

`python3 henan-hua/scripts/lookup.py --self-test` 通过即表示两张词表与双向替换逻辑正常。
