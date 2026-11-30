---
description: "WAY: Where Are You?——按 M 键高亮显示其他玩家的位置、距离与名称，含完整 /way 命令。"
tags:
  - 文档
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 📍 WAY: Where Are You?

<span class="tag-required">客户端必装</span> · 辅助工具

| 项目 | 说明 |
| --- | --- |
| 模组 ID | `way` |
| 分类 | 辅助工具 |
| 提议人 | pic |
| 下载 | [Modrinth](https://modrinth.com/mod/way-where-are-you) |
| 前置 | 无 |
| 运行位置 | 客户端 + 服务端（两端均已安装） |
| MC百科 | [WAY: Where Are You?](https://www.mcmod.cn/class/25455.html) |

## 它是什么

在**多人世界里快速找到队友**的位置：准星方向会高亮显示其他玩家的**头像/轮廓、距离和名字**，隔着山头也能看清 QUE 在哪。默认距离太近（3 格内）或太远（9999 格外）会自动隐藏，不会糊屏。

## 怎么用

| 按键 | 作用 |
| --- | --- |
| ++m++（默认） | 切换 WAY 位置显示（可在「选项 → 控制」中搜索 WAY 修改） |

**第一次使用前，需要在聊天框执行一次：**

```
/way see head true
```

之后准星指向方向的玩家就会显示头像/轮廓等信息。

## 玩家命令

| 命令 | 作用 |
| --- | --- |
| `/way see <选项> <true/false>` | 开关某类显示，例如 `/way see head true`。可选项包括 `head`（头像）、`outline`（轮廓）、`distance`（距离）、`name`（名字）、`self`（显示自己）等，具体以 `/way help` 输出与 Tab 补全为准 |
| `/way focus <颜色>` | 只关注某一种颜色（按计分板队伍颜色分组）的玩家 |
| `/way focus <玩家名>` | 只关注某一个玩家 |
| `/way focus clear` | 清除关注，恢复正常显示所有人 |
| `/way opt-out` | **退出 WAY**：其他人将看不到你的位置 |
| `/way opt-in` | 重新加入 WAY |

!!! note "计分板队伍颜色"
    WAY 用**计分板队伍颜色**区分不同队伍的玩家。本服可以由管理员设置队伍，颜色一致的玩家会以相同颜色高亮——组队挖矿/打仗时很有用。

## 管理员命令（OP）

| 命令 | 作用 |
| --- | --- |
| `/way admin seeAll <true/false>` | 无视个人设置，看到所有人 |
| `/way admin forceOpt-in <true/false>` | 强制所有人保持 opt-in，不允许 opt-out |
| `/way admin disableIfWithin <格数>` | 设置多近距离自动隐藏（默认 3） |
| `/way admin disableIfFurtherThan <格数>` | 设置多远距离自动隐藏（默认 9999） |
| `/way admin colorDistance <true/false>` | 距离越远颜色越淡，直观反映远近 |
| `/way admin teamColorNoFriendlyFire <true/false>` | 同色玩家之间禁用 PvP（团队友伤关闭） |
| `/way admin lock see` / `/way admin lock color` | 锁定玩家的 see / color 设置，禁止自行修改 |
| `/way admin modify <玩家> <设置> <值>` | 直接修改任意玩家的 color / focus / opt-in / opt-out / see 设置 |
| `/way admin packetUpdateRate <值>` | 调整位置数据同步频率——**改动风险自负** |

## 配置个性化

除命令外，WAY 还支持更细致的自定义配置（例如昵称显示、颜色微调等），详见 MC百科的个性化配置教程：<https://www.mcmod.cn/class/25455.html>

## 常见问题

??? question "看不到其他玩家"
    - 先确认对方没有 `/way opt-out`；
    - 再确认自己执行了 `/way see head true`；
    - 检查距离：默认 9999 格外不显示，极远距离正常的；
    - `/way focus` 设置过滤后只看得到关注目标，用 `/way focus clear` 恢复。

??? question "不想被定位怎么办？"
    执行 `/way opt-out` 即可对所有人隐身（管理员除外，见 seeAll / forceOpt-in）。

??? question "进服发现 M 键被占用了"
    「选项 → 控制」搜索 WAY 修改默认键位即可。
