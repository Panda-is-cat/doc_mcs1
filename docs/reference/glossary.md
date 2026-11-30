---
description: "术语表——模组服常见专有名词解释（RPM、应力、NBT、Tick……）。"
tags:
  - 速查
  - 术语
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 📖 术语表

模组服有大量专有名词，这里按首次出现时的难度排序。看教程遇到不认识的词，先来查这里。

## 性能与计时

| 术语 | 含义 |
| --- | --- |
| Tick（刻） | 游戏逻辑的最小时间单位，1 秒 = 20 tick |
| TPS | 每秒 tick 数，低于 20 说明服务器在卡顿 |
| Chunk（区块） | 16×16 的垂直加载单元，区块加载/卸载影响机器运行 |
| 红石刻 | 2 个游戏刻（脉冲/中继器常用单位） |

## 机械动力 Create

| 术语 | 含义 |
| --- | --- |
| RPM | 转速（每分钟转数），齿轮箱可以改变转速 |
| Stress（应力） | Create 的「动力」数值：机器消耗应力，发电机提供应力；总消耗超过供给机器就罢工 |
| Stress Capacity / 应力容量 | 动力源能提供的总应力 |
| Multiblock（多方块结构） | 由多个方块组成的机器（如应力生成机） |
| Kinetic（动力类） | Create 中靠旋转传动工作的机器统称 |

## 能量与存储

| 术语 | 含义 |
| --- | --- |
| FE | Forge Energy，NeoForge 模组通用的能量单位 |
| RF | Redstone Flux，老版本叫法，现多等同于 FE |
| NBT | 物品/实体的附加数据标签（例如存储了内容的物品） |
| 堆叠（Stack） | 一个格子里多个同种物品（通常 64） |

## 其他高频词

| 术语 | 含义 |
| --- | --- |
| JEI | Just Enough Items，本服配方查询 mod，++r++ 看配方、++u++ 看用途 |
| OP | 服务器管理员权限 |
| 假人 | BedSheet/Carpet 生成的机器人玩家 |
| 物理结构 | Sable（航空学）把一组方块变成可移动整体的结构 |
| 思索（Ponder） | Create 的内置动画教程，手持物品查看 |
| Opt-out | Waystones/WAY 中玩家选择不被他人定位 |
| 兼容模组 | 修复两个模组之间冲突的桥接 mod（如 waystones-sable） |

!!! tip "漏了哪个词？"
    [提交 Issue](../contribute/index.md) 补充词条，或直接在页面评论里说一声。
