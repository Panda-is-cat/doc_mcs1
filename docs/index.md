---
description: "MC 模组服玩家指南——探索模组、掌握玩法、了解服务器（Minecraft 1.21.1 · NeoForge）。"
tags:
  - 首页
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# MC 模组服指南 📖

<div class="banner-hero" markdown>
![MC 模组服世界横幅](assets/banner.png)
</div>

**探索模组、掌握玩法、了解服务器。** Minecraft 1.21.1 · NeoForge

## 我想做什么？

<div class="grid cards" markdown>

-   🚪 **加入服务器**

    ***

    安装 NeoForge 与必装模组、解决进服问题

    [→ 安装与加入游戏](getting-started/install.md) · [常见问题](getting-started/faq.md)

-   🎮 **了解模组**

    ***

    轻量玩法、辅助工具、科技模组怎么用

    [→ 玩法指南](gameplay/index.md) · [完整模组一览](reference/mod-list.md)

-   🤖 **学习自动化**

    ***

    机械动力入门到第一条生产线

    [→ 玩法路线图](gameplay/index.md) · [机械动力 Create](tech/create.md)

-   🔍 **查找资料**

    ***

    配方、键位、命令、术语速查

    [→ 键位速查](server/keybindings.md) · [命令速查](server/commands.md) · [术语表](reference/glossary.md)

</div>

## 热门专题

| 专题 | 适合 | 入口 |
| --- | --- | --- |
| 🗿 从任意石碑自由穿梭 | 所有玩家 | [传送石碑 Waystones](gameplay/waystones.md) |
| 🎒 让背包自动拾取、进食、熔炼 | 所有玩家 | [精妙背包](gameplay/sophisticated-backpacks.md) |
| 🏭 第一条自动化生产线 | 想学 Create 的人 | [专题教程](tech/first-line.md) |
| 📦 大批量分类存储 | 仓鼠 / 产线玩家 | [储物抽屉](tools/storage-drawers.md) |

## 最近更新

- 2026-11-30 · 文档站 1.1：单站点架构——运维内容并入同一目录树，**顶部 🛠 按钮原地切换页面版本**（取代 /ops/ 子站点）；全页开放评论（[更新日志](changelog/index.md)）
- 2026-11-30 · 文档站 1.0：首页改任务入口、新增玩法路线图、术语表、贡献指南（[更新日志](changelog/index.md)）
- 2026-11-30 · 文档站首发：覆盖服务器全部 30 个模组

## 这是什么 / 怎么读

本文档是**玩家向知识库**，内容来自服务器实装的模组组合（《MC服务器模组列表》），覆盖：

| 部分 | 内容 |
| --- | --- |
| [开始使用](getting-started/install.md) | 安装、加入、FAQ |
| [玩法指南](gameplay/index.md) | 传送、背包、烟花苦力怕等「怎么玩」 |
| [辅助工具](tools/jei.md) | JEI、Jade、待办列表等「怎么查怎么做」 |
| [科技模组](tech/create.md) | Create 与航空学：推荐教程与入门路线 |
| [服务器机制](server/index.md) | 本服与单人不同的规则、机制与速查 |
| [速查资料](reference/mod-list.md) | 模组一览、依赖关系、术语表 |
| [参与贡献](contribute/index.md) | 报告错误、建议修改、提交 PR |

!!! info "服务器环境"
    - **游戏版本**：Minecraft **1.21.1**
    - **模组加载器**：**NeoForge**
    - 优化 / 库 / 兼容类模组无需玩家操作，[仅列出不展开](reference/mod-list.md#optimization)

!!! tip "文档约定"
    - ++ctrl+f++ 是组合键；小键盘按键写作「小键盘 0」
    - 命令以 `/` 开头；`<尖括号>` 需要替换为实际值
    - <span class="tag-required">必装</span> = 缺了进不去；<span class="tag-optional">可选</span> = 缺了也能玩；<span class="tag-server">仅服务端</span> = 玩家不需要安装
    - 每个页面底部都有 **Giscus 讨论区**，登录 GitHub 即可交流

## 顶部 🛠 按钮：运维模式

页面**最上方、明暗模式切换旁边**有一个 **🛠 单图标按钮**（和明暗切换一样大小）：

- **点一下开 / 再点一下关**；状态保存在你浏览器里，下次来还是原样；
- 开启后，**当前页就地切换为维护视角**——配置细节、备份、故障排查、部署等内容直接替换玩家版说明（同一目录树、同一页面，不是另一个站）；
- [服务器机制](server/index.md) 里的配置页、故障排查等都支持；
- **不做任何认证**：玩家点开也完全可以，只是默认关闭，避免信息噪音；
- 图标高亮（橙色）表示运维模式已开启。
