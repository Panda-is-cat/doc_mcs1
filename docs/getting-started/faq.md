---
description: 安装失败、进不去、冲突闪退等常见问题的排查方法。
tags:
  - 文档
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 常见问题（FAQ）

## 进服相关

??? question "进服提示缺少模组 / 版本不匹配 / 直接闪退"
    99% 是**必装模组缺失或版本不对**：

    1. 检查是否使用 **NeoForge 1.21.1**（不是 Fabric / Quilt / Forge）启动；
    2. 对照 [安装与加入游戏](install.md) 的必装清单，确认每个 `.jar` 都在 `mods` 文件夹里；
    3. 是否混入了其他版本（如 1.20.1、1.21.2+）或其他加载器的 `.jar`；
    4. 是否混入了必装包之外、与服务器冲突的模组——先移走排查，再逐个加回。

??? question "提示缺少前置（Balm / CoroUtil / Sophisticated Core / Sable…）"
    前置模组必须**和对应模组一起**安装，且版本需匹配：

    | 前置 | 为谁服务 |
    | --- | --- |
    | Balm | Waystones、TrashSlot |
    | Sophisticated Core | 精妙背包 |
    | CoroUtil | What Are They Up To |
    | Sable | 机械动力：航空学（物理引擎） |
    | Curios | 饰品栏；让背包穿在背上 |

    「客户端必装压缩包」中已包含全部前置，直接用最新压缩包即可。详见 [前置与依赖关系](../reference/dependencies.md)。

??? question "游戏能进，但一加入服务器就断开 / 超时"
    1. 检查网络与服务器地址（向管理员确认地址和端口）；
    2. 确认你加出的是 **1.21.1 NeoForge**，且必装模组与服务器版本一致；
    3. 关闭会拦截连接的加速器/代理后再试。

## 崩溃与冲突

??? question "装了 Create 后崩溃 / 画面闪烁 / 光影异常"
    机械动力与其他模组冲突最多的一类是**重写光照渲染引擎**的优化类客户端模组（如某些 Sodium 附属）。请二选一：

    - 换掉产生冲突的光照渲染优化模组；或
    - 安装对应的**专用兼容模组**（例如 Sable × Scalable Lux 的兼容模组 <https://www.curseforge.com/minecraft/mc-mods/scalable-lux-x-sable-compat>）。

    本服的优化类模组均经过兼容性筛选，不要随意加入清单之外的渲染优化模组。

??? question "机械动力：航空学 提示与某个模组冲突"
    航空学（及 Sable 物理引擎）**可能和涉及交互、寻路的模组冲突**（例如自动攻击、自动寻路、自动交互类客户端模组）。如果闪退，请先移除这类模组再试。

    另外已知的兼容说明：

    - **Sodium 0.8.12+** 需要 Aeronautics **1.3.0+** 才能正常兼容；
    - **Iris 光影** 加载部分光影时会出现视觉问题，属于已知现象。

??? question "传送石碑放在飞艇 / 物理结构上不工作"
    这是正常的不兼容：Waystones 无法识别 Sable 的物理结构。服务器已安装 **Waystones × Sable 兼容模组**（waystones-sable），请确认它在你的 `mods` 里；若缺失请联系管理员更新必装包。

??? question "烟花苦力怕看起来没生效 / 苦力怕还是炸了方块"
    - 检查必装包里的 creeper-firework 是否安装成功（主菜单「模组列表」里能看到）；
    - 烟花的**出现概率、是否破坏方块**都是可配置的，默认就可能含有一定的随机性；
    - 本模组**不兼容「苦力怕革新」类模组**，如果装了请移除。

??? question "装了 WAY 之后第一次用什么都没显示"
    首次使用需要在聊天框执行一次：

    ```
    /way see head true
    ```

    详见 [WAY: Where Are You?](../tools/way.md)。

## 配置与性能

??? question "ModernFix 刷一大堆黄色/红色警告，是不是坏了？"
    不是。ModernFix 经常报**无关紧要的警告**，不影响游戏运行，忽略即可；只有真正崩溃时才需要完整日志。

??? question "All The Leaks 还能装吗？"
    能。它**似乎已过时**（上游不再更新），但目前**没有替代品**，继续服役，装着即可。

??? question "Krypton Reno 怎么不更新了？"
    上次更新约 10 个月前，开发组只跟进最新版本；原版 Krypton 是 Fabric 模组，本服使用 NeoForge 移植（Krypton Reno / krypton-fnp），请保持现有版本，不要替换成其他信雅互联前置的版本。

??? question "地图地形生成很卡 / 噪音生成相关"
    noisiumforked 用于优化地形生成性能；地形生成类模组之间需要测试兼容性（本服与 **c2me** 兼容性良好，但本服默认未安装 c2me）。如自己加装地形类 mod，请先问管理员。

??? question "精妙背包里的东西被别人用了 / 附近有背着背包的精英怪"
    - 背包放在世界里时，**其他玩家可以打开**，像箱子一样使用；
    - 背包装进 Curios 背部槽后只有你能打开；
    - 精英怪**偶尔会刷出背着背包**，属于正常掉落来源（模组自带功能，也许可配置）。

## 信息显示类

??? question "Jade / JEI 看不到东西、按键没反应"
    - **Jade**：默认键位全在**小键盘**上（小键盘 0–5），笔记本没有小键盘时，去「选项 → 控制 → Jade」改键；
    - **JEI**：物品栏被隐藏了？按 ++ctrl+o++ 切换显示；
    - **JEI 配方对不上**：本服是 1.21.1，配方以服务器数据包/模组数据为准，JEI 能正确显示；
    - **WATU**：界面闪烁或动画异常，管理员可执行 `/coro config common set watut-server.toml dynamicGuiDontSendConstantGUIUpdates true`（见 [What Are They Up To](../tools/what-are-they-up-to.md)）。

??? question "聊天头像显示的人不对"
    Chat Heads 识别聊天发送者失败时，把发送者识别模式改为 **Heuristic only**（设置里可选）。注意这可能把某些消息的头像弄错，这是已知代价。另：Chat Heads **不兼容较新版本的 OptiFine**，请使用本服推荐的优化方案。

## 文档本身

??? question "顶部那个 🛠 按钮是做什么的？"
    那是本站的 **运维模式开关**（和明暗模式切换在一起）：

    - **点一下开启**：当前页面就地切换为**维护视角**——配置细节、备份、排错、部署等技术内容替换掉玩家版说明（同一目录树、同一页面）；
    - **再点一下关闭**：切回玩家视角，状态保存在你的浏览器里；
    - **不做任何认证**：玩家点开也完全可以，只是默认关闭，避免刷屏；
    - 图标变橙色 = 已开启。想找维护内容，去 [服务器机制](../server/index.md) 对应页面后再开开关即可。

??? question "页面底部的「讨论」区能用吗？"
    每个页面都有评论区（基于 GitHub Discussions 的 giscus），需要 **GitHub 账号**登录后才能发言。页面与讨论按路径关联；遇到 bug 或错误内容，优先用 [Issue](https://github.com/Panda-is-cat/doc_mcs1/issues/new/choose) 反馈。

## 求助渠道

1. 先翻本文档对应章节；
2. 再问服务器群 / 管理员，附上 **最新的 `latest.log`**（`.minecraft/logs/latest.log`）；
3. 反馈时请说明：**你装了哪些模组、版本是什么**——清单之外的额外模组往往是问题根源。
