---
description: 传送石碑 Waystones——合法传送，激活石碑、合成回城石与卷轴，跨维传送与经验消耗规则。
tags:
  - 文档
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 🗿 传送石碑 Waystones

<span class="tag-required">客户端必装</span> · 轻量玩法

| 项目 | 说明 |
| --- | --- |
| 模组 ID | `waystones` |
| 分类 | 轻量玩法 |
| 提议人 | pic |
| 下载 | [Modrinth](https://modrinth.com/mod/waystones) |
| 前置 | [Balm](../reference/dependencies.md) |
| 相关 | [Waystones × Sable 兼容模组](https://modrinth.com/mod/waystones-sable)（已装，可在航空学物理结构上使用石碑） |

## 它是什么

**合法传送，你值得拥有。** Waystones 会在**村庄和野外**自然生成石碑。你第一次右键一座石碑，它就被加入你的传送列表；之后就可以从任意一座已激活的石碑——或者用随身携带的回城石——快速传送到它那去。

不用再跑很久很久的路了。

## 快速上手

1. **发现石碑**：逛村庄、跑地图时留意两格高的石碑（通常发着微光）；
2. **激活**：右键石碑——**激活是免费的**，第一次激活会把它加入你的列表；
3. **传送**：再次右键任意已激活的石碑 → 选择目的地 → 确认（消耗经验）；
4. 或者带上**回城石（Warp Stone）**，在任何地方按住右键 1.6 秒打开传送列表。

!!! tip "给你的家安一座石碑"
    石碑是可合成的（所有 Waystones 物品都有配方，具体材料以 JEI 中显示为准）。在家门口放一座并激活，出门再也不用坐矿车回家了。

## 主要物品

| 物品 | 作用 |
| --- | --- |
| 传送石碑（Waystone） | 可放置的传送点；村庄/野外自然生成，也可合成放置 |
| 回城石（Warp Stone） | **按住右键 1.6 秒**在任何地方打开传送列表；128 点耐久，每次传送消耗 1 点；可附魔耐久/经验修补 |
| 传送板（Warp Plate） | 放置后绑定另一个传送板，踩上去自动传送（默认**不消耗**经验） |
| 传送卷轴（Warp Scroll） | 一次性消耗品，打开传送列表传送到任意已知石碑 |
| 绑定卷轴（Bound Scroll） | 一次性消耗品，直接传送到绑定的那一座石碑 |
| 共享石（Sharestone） | 与队友共享传送权限（红/黑共享石） |

!!! info "背包界面的快捷按钮"
    Waystones 还会在**背包界面**加入一个传送按钮，可以直接打开传送列表。该按钮默认有冷却时间（约 5 分钟），可在配置中调整。

## 经验消耗规则（官方默认）

传送**不免费**，按距离收费（`config/waystones-common.toml` 中的 Warp Rules，可由服主修改）：

| 场景 | 默认消耗 |
| --- | --- |
| 同维度、按距离 | 每 100 格 **1 级**经验（`scaled_add_xp_cost(distance, 0.01)`） |
| 跨维度（主世界 ↔ 下界 ↔ 末地） | 固定 **27 级**（`add_xp_cost(27)`） |
| 最低 / 最高 | 0 ~ 27 级 |
| 从传送板出发 | **免费**（`source_is_warp_plate → multiply_xp_cost(0)`） |
| 传送到**全局石碑（Global）** | **免费**（`target_is_global → multiply_xp_cost(0)`） |

!!! note "全局石碑是什么"
    OP/创造模式可以在石碑 GUI 里勾选 **Global**，使其对所有玩家可见且传送免费。服务器通常会把**出生点/主城**的石碑设为全局——先去激活它，再决定去不去远方。

## 命令（仅管理员 / OP）

以下命令来自 Waystones 官方文档（1.21.1），需要游戏管理员权限：

| 命令 | 说明 |
| --- | --- |
| `/waystones activate <targets> <pos>` | 为指定玩家激活某位置的石碑 |
| `/waystones forget <targets> <pos>` | 取消激活某位置的石碑 |
| `/waystones forget <targets> all` | 取消激活该玩家的**全部**石碑 |
| `/waystones place <pos> <type> <name>` | 在指定位置放置某类型的石碑并命名 |
| `/waystones list <player>` | 列出该玩家放置的所有石碑 |
| `/waystones list <player> all` | 列出该玩家放置或激活的所有石碑 |
| `/waystones count <player>` | 统计该玩家激活/放置的石碑数量 |
| `/waystones gui <player>` | 为该玩家打开可传送到其石碑的选择界面 |
| `/waystones twinbound <first> <second>` | 绑定两名玩家的 Twinbound 羽毛（自动创建） |
| `/waystones cooldown <targets> reset all` | 清空该玩家的所有 Waystones 冷却 |
| `/waystones cooldown <targets> reset <id>` | 清空某一项 Waystones 冷却 |

## 配置与进阶

- 配置文件：`config/waystones-common.toml`（服务端配置为准，玩家不要自行修改后上传到服务器）；
- 自定义经验/冷却/条件规则见官方文档：[Warp Rules](https://mods.twelveiterations.com/minecraft/waystones/1.21.1/guides/warp-rules)；
- 全部命令与权限节点：[Commands](https://mods.twelveiterations.com/minecraft/waystones/1.21.1/guides/commands)；
- 官方文档首页：[Waystones Wiki](https://mods.twelveiterations.com/minecraft/waystones/1.21.1/)。

## 与航空学（Sable）的兼容

想把石碑放在**飞艇/物理结构**上？原版 Waystones 不认识 Sable 的物理结构。服务器已安装 **Waystones × Sable** 兼容模组（`waystones-sable`），请确认它在你的 mods 文件夹中。若缺失，石碑在物理结构上不会生成/交互。

## 常见问题

??? question "右键石碑没反应 / 传送列表是空的"
    - 你可能还没**激活**它：第一次右键是激活，再右键才打开列表；
    - 确认必装包中的 `waystones` 与 `balm` 都已安装；
    - 石碑被破坏后传送目的地会失效，需要重新发现或重新放置。

??? question "为什么传送要扣经验？能免费吗？"
    这是服务器设定的「合法传送」规则：传送有经验代价（可配置）。想免费传送，可以：

    - 使用**传送板**（默认免费）；
    - 传送到**全局石碑**（默认免费）；
    - 攒够经验再出发——跨维度固定 27 级，出发前看一眼等级条。

??? question "回城石坏了怎么办？"
    回城石耐久耗尽会损坏消失，重新合成一个即可。给它装上**经验修补**可以边用边修。
