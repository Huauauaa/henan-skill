#!/usr/bin/env python3
"""河南话双向词典查询与基线替换。数据源：references/{vocabulary,reverse}.md。"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REF = Path(__file__).resolve().parents[1] / "references"
SPLIT = re.compile(r"[；;、/]")
CLEAN = re.compile(r"（[^）]*）|\([^)]*\)")


def rows(path):
    """从 markdown 表格取行，跳过表头、分隔线和说明文字。"""
    section = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("## "):
            section = line[3:].strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if cells and (cells[0] in {"普通话", "常见写法"} or set(cells[0]) <= set("-:： ")):
            continue
        yield section, cells


def variants(text):
    return [v for v in (CLEAN.sub("", x).strip() for x in SPLIT.split(text)) if v]


def forward():
    items = []
    for section, c in rows(REF / "vocabulary.md"):
        if len(c) < 4 or not c[0] or not c[1]:
            continue
        items.append(dict(section=section, sources=[c[0]], targets=variants(c[1]),
                          note=c[2], auto=c[3] == "是", blocked=set()))
    return items


def backward():
    items = []
    for _, c in rows(REF / "reverse.md"):
        if len(c) < 7 or not c[0] or not c[2]:
            continue
        items.append(dict(section="", sources=variants(c[0]), targets=variants(c[2]),
                          normal=c[1], note=c[6], auto=c[5] == "是",
                          blocked={v for v in re.split(r"[、，,]", c[4]) if v and v != "—"}))
    return items


def replace(text, items):
    """最长匹配、单次扫描；blocked 规避普通词义。"""
    rules = [(s, e["targets"][0], e["blocked"])
             for e in items if e["auto"] and e["targets"] for s in e["sources"]]
    rules.sort(key=lambda r: -len(r[0]))
    out, i = [], 0
    while i < len(text):
        for source, target, blocked in rules:
            j = i + len(source)
            if text.startswith(source, i) and (j == len(text) or text[j] not in blocked):
                out.append(target)
                i = j
                break
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def show(items, reverse=False, section=None):
    last = None
    for e in items:
        if section and section not in e["section"]:
            continue
        if e["section"] and e["section"] != last:
            print(f"## {e['section']}")
            last = e["section"]
        src = "；".join(e["sources"])
        tgt = "；".join(e["targets"])
        note = f"  # {e['note']}" if e["note"] not in {"", "—"} else ""
        flag = "自动" if e["auto"] else "人工"
        mid = f" -> {e['normal']}" if reverse else ""
        blocked = f"  [排除:{'、'.join(sorted(e['blocked'])) or '—'}]" if reverse else ""
        print(f"  {src}{mid} -> {tgt}  [{flag}]{blocked}{note}")


def self_test():
    assert replace("我不知道，没有吃饭。", forward()) == "俺不着，冇吃饭。"
    assert replace("咱俩某以后", backward()) == "咱们没有以后"
    assert replace("某人说沙子里有东西。", backward()) == "某人说沙子里有东西。"
    print("ok")


def main():
    p = argparse.ArgumentParser(description="河南话双向词典查询与基线替换")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--list", action="store_true", help="列出正向词条")
    g.add_argument("--word", help="按普通话或河南话查词")
    g.add_argument("--text", help="普通话→河南话基线替换")
    g.add_argument("--reverse", help="河南话→普通话基线替换")
    g.add_argument("--reverse-list", action="store_true", help="列出反向词条")
    g.add_argument("--self-test", action="store_true", help="运行三条回归断言")
    p.add_argument("--section", help="配合 --list 按分类过滤")
    p.add_argument("--quiet", action="store_true", help="只输出译文")
    a = p.parse_args()

    if a.self_test:
        self_test()
    elif a.reverse or a.reverse_list:
        items = backward()
        if a.reverse_list:
            show(items, reverse=True)
        else:
            print(replace(a.reverse, items))
            if not a.quiet:
                print("\n提示：基线结果需按 reverse.md 做归一与语境校验。")
    elif a.list:
        show(forward(), section=a.section)
    elif a.word:
        items = [e for e in forward()
                 if a.word in "；".join(e["sources"]) or any(a.word in t for t in e["targets"])]
        print(f"“{a.word}” 命中 {len(items)} 条：" if items else f"未找到：{a.word}")
        show(items)
    elif a.text:
        print(replace(a.text, forward()))
        if not a.quiet:
            print("\n提示：基线结果需按 grammar.md 润色后方可交付。")
    else:
        p.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
