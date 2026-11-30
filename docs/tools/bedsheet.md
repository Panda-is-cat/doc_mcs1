---
description: 床单 BedSheet——Carpet Mod 的 NeoForge 移植，假人 /player 命令与 /tick 加速测试。
tags:
  - 文档
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 🛏️ 床单 BedSheet（假人假命令）

<span class="tag-optional">客户端可选</span> · 辅助工具

| 项目 | 说明 |
| --- | --- |
| 模组 ID | `bedsheet` |
| 分类 | 辅助工具 |
| 提议人 | pic |
| 下载 | [Modrinth](https://modrinth.com/mod/bedsheet) |
| 前置 | 无 |
| 说明 | [Carpet Mod 的非官方 NeoForge 移植](https://github.com/ThinkingStudios/bedsheet) |

## 它是什么

技术玩家的瑞士军刀——**Carpet Mod 的 NeoForge 移植版**。核心能力：

- 🤖 **假人**：生成一个机器人玩家，帮你挂机挖矿、钓鱼、开关门、保持农场运转；
- ⏩ **时间加速**：`/tick warp` 让世界快进，几小时的农场测试压缩到几分钟；
- 📊 **产量统计**：漏斗计数器直接告诉你这台机器每小时产出多少；
- 🔧 **大量规则开关**：活塞能不能推箱子、假人能不能吃食物……全靠 `/carpet` 规则调。

!!! warning "需要 OP 权限"
    假人与 /tick 命令需要**管理员（OP）权限**。普通玩家看这页了解原理即可；想要使用请联系管理员。

## 假人命令 `/player`

| 命令 | 作用 |
| --- | --- |
| `/player <名字> spawn` | 在你所在位置生成假人 |
| `/player <名字> kill` | 移除假人 |
| `/player <名字> attack [once\|continuous\|interval <秒>]` | 左键攻击（once 一次 / continuous 持续 / interval 定时） |
| `/player <名字> use [once\|continuous\|interval <秒>]` | 右键使用（挂机钓鱼、开关门、喂食动物） |
| `/player <名字> move <forward\|backward\|left\|right>` | 持续移动 |
| `/player <名字> look at <x> <y> <z>` | 看向指定坐标 |
| `/player <名字> look north\|south\|east\|west\|up\|down` | 看向指定方向 |
| `/player <你的名字> shadow` | 用一个假人**替代你**继续执行已安排的任务（仅服务器环境） |

!!! example "举个栗子：挂机钓鱼"
    ```
    /player Fisher spawn
    /player Fisher use continuous
    ```
    钓鱼竿举在手上，假人就会自动甩竿收竿。记得提前把钓鱼经验修补好。

## 时间与测试命令

| 命令 | 作用 |
| --- | --- |
| `/tick warp <刻数>` | 世界快进指定刻数（20 刻 = 1 秒） |
| `/tick warp 72000` | 快进 1 个游戏小时（= 3600 秒） |
| `/tick freeze` | 冻结世界刻（调试红石用） |
| `/tick step <刻数>` | 冻结状态下单步前进 |
| `/tick rate <TPS>` | 改变世界 tick 速率（默认 20） |
| `/tick health` | 显示 tick 耗时统计（找卡顿源） |
| `/log <类型>` | 记录 TPS / mobcap / 方块实体等信息到聊天框 |

## 规则设置 `/carpet`

所有 Carpet 规则都通过 `/carpet` 命令查看和修改，例如：

```
/carpet movableBlockEntities true     ← 活塞可以推箱子等方块实体（默认 false）
/carpet <规则名>                       ← 查看当前值
/carpet list                           ← 列出所有规则（视版本支持）
```

完整规则列表见 fabric-carpet 的 [Current Available Settings](https://github.com/gnembon/fabric-carpet/wiki/Current-Available-Settings)——BedSheet 与 carpet 规则基本一致。

!!! danger "反馈 bug 别找错地方"
    BedSheet 是非官方移植，**不要**到 fabric-carpet 仓库反馈 BedSheet 的问题——去 [BedSheet 仓库](https://github.com/ThinkingStudios/bedsheet) 提 issue。用法细节同样以该仓库与 carpet 官方 wiki 为准。

## 漏斗计数器（小贴士）

把一个**漏斗指向不同颜色的羊毛**，就得到一个计数器：每流过 1024 个物品羊毛会「充能」一次，用红石比较器读出数量，配合 `/tick warp` 可以精确测量一小时产出。详见 carpet wiki 的 Hopper Counters 说明。

## 常见问题

??? question "假人被怪打死了怎么办？"
    假人和真人一样会受伤死亡。挖矿挂机请提前清场或给假人备好盾牌；死了用 `/player <名字> spawn` 重新生成即可（背包会保留在……不会，掉落物会掉在地上——该捡还是得捡）。

??? question "假人能吃东西 / 补给吗？"
    配合进食类升级（精妙背包）或手动喂食可以保持假人饥饿值；具体能力取决于 carpet 规则配置，详见上方规则列表链接。
