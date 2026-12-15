#!/usr/bin/env python3
"""把仓库中的 5 个 skill 组装为独立目录并安装到 WorkBuddy skills 目录。

规范源（single source of truth）在仓库根：references/ 与 scripts/lookup.py。
每个安装后的 skill 目录自带其所需的 references 副本与 lookup.py，互不依赖，
与 ponytail 的多 skill 布局一致。用法：

    python3 scripts/build_skills.py                 # 安装到 ~/.workbuddy/skills
    python3 scripts/build_skills.py --target DIR    # 安装到指定目录（试装/校验）
    python3 scripts/build_skills.py --check         # 仅校验组装结果，不安装
"""
import argparse
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
REFS = ROOT / "references"
SCRIPTS = ROOT / "scripts"
DEFAULT_TARGET = Path.home() / ".workbuddy" / "skills"

# 每个 skill 需要的 references（相对于 references/）与是否带 lookup.py
MANIFEST = {
    "henan":          {"refs": ["vocabulary.md", "reverse.md", "grammar.md",
                               "examples.md", "travel.md", "sources.md"], "script": True},
    # lookup.py 是双向脚本，--self-test 同时读 vocabulary.md 与 reverse.md，
    # 因此两个翻译 skill 都带完整词表（自建副本，互不依赖）。
    "mandarin-henan": {"refs": ["vocabulary.md", "reverse.md", "grammar.md",
                               "examples.md", "sources.md"], "script": True},
    "henan-mandarin": {"refs": ["vocabulary.md", "reverse.md", "grammar.md",
                               "examples.md", "sources.md"], "script": True},
    "henan-travel":   {"refs": ["travel.md", "sources.md"], "script": False},
    "henan-history":  {"refs": ["history.md", "sources.md"], "script": False},
}


def assemble(skill, dest):
    """把一个 skill 组装到 dest/<skill>，返回写入的文件数。"""
    src_skill = SKILLS / skill / "SKILL.md"
    if not src_skill.is_file():
        raise SystemExit(f"缺少 skill 定义：{src_skill}")
    target = dest / skill
    if not target.is_dir():
        target.mkdir(parents=True)
    shutil.copy2(src_skill, target / "SKILL.md")
    count = 1

    spec = MANIFEST[skill]
    ref_dir = target / "references"
    if not ref_dir.is_dir():
        ref_dir.mkdir()
    for name in spec["refs"]:
        source = REFS / name
        if not source.is_file():
            raise SystemExit(f"缺少共享资料：{source}")
        shutil.copy2(source, ref_dir / name)
        count += 1

    if spec["script"]:
        script_dir = target / "scripts"
        if not script_dir.is_dir():
            script_dir.mkdir()
        shutil.copy2(SCRIPTS / "lookup.py", script_dir / "lookup.py")
        count += 1
    return count


def check(dest):
    """校验 dest 下 5 个 skill 的目录结构与自测脚本。"""
    import subprocess
    for skill, spec in MANIFEST.items():
        root = dest / skill
        assert (root / "SKILL.md").is_file(), f"{skill}: SKILL.md 缺失"
        for name in spec["refs"]:
            assert (root / "references" / name).is_file(), f"{skill}: references/{name} 缺失"
        if spec["script"]:
            assert (root / "scripts" / "lookup.py").is_file(), f"{skill}: lookup.py 缺失"
        print(f"ok  {skill}")
    for skill in ("henan", "mandarin-henan", "henan-mandarin"):
        proc = subprocess.run(
            ["python3", str(dest / skill / "scripts" / "lookup.py"), "--self-test"],
            capture_output=True, text=True)
        assert proc.returncode == 0 and proc.stdout.strip() == "ok", (
            f"{skill} 自测失败：{proc.stdout}{proc.stderr}")
        print(f"ok  {skill}: lookup.py --self-test")


def main():
    p = argparse.ArgumentParser(description="组装并安装 henan 系列 skill")
    p.add_argument("--target", type=Path, default=DEFAULT_TARGET,
                   help=f"安装目标目录（默认 {DEFAULT_TARGET}）")
    p.add_argument("--check", action="store_true", help="仅校验，不安装")
    a = p.parse_args()

    if a.check:
        check(a.target)
        print("结构校验通过")
        return

    if not a.target.is_dir():
        a.target.mkdir(parents=True)
    total = 0
    for skill in MANIFEST:
        n = assemble(skill, a.target)
        total += n
        print(f"installed {skill}: {n} files -> {a.target / skill}")
    print(f"done: {len(MANIFEST)} skills, {total} files")
    check(a.target)


if __name__ == "__main__":
    main()
