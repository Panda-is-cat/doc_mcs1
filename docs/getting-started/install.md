---
description: 如何安装 NeoForge 1.21.1 与客户端必装模组包，加入 MC 模组服。
tags:
  - 文档
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 安装与加入游戏

## 环境要求

| 项目 | 要求 |
| --- | --- |
| 游戏版本 | Minecraft **1.21.1**（Java 版） |
| 模组加载器 | **NeoForge** 1.21.1（与服务器一致） |
| 模组来源 | 见每个模组页面底部的下载链接（多为 Modrinth / CurseForge） |
| 操作系统 | Windows / macOS / Linux 均可 |

!!! warning "别用错加载器"
    本服务器使用 **NeoForge**。Fabric / Quilt / Forge 版本的模组**不能**混用。下载模组时请确认选择 **1.21.1 + NeoForge（或 Forge）** 的文件，Forge 与 NeoForge 的 1.21.1 模组之间大多也不互通，优先选择 NeoForge 版。

## 第一步：安装 NeoForge

1. 打开 [NeoForge 官网](https://neoforged.net/)，选择 1.21.1 的最新版本；
2. 下载 **Installer**（安装器），运行后选择「Install client」；
3. 启动器里会多出一个 NeoForge 1.21.1 的游戏版本，用它启动一次游戏，生成 `mods` 文件夹。

??? tip "找不到 mods 文件夹？"
    - Windows：`%APPDATA%\.minecraft\mods`
    - macOS：`~/Library/Application Support/minecraft/mods`
    - Linux：`~/.minecraft/mods`

    启动器如果使用自定义版本隔离，mods 文件夹在该版本目录下。

## 第二步：安装必装模组

服务器已提供**客户端必装压缩包**（每个大版本一份），解压后把里面的 `.jar` 全部放进 `mods` 文件夹即可。

必装模组清单（共 20 个，含前置与库）：

| 模组 | 作用 | 前置 |
| --- | --- | --- |
| [机械动力 Create](../tech/create.md) | 自动化科技 | — |
| [机械动力：航空学](../tech/aeronautics.md) | 物理载具/飞行器 | Sable、Create |
| [烟花苦力怕](../gameplay/creeper-firework.md) | 苦力怕无害化 | — |
| [传送石碑 Waystones](../gameplay/waystones.md) | 传送网络 | Balm |
| [精妙背包](../gameplay/sophisticated-backpacks.md) | 背包与升级 | Sophisticated Core |
| [JEI](../tools/jei.md) | 配方查看 | — |
| [待办列表](../tools/todolist.md) | 游戏内待办 | — |
| [What Are They Up To](../tools/what-are-they-up-to.md) | 看见其他玩家状态 | CoroUtil |
| [Chat Heads](../tools/chat-heads.md) | 聊天头像 | — |
| [WAY: Where Are You?](../tools/way.md) | 定位其他玩家 | — |
| [储物抽屉](../tools/storage-drawers.md) | 大批量堆叠存储 | — |
| Krypton Reno | 网络优化 | — |
| debugify-reforge | Bug 修复 | — |
| Balm | 库（Waystones / TrashSlot 前置） | — |
| Curios | 库（饰品栏，背包可穿在背上） | — |
| CoroUtil | 库（WATU 前置） | — |
| Sophisticated Core | 库（精妙系列前置） | — |
| Sable | 库（航空学物理引擎） | — |
| saddlebackport | 鞍的新配方回归 1.21.1，安装即生效 | — |
| Waystones × Sable | 修复 Waystones 与航空学冲突 | Waystones、Sable |

## 第三步：可选模组（按需安装）

这些模组不装也能进服，缺了不影响游玩，喜欢再装：

| 模组 | 作用 |
| --- | --- |
| [玉 Jade](../tools/jade.md) | 准星指向方块/生物的信息显示 |
| [垃圾槽 TrashSlot](../tools/trashslot.md) | 背包右下角删除物品的槽位 |
| [PatPat](../gameplay/patpat.md) | ++shift++ + 右键摸头任何生物 |
| [床单 BedSheet](../tools/bedsheet.md) | 假人 & Carpet 技术测试命令 |
| 锂 Lithium | 游戏逻辑优化 |
| 现代化修复 ModernFix | 修复已知 Bug，全面优化 |
| 铁氧体磁芯 FerriteCore | 内存占用优化 |
| All The Leaks | 内存泄漏修复（上游已停更但仍有效） |
| noisiumforked | 地形生成优化 |

??? note "仅服务端模组（玩家无需安装）"
    - **tut-core**：登录凭证与服务器管理，仅服务端运行，玩家**不需要**也无法感知它的存在。

## 第四步：启动并加入

1. 用 **NeoForge 1.21.1** 启动游戏；
2. 进入多人游戏，添加服务器地址（向管理员获取）；
3. 能看到服务器列表并进入即成功。

!!! tip "保持与服务器一致"
    服务器更新模组后，你也需要在必装包中同步更新。长期不进服的话，进服前先问一句「必装包有没有更新」。

## 版本与下载

每个模组的具体版本号由运维在模组列表表格中填写并随必装包发布；本指南各页面附有模组官网/Modrinth/CurseForge 链接，可直接获取 1.21.1 NeoForge 版本。

遇到问题？看 [常见问题（FAQ）](faq.md)。
