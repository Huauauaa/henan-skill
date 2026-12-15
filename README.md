# henan skills

河南方言翻译 + 河南旅游 / 历史文化 Skill 集。采用多 skill 布局（参考 [ponytail](https://github.com/DietrichGebert/ponytail)）：一个路由入口 + 四个专项 skill，各自独立可安装、可调用。

- 正向：`没有` → `冇`，`我不知道` → `俺不着`
- 反向：`咱俩某以后` → `咱们没有以后`（某 → 冇 → 没有）
- 旅游：`@skill:henan-travel 洛阳` → 历史文化、风景名胜、游玩攻略与来源
- 历史：`@skill:henan-history 殷墟` → 时间线、遗址与博物馆解读

## 五个 skill

| skill | 职责 | 触发示例 |
| --- | --- | --- |
| `henan` | 统一入口：识别意图并路由到专项 skill；仅当专项不可用时兜底 | "河南话""河南方言""这句用河南话讲" |
| `mandarin-henan` | 普通话 → 河南话 | "翻译成河南话""用河南话回复" |
| `henan-mandarin` | 河南话 → 普通话（含错字 / 音近字纠正） | "这句河南话啥意思""转成普通话" |
| `henan-travel` | 河南旅游攻略，时效信息联网核验 | "洛阳""龙门石窟""怎么玩" |
| `henan-history` | 河南历史文化解读，争议说法并列 | "殷墟""中原文明""河南历史" |

方向命名遵循 `X-Y = X→Y`：`mandarin-henan` 是普通话翻成河南话，`henan-mandarin` 是河南话翻成普通话。

## 结构

```
.
├── README.md
├── references/                  规范源：所有 skill 共享的单一数据源
│   ├── vocabulary.md            正向词表（普通话 → 河南话）
│   ├── reverse.md               反向词表（含音近错字归一、排除后接）
│   ├── grammar.md               语法、语气、地域差异
│   ├── examples.md              对照例句
│   ├── travel.md                河南旅游底稿（城市定位与景点索引）
│   ├── history.md               河南历史文化底稿（时间线、遗址、博物馆）
│   └── sources.md               《中国语言资源集·河南（词汇卷）》框架与使用边界
├── scripts/
│   ├── lookup.py                词条查询与基线替换（仅标准库）
│   └── build_skills.py          组装并安装 5 个独立 skill
└── skills/                      各 skill 的 SKILL.md（安装时注入所需资料副本）
    ├── henan/SKILL.md
    ├── mandarin-henan/SKILL.md
    ├── henan-mandarin/SKILL.md
    ├── henan-travel/SKILL.md
    └── henan-history/SKILL.md
```

安装后每个 skill 目录自带所需的 `references/` 副本与 `scripts/lookup.py`，互不依赖；规范源仍是仓库根，改动后重新运行构建脚本即可同步全部副本。

## 使用

在 WorkBuddy 中直接说"把这句翻译成河南话""这句河南话是什么意思"即可触发对应 skill。也可以显式指定，例如 `@skill:henan-travel 洛阳`、`@skill:henan-history 殷墟`。

旅游攻略按"历史文化 → 风景名胜 → 游玩攻略 → 来源"输出。门票、开放时间、路况等时效信息**能联网就必须先查询再返回**（优先景区官网/官微与政府网站，只列来源，不写核验日期）；无法联网或查不到时明确标注"未核验，以官方当日公告为准"，不复用旧数值。

命令行基线替换（仓库根运行）：

```bash
python3 scripts/lookup.py --text "我不知道，没有吃饭。"
python3 scripts/lookup.py --reverse "咱俩某以后"
python3 scripts/lookup.py --word 冇
python3 scripts/lookup.py --reverse-list
python3 scripts/lookup.py --self-test
```

脚本输出的是**基线结果**，需按 `grammar.md` / `reverse.md` 润色后交付，尤其不要保留普通话译文里的"哩、咧、嘞"。

## 安装与构建

把 5 个 skill 组装并安装到 `~/.workbuddy/skills/`：

```bash
python3 scripts/build_skills.py
```

试装到自定义目录、或仅校验组装结果：

```bash
python3 scripts/build_skills.py --target /tmp/henan-skills-test
python3 scripts/build_skills.py --check
```

`build_skills.py` 会把 `skills/<name>/SKILL.md` 与规范源中该 skill 所需的资料复制到目标目录，并在安装后校验目录结构与 `lookup.py --self-test`。旧的单一 `henan-skill` 目录由构建流程移除，避免路由入口与旧单体 skill 重复触发。

## 数据边界

权威参考为《中国语言资源集·河南（词汇卷）》（辛永芬等主编，中国社会科学出版社，2023，ISBN 978-7-5227-2226-9）。公开渠道仅有框架与目录，其 1200 词 × 33 点的对照表正文为付费内容；本技能词表是通用口语对照，不是逐点转录。用户提供书中词条或指定方言点时，以该来源为准。
