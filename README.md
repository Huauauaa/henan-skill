# henan-skill

普通话 ⇄ 河南话翻译 + 河南旅游攻略 Skill。翻译正向默认郑州—开封通用口语；反向可纠正音近错字与误写。旅游攻略对门票、开放时间、路况等时效信息联网查询后返回。

- 正向：`没有` → `冇`，`我不知道` → `俺不着`
- 反向：`咱俩某以后` → `咱们没有以后`（某 → 冇 → 没有）
- 旅游：`@skill:henan-skill 洛阳` → 历史文化、风景名胜、游玩攻略与来源

## 结构

```
.
├── SKILL.md                    触发条件、双向翻译与旅游攻略流程
├── README.md
├── references/
│   ├── vocabulary.md           正向词表（普通话 → 河南话）
│   ├── reverse.md              反向词表（含音近错字归一、排除后接）
│   ├── grammar.md              语法、语气、地域差异
│   ├── examples.md             对照例句
│   ├── travel.md               河南旅游底稿（城市定位与景点索引）
│   └── sources.md              《中国语言资源集·河南（词汇卷）》公开框架与使用边界
└── scripts/lookup.py           词条查询与基线替换（仅标准库）
```

## 使用

在 WorkBuddy 中直接说"把这句翻译成河南话"或"这句河南话是什么意思"即可触发。

旅游攻略直接输入城市或景点，例如 `@skill:henan-skill 洛阳`，按"历史文化 → 风景名胜 → 游玩攻略 → 来源核验"输出。门票、开放时间、路况、天气、索道等时效信息**能联网就必须先查询再返回**（优先景区官网/官微与政府网站，只列来源，不写核验日期）；无法联网或查不到时明确标注"未核验，以官方当日公告为准"，不复用旧数值。

命令行基线替换：

```bash
python3 scripts/lookup.py --text "我不知道，没有吃饭。"
python3 scripts/lookup.py --reverse "咱俩某以后"
python3 scripts/lookup.py --word 冇
python3 scripts/lookup.py --reverse-list
python3 scripts/lookup.py --self-test
```

脚本输出的是**基线结果**，需按 `grammar.md` / `reverse.md` 润色后交付，尤其不要保留普通话译文里的"哩、咧、嘞"。

## 数据边界

权威参考为《中国语言资源集·河南（词汇卷）》（辛永芬等主编，中国社会科学出版社，2023，ISBN 978-7-5227-2226-9）。公开渠道仅有框架与目录，其 1200 词 × 33 点的对照表正文为付费内容；本技能词表是通用口语对照，不是逐点转录。用户提供书中词条或指定方言点时，以该来源为准。

## 安装

把本仓库根目录（除 `.git`、`.workbuddy`）复制或链接到 `~/.workbuddy/skills/henan-skill` 即可作为用户级 Skill 使用。本仓库中的版本为准。

`python3 scripts/lookup.py --self-test` 通过即表示两张词表与双向替换逻辑正常。
