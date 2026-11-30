---
description: What Are They Up To（WATU）——看见其他玩家在打字、开界面、挂机，需要 CoroUtil。
tags:
  - 文档
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 👀 What Are They Up To？

<span class="tag-required">客户端必装</span> · 辅助工具

| 项目 | 说明 |
| --- | --- |
| 模组 ID | `watut` |
| 分类 | 辅助工具 |
| 提议人 | pic |
| 下载 | [CurseForge](https://www.curseforge.com/minecraft/mc-mods/what-are-they-up-to) · [Modrinth](https://modrinth.com/mod/what-are-they-up-to) |
| 前置 | [CoroUtil](../reference/dependencies.md)（**必须**） |
| 运行位置 | 客户端 + 服务端（本服两端均已安装） |

## 它是什么

让你看见**其他玩家此刻在干嘛**的趣味模组：

- 💬 **正在打字**：头顶冒出打字动画，打字越快动画越快越夸张；
- 🖥️ **打开了界面**：背包/箱子/工作台……能看到一只手在虚拟屏幕上点来点去（看不到背包**内容**）；
- 😴 **挂机超过 5 分钟**：角色直接睡倒在地上，Tab 玩家列表里名字旁出现 **Zz** 标记。

输入命令的内容默认对他人不可见；通知挂机的聊天消息默认关闭。

## 怎么用

**安装即用，没有按键。** 装好之后你就能自然看到其他玩家的状态动画。

每个功能都可以在客户端分别关闭（如果你不想被看到，也可以全部关掉）：

- 打字动画（typing）
- 界面动画（in GUI / dynamic GUI）
- 挂机检测（idle）

!!! warning "必须先装 CoroUtil"
    WATU 依赖 **CoroUtil** 库运行，必装包中已包含。单独下载 WATU 而不装 CoroUtil 会在启动时报错退出。

## 管理员命令（OP）

WATU 的服务端配置由 CoroUtil 的 `/coro` 命令管理。界面动画如果出现**闪烁**，管理员在游戏内或服务器控制台执行：

```
/coro config common set watut-server.toml dynamicGuiDontSendConstantGUIUpdates true
```

若想换回旧的简单界面动画：

```
/coro config common set watut-server.toml dynamicGuiUseOldSimpleGUIVisual true
```

## 隐私说明

- **别人看不到你的背包内容**，只能看到「你在对着一个虚拟界面操作」；
- **输入的指令内容默认隐藏**；
- 不想被看到？客户端把对应功能逐项关掉即可，服务器不会强制开启。

## 常见问题

??? question "其他玩家头上什么都没有？"
    - 确认对方也装了 WATU（双方都装才看得到）；
    - 确认自己没在设置里把全部功能关掉；
    - 远距离玩家不显示属正常（有同步范围限制）。

??? question "界面动画闪烁 / 卡顿"
    按上面的 `/coro config …` 命令调整 GUI 更新频率即可（需要 OP 权限）。普通玩家请把这个反馈给管理员。
