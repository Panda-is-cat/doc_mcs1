---
description: 前置与依赖关系图：哪些模组依赖哪些库，装了之后能获得什么能力。
tags:
  - 文档
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 🔗 前置与依赖关系

大部分报错都是「装了模组，没装前置」造成的。本页用一张图说明服务器模组的依赖链，并按层次列出。

## 依赖关系图

```mermaid
graph LR
    subgraph 库["库 / 前置"]
        Balm[Balm]
        Core[Sophisticated Core]
        Coro[CoroUtil]
        Sable[Sable<br/>物理引擎]
        Curios[Curios<br/>饰品栏]
    end

    subgraph 功能["功能模组"]
        Waystones[Waystones<br/>传送石碑]
        TrashSlot[TrashSlot<br/>垃圾槽]
        SB[Sophisticated Backpacks<br/>精妙背包]
        WATU[What Are They Up To]
        Create[Create<br/>机械动力]
        Aero[Create Aeronautics<br/>航空学]
        WSCompat[Waystones × Sable<br/>兼容]
    end

    Balm --> Waystones
    Balm --> TrashSlot
    Core --> SB
    Coro --> WATU
    Sable --> Aero
    Create --> Aero
    Sable --> WSCompat
    Waystones --> WSCompat
    Curios -. 可选联动 .-> SB

    classDef lib fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20;
    classDef mod fill:#fff8e1,stroke:#f57f17,color:#6d4c00;
    class Balm,Core,Coro,Sable,Curios lib;
    class Waystones,TrashSlot,SB,WATU,Create,Aero,WSCompat mod;
```

## 分层说明

### 第一层：库 / 前置

| 库 | 谁需要它 | 说明 |
| --- | --- | --- |
| **Balm** | Waystones、TrashSlot | 跨加载器抽象层，没它两个模组都无法启动 |
| **Sophisticated Core** | Sophisticated Backpacks | 精妙系列（Backpacks / Storage）的共同核心 |
| **CoroUtil** | What Are They Up To | Corosus 的工具库，WATU 的数据同步依赖它 |
| **Sable** | 机械动力：航空学 | 基于 Rapier 的物理引擎，把方块结构变成物理实体 |
| **Curios** | 精妙背包（可选联动） | 饰品栏 API；装了背包才能穿在背上、鞘翅与背包同时佩戴 |

### 第二层：依赖功能模组

- **Waystones ← Balm**：传送石碑；
- **TrashSlot ← Balm**：垃圾槽；
- **精妙背包 ← Sophisticated Core**：背包本体；
- **WATU ← CoroUtil**：看见其他玩家状态；
- **航空学 ← Sable + Create**：物理引擎 + 机械动力本体；
- **Waystones × Sable ← Waystones + Sable**：把石碑放到物理结构/飞艇上。

### 第三层：可选联动

| 联动 | 效果 |
| --- | --- |
| Curios × 精妙背包 | 背包穿在背上，++b++ 随时打开 |
| Curios × 鞘翅 | 背包与鞘翅同时佩戴（不再互斥） |
| Waystones × 航空学（waystones-sable） | 石碑可放置于物理结构 |
| JEI × Jade | 小键盘 ++3++ / ++4++ 直接看准星目标的配方与用途 |

## 安装顺序建议

1. 先装 NeoForge 1.21.1；
2. 解压**必装压缩包**（已包含正确版本的库与功能模组，顺序无关紧要）；
3. 想装可选模组（Jade、TrashSlot、BedSheet 等）时，确认它们的前置也在包内；
4. 进游戏检查主菜单 →「模组」列表，确认无红字缺失。

!!! danger "不要单独升级某一个模组"
    库的版本必须和功能模组匹配。例如 Sable 升级后，航空学与 waystones-sable 也要同步升级——必装压缩包永远是**一整套一起发布**的，单独升级是崩溃的常见原因。
