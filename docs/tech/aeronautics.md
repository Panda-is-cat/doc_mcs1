---
description: 机械动力：航空学 Create Aeronautics——Sable 物理引擎上的飞艇与载具，推荐教程与入门路线。
tags:
  - 文档
mc_version: "1.21.1"
last_verified: 2026-11-22
doc_status: verified
comments: true
---

# 🎈 机械动力：航空学 Create Aeronautics

<span class="tag-required">客户端必装</span> · 科技

| 项目 | 说明 |
| --- | --- |
| 模组 ID | `create_aeronautics`（依赖 `sable` + `create`） |
| 分类 | 科技（物理 / 载具） |
| 提议人 | pic |
| 下载 | [Modrinth](https://modrinth.com/mod/create-aeronautics) |
| 前置 | [Sable](../reference/dependencies.md)、[Create](create.md) |
| 运行位置 | 客户端 + 服务端 |

## 这是什么

在 Create 之上，用 **Sable 物理引擎**把你搭的方块结构变成**真的能动的物理实体**：热气球、螺旋桨飞机、汽车、卡车，甚至可移动的浮空岛。核心卖点不是「能飞」，而是**亲手造一台真的飞行器**——从龙骨到蒙皮完全自己盖。

三大内容板块：**物理模拟**（装配工具与红石组件）、**航空学**（热气推动力、螺旋桨推进、魔法浮空石）、**越野**（轮形部件做陆地载具）。

!!! note "体量说明"
    航空学上手曲线比 Create 更陡（它假设你已经会用 Create）。本指南同样只给出**精选推荐教程**。

## 推荐教程

按推荐顺序：

1. **MC百科 · 机械动力：航空学（Create Aeronautics）** —— 中文词条：物品表、教程列表、兼容性说明
   <https://www.mcmod.cn/class/26350.html>
2. **航空学基础教程①：快速入门**（MC百科）—— 手把手做出第一台能跑的车，1.21.1 / Aeronautics 1.0.4 适用
   <https://www.mcmod.cn/post/6250.html>
3. **Create Aeronautics（Modrinth）** —— 下载与版本说明（注意 1.21.1 的版本兼容要求）
   <https://modrinth.com/mod/create-aeronautics>
4. **哔哩哔哩搜索「航空学 教程」** —— 视频演示组装过程与飞行效果，跟看一两期基础篇即可上手
5. 前置模组 **Sable** 的说明（物理引擎本身无需深究，会用装配工具即可）
   <https://modrinth.com/mod/sable>

## 进服后的第一台载具（入门路线）

1. 先确保 **Create 基础**没问题（见 [Create 入门](create.md)），尤其是**旋转轴承**这类部件；
2. 合成/找到**飞行员护目镜**（Pilot's Goggles）——包含工程师护目镜的功能，还会显示航空学专属信息；
3. 用**强力胶 / 蜂蜜胶**框选区域组装成物理结构：
    - 强力胶粘住要物理化的部分；
    - 在结构上放**物理组装器**并右键拉到最上方完成组装；
4. 小机器先行：先做一台**四轮车**（强力胶粘轮胎 + 动力轴承 + 转向舵），感受物理；
5. 再上飞艇：热气球/螺旋桨推进 + 浮空石升力，参考入门教程①；
6. **调高物理上限**（可选、谨慎）：`config/simulated-server.toml` 中的 `maxBlocksMoved`（最大物理化方块数）和 `honeyGlueRange`（蜂蜜胶框选最大范围）——**别调太高，服务器会炸**；想飞主岛那么大的结构，请先征得管理员同意。

## 兼容性与注意事项

- ⚠ **可能和涉及交互、寻路的模组冲突**（自动攻击/寻路/交互类客户端模组），闪退请先移除这类模组；
- **Sodium 0.8.12+** 需要 Aeronautics **1.3.0+** 才能兼容；
- **Iris 光影**加载部分光影会出现视觉问题，属已知现象；
- Create 与**重写光照渲染引擎**的优化模组冲突，一般有专用兼容 mod（例如 Sable 专用：<https://www.curseforge.com/minecraft/mc-mods/scalable-lux-x-sable-compat>）；
- 想在飞艇上装**传送石碑**：服务器已装 [Waystones × Sable](../gameplay/waystones.md) 兼容模组；
- 涉及大量物理运算，大型飞艇对服务器性能有影响——**建造请征得管理员同意，测试请选空旷区域**。

!!! tip "思索（Ponder）就是内置教程"
    航空学的每个物品都有**思索动画**（手持物品查看思索动画），官方把完整引导直接做进了游戏里——遇到不认识的零件，先思索一下。
