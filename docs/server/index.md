---
description: "服务器机制索引——传送经验规则、特殊配方、命令与键位速查入口。"
tags:
  - 服务器机制
mc_version: "1.21.1"
last_verified: 2026-11-22
doc_status: verified
---

# 🛠️ 服务器机制

这里汇总**本服与单人游戏不一样**的地方。模组本身的通用机制看各模组页面；本章只记录「服务器配置过 / 服务器特有」的部分。

!!! info "本服特殊性原则"
    凡是本服修改过的，都以**本服实际生效**为准；本章未列出的，默认与模组/原版一致。发现不一致？[去提交 Issue](../contribute/index.md)。

## 本服已知机制改动

| 机制 | 来源 | 说明 | 文档 |
| --- | --- | --- | --- |
| 苦力怕爆炸无害化 + 烟花 | Creeper Firework | 爆炸不破坏方块（以服务器配置为准） | [烟花苦力怕](../gameplay/creeper-firework.md) |
| 传送经验消耗 | Waystones | 同维度按距离计经验，跨维度固定 27 级；传送板与全局石碑免费 | [传送石碑](../gameplay/waystones.md) |
| 鞍可合成 | saddlebackport | 鞍回归新版合成配方 | [鞍配方回归](../other/saddlebackport.md) |
| 背包 / 鞘翅兼容 | Curios | 背包可穿背上，鞘翅与背包同时佩戴 | [精妙背包](../gameplay/sophisticated-backpacks.md) |
| 石碑可放物理结构 | waystones-sable | 仅装了兼容模组的客户端可用 | [传送石碑](../gameplay/waystones.md) |
| 物理结构存档位置 | Sable（航空学） | 飞艇停在世界里是「物理结构」，位置与存档数据由 Sable 管理 | [航空学](../tech/aeronautics.md) |

## 速查入口

- [命令速查](commands.md) —— Waystones / TodoList / WAY / BedSheet 等全部命令（标注 OP）
- [默认键位速查](keybindings.md) —— 全部按键一览与冲突提示
- [特殊配方与规则](custom-recipes.md) —— 本服改动过/新增的配方一览
- [服务器规则](rules.md) —— 游玩守则（占位，待补充）

## 配方可信度说明

本服配方信息来源于三处，可信度从高到低：

1. **游戏内 JEI**（随服务器数据实时生成）—— 永远以它为准；
2. 本文档的服务器机制页 —— 人工整理，可能滞后；
3. 外部 Wiki —— 仅供参考，可能不适用本服配置。
