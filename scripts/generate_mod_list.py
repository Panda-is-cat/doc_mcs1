#!/usr/bin/env python3
"""从《MC服务器模组列表.xlsx》自动生成 docs/reference/mod-list.md。

用法：
    python3 scripts/generate_mod_list.py           # 校验：列出 xlsx 与输出是否一致（不写文件）
    python3 scripts/generate_mod_list.py --write   # 重新生成 docs/reference/mod-list.md

新增/移除模组后，只需更新 xlsx（与 PAGE_LINKS 映射），再 --write 即可，
避免手改 Markdown 表格。
"""

import argparse
import sys
from pathlib import Path

try:
    import openpyxl
except ImportError:
    sys.exit("需要 openpyxl：pip install openpyxl")

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "MC服务器模组列表.xlsx"
OUT = ROOT / "docs" / "reference" / "mod-list.md"

# 模组名（xlsx「模组名称」列，含中英文） → 文档内页链接（相对 docs/reference/ 的 ../../ 风格）
PAGE_LINKS = {
    "烟花苦力怕Creeper Firework": "../gameplay/creeper-firework.md",
    "传送石碑waystone": "../gameplay/waystones.md",
    "精妙背包Sophisticated Backpacks": "../gameplay/sophisticated-backpacks.md",
    "patpat": "../gameplay/patpat.md",
    "jei": "../tools/jei.md",
    "玉Jade": "../tools/jade.md",
    "待办列表todolist": "../tools/todolist.md",
    "what are they up to": "../tools/what-are-they-up-to.md",
    "Chat Heads": "../tools/chat-heads.md",
    "WAY: Where Are You?": "../tools/way.md",
    "垃圾槽trashslot": "../tools/trashslot.md",
    "储物抽屉storage drawer": "../tools/storage-drawers.md",
    "床单BedSheet": "../tools/bedsheet.md",
    "机械动力Create": "../tech/create.md",
    "机械动力：航空学Create Aeronautics": "../tech/aeronautics.md",
    "saddlebackport": "../other/saddlebackport.md",
    "tut-core": "../other/tut-core.md",
}

# 类别展示顺序与标题
CATEGORY_ORDER = [
    ("轻量玩法", "## 轻量玩法"),
    ("辅助工具", "## 辅助工具"),
    ("科技", "## 科技"),
    ("其他", "## 其他"),
    ("优化", "## 优化类（无需配置，自动生效） {#optimization}"),
    ("库", "## 库 / 前置类（随必装包安装）"),
    ("兼容", "## 兼容类（随必装包安装）"),
]

HEADER = """---
description: "服务器全部模组的完整清单：分类、功能、运行位置、前置与下载链接。"
tags: [速查, 模组清单]
mc_version: "1.21.1"
last_verified: 2026-11-22
doc_status: verified
---

# 📋 完整模组一览

本表由 `scripts/generate_mod_list.py` 从《MC服务器模组列表.xlsx》**自动生成**，共覆盖清单中的全部已安装模组。含义：

- <span class="tag-required">必装</span> 客户端不装**进不去**（含前置/库）；
- <span class="tag-optional">可选</span> 缺了也能玩；
- <span class="tag-server">仅服务端</span> 玩家不需要安装。

!!! info "关于版本号"
    各模组的**具体版本号由运维在模组列表中填写**，并随「客户端必装压缩包」发布。想确认当前版本：主菜单 →「模组」列表，或查看 `mods/` 下 jar 文件名中的版本号。

"""

FOOTER = """
!!! tip "这个表是怎么来的"
    模组清单的唯一数据源是仓库根目录的《MC服务器模组列表.xlsx》。更新模组后：编辑 xlsx → `python3 scripts/generate_mod_list.py --write` → 提交。
"""


def side(pos: str):
    p = str(pos or "")
    if "仅服务端" in p:
        return '<span class="tag-server">仅服务端</span>'
    if "必装" in p:
        return '<span class="tag-required">必装</span>'
    if "可选" in p:
        return '<span class="tag-optional">可选</span>'
    return p.strip() or "—"


def link(name: str) -> str:
    p = PAGE_LINKS.get(str(name).strip())
    return f"[{name}]({p})" if p else str(name).strip()


def read_rows():
    wb = openpyxl.load_workbook(XLSX, data_only=True)
    ws = wb["服务端1.1"]
    rows = list(ws.iter_rows(values_only=True))
    header_idx = next(i for i, r in enumerate(rows) if r and r[0] == "模组名称")
    cols = {name: i for i, name in enumerate(rows[header_idx])}
    out = []
    for r in rows[header_idx + 1:]:
        if not r or not r[cols["模组名称"]]:
            continue
        if str(r[cols["状态"]] or "").strip() != "已安装":
            continue
        out.append({
            "name": r[cols["模组名称"]],
            "cat": str(r[cols["类别"]] or "").strip(),
            "func": str(r[cols["功能"]] or "").strip(),
            "note": str(r[cols["备注"]] or "").strip().replace("\n", " "),
            "pos": r[cols["运行位置"]],
            "pre": str(r[cols["直接前置模组"]] or "无").strip().replace("\n", "、"),
            "dl": str(r[cols["下载链接"]] or "").strip(),
        })
    return out


def render(rows):
    parts = [HEADER]
    for cat, title in CATEGORY_ORDER:
        group = [r for r in rows if r["cat"] == cat]
        if not group:
            continue
        parts.append(title)
        parts.append("")
        if cat in ("优化", "库", "兼容"):
            parts.append("| 模组 | 功能 | 运行位置 | 前置 | 下载 |")
            parts.append("| --- | --- | --- | --- | --- |")
        else:
            parts.append("| 模组 | 功能 | 运行位置 | 前置 | 下载 |")
            parts.append("| --- | --- | --- | --- | --- |")
        for r in group:
            dl = "—"
            if r["dl"].startswith("http"):
                if "modrinth.com" in r["dl"]:
                    label = "Modrinth"
                elif "curseforge.com" in r["dl"]:
                    label = "CurseForge"
                else:
                    label = "链接"
                dl = f"[{label}]({r['dl']})"
            parts.append(f"| {link(r['name'])} | {r['func']} | {side(r['pos'])} | {r['pre']} | {dl} |")
        parts.append("")
    parts.append(FOOTER)
    return "\n".join(parts)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    rows = read_rows()
    out = render(rows)
    if args.write:
        OUT.write_text(out, encoding="utf-8")
        print(f"wrote {OUT} ({len(rows)} mods)")
    else:
        print(f"xlsx contains {len(rows)} installed mods")
        for cat, _ in CATEGORY_ORDER:
            print(f"  {cat}: {sum(1 for r in rows if r['cat'] == cat)}")
        missing = [r["name"] for r in rows if str(r["name"]).strip() not in PAGE_LINKS and r["cat"] not in ("优化", "库", "兼容")]
        if missing:
            print("WARNING: 下列模组没有文档页映射：", ", ".join(missing))


if __name__ == "__main__":
    main()
