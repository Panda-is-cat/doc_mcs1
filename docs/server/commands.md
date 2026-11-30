---
description: 本服可用命令速查——Waystones、TodoList、WAY、BedSheet（假人//tick）、WATU 配置命令。
tags:
  - 文档
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 💬 命令速查

本服用得到的命令汇总。标注 🔑 的需要**管理员（OP）权限**；未标注的所有人可用。命令参数中的 `<尖括号>` 表示需要替换，`[方括号]` 表示可省略。

## 传送石碑 Waystones

| 命令 | 权限 | 作用 |
| --- | --- | --- |
| 右键石碑 | 玩家 | 激活石碑 / 打开传送列表 |
| `/waystones activate <targets> <pos>` | 🔑 | 为指定玩家激活某位置的石碑 |
| `/waystones forget <targets> <pos>` | 🔑 | 取消激活 |
| `/waystones forget <targets> all` | 🔑 | 取消该玩家全部激活 |
| `/waystones place <pos> <type> <name>` | 🔑 | 在指定位置放置石碑 |
| `/waystones list <player> [all]` | 🔑 | 列出玩家放置（或全部）的石碑 |
| `/waystones count <player>` | 🔑 | 统计数量 |
| `/waystones gui <player>` | 🔑 | 为某玩家打开传送选择界面 |
| `/waystones twinbound <first> <second>` | 🔑 | 绑定双人 Twinbound 羽毛 |
| `/waystones cooldown <targets> reset <all\|id>` | 🔑 | 重置传送冷却 |

## 待办列表 TodoList

主命令 `/todo`（别名 `/todolist`）：

| 命令 | 权限 | 作用 |
| --- | --- | --- |
| `/todo list [页码]` | 玩家 | 列出待办（分页） |
| `/todo add <内容>` | 玩家 | 添加任务 |
| `/todo done <编号>` | 玩家 | 标记完成 |
| `/todo remove <编号>` | 玩家 | 删除任务 |
| `/todo assign <编号> <玩家>` | 玩家 | 指派给某玩家（团队） |
| `/todo claim <编号>` | 玩家 | 认领任务 |
| `/todo abandon <编号>` | 玩家 | 放弃任务 |
| `/todo …`（项目子命令） | 玩家 | 创建 / 删除 / 选择 / 加星 / 重命名 / 成员管理，详见 `/todo help` |

## WAY: Where Are You?

| 命令 | 权限 | 作用 |
| --- | --- | --- |
| `/way see head true` | 玩家 | **首次使用必做**：开启头像显示 |
| `/way see <选项> <true/false>` | 玩家 | 开关显示项（head / outline / distance / name / self …） |
| `/way focus <颜色\|玩家>` | 玩家 | 只关注某颜色队伍 / 某玩家 |
| `/way focus clear` | 玩家 | 清除关注 |
| `/way opt-out` / `/way opt-in` | 玩家 | 退出 / 加入位置共享 |
| `/way admin seeAll <bool>` | 🔑 | 无视设置看到所有人 |
| `/way admin forceOpt-in <bool>` | 🔑 | 强制全员 opt-in |
| `/way admin disableIfWithin <格数>` | 🔑 | 近距离自动隐藏阈值（默认 3） |
| `/way admin disableIfFurtherThan <格数>` | 🔑 | 远距离自动隐藏阈值（默认 9999） |
| `/way admin colorDistance <bool>` | 🔑 | 距离越远颜色越淡 |
| `/way admin teamColorNoFriendlyFire <bool>` | 🔑 | 同色队伍禁用友军伤害 |
| `/way admin lock see\|color` | 🔑 | 锁定玩家的 see / color 设置 |
| `/way admin modify <玩家> <设置> <值>` | 🔑 | 直接改任意玩家的设置 |
| `/way admin packetUpdateRate <值>` | 🔑 | 调整位置同步频率（风险自负） |

## 床单 BedSheet（假人 / /tick）

BedSheet 是 Carpet Mod 的 NeoForge 移植。以下命令均需 🔑 OP 权限：

| 命令 | 作用 |
| --- | --- |
| `/player <名字> spawn` | 在当前位置生成假人 |
| `/player <名字> kill` | 移除假人 |
| `/player <名字> attack [once\|continuous\|interval <秒>]` | 左键攻击 |
| `/player <名字> use [once\|continuous\|interval <秒>]` | 右键使用 |
| `/player <名字> move <forward\|backward\|left\|right>` | 持续移动 |
| `/player <名字> look at <x> <y> <z>` | 看向坐标 |
| `/player <名字> look north\|south\|east\|west\|up\|down` | 看向方向 |
| `/player <你的名字> shadow` | 假人接管你的任务（仅服务器） |
| `/tick warp <刻数>` | 世界快进（`/tick warp 0` 取消） |
| `/tick freeze` / `/tick step <刻数>` | 冻结 / 单步前进 |
| `/tick rate <TPS>` | 修改 tick 速率 |
| `/tick health` / `/tick entities` | 耗时统计 / 实体耗时 |
| `/carpet <规则名> [值]` | 查看 / 修改 Carpet 规则 |
| `/log <类型>` | 记录 mobcap / TPS / 方块实体等 |

## WATU / CoroUtil 配置命令

| 命令 | 权限 | 作用 |
| --- | --- | --- |
| `/coro config common set watut-server.toml dynamicGuiDontSendConstantGUIUpdates true` | 🔑 | 修复 WATU 界面闪烁 |
| `/coro config common set watut-server.toml dynamicGuiUseOldSimpleGUIVisual true` | 🔑 | 换回 WATU 旧版简单界面动画 |

## 原版常用（顺带一提）

| 命令 | 权限 | 作用 |
| --- | --- | --- |
| `/gamemode <模式> [玩家]` | 🔑 | 切换游戏模式 |
| `/tp <目标> <目的地>` | 🔑 | 传送玩家 |
| `/time set day` | 🔑 | 把时间调到白天 |
| `/weather clear` | 🔑 | 放晴 |
| `/give <玩家> <物品> [数量]` | 🔑 | 给予物品 |
| `/gamerule <规则> <值>` | 🔑 | 游戏规则（如 mobGriefing） |

!!! tip "不确定命令长什么样？"
    游戏内输入 `/` 后按 ++tab++ 可以自动补全；大多数本服模组命令都支持 Tab 补全子命令和参数。
