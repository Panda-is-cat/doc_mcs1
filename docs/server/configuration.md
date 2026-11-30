---
description: "服务端配置文件逐项说明——Waystones / Drawers / Sable / WATU 等（维护视角）。"
tags: [服务器机制, 配置]
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: needs-review
comments: true
---

# ⚙️ 配置说明

<div class="player-only" markdown>

本页介绍**服务端配置**，对大多数玩家来说「它存在、本服改过什么」就够了：

- 本服的苦力怕爆炸**不破坏方块**（Creeper Firework 配置）；
- 传送有**经验消耗**：同维度按距离 1 级/100 格，跨维度固定 27 级；传送板与全局石碑免费；
- 储物抽屉单格容量与升级倍率**以服务器配置为准**；
- 航空学飞艇的**最大方块数与蜂蜜胶范围**由服务器设定上限。

!!! info "想看配置的技术细节？"
    点顶部（明暗切换旁边）的 **🛠 图标** 开启运维模式，本页会就地显示完整配置文档。

</div>

<div class="ops-only" markdown>

<span class="tag-ops">运维视角</span>

所有配置位于服务端 `config/` 目录（`.minecraft/config/`），修改后**通常需要重启**生效。修改前先备份（见 [备份与恢复](backup.md)）。

!!! danger "禁止"
    - 把含密钥的配置提交进仓库；
    - 把未测试的配置直接应用到生产服（先上测试服）；
    - 直接照抄网上「通用最优配置」——本服是模组组合，数值要按体量调。

## 配置文件一览

| 文件 | 模组 | 用途 | 玩家可见影响 |
| --- | --- | --- | --- |
| `waystones-common.toml` | Waystones | 传送经验/冷却/全局石碑规则 | 传送消耗、冷却 |
| `storagedrawers-common-v2.toml` | Storage Drawers | 单抽屉容量、升级倍率、功能开关 | 存储规格 |
| `simulated-server.toml` | Sable / 航空学 | 物理结构最大方块数、蜂蜜胶范围 | 飞艇大小上限 |
| （creeper-firework 配置文件） | Creeper Firework | 方块破坏/烟花概率/颜色 | 苦力怕行为 |
| `modernfix.toml` 等 | 各优化模组 | 线程/索引开关 | 无感知 |

> 文件名以实际为准，大版本升级后可能改名。

## 逐项说明

### Waystones（传送规则）

配置核心是 **Warp Rules**（条件 → 效果，按顺序匹配）：

```
[is_not_interdimensional] scaled_add_xp_cost(distance, 0.01)   # 同维度按距离
[is_interdimensional]     add_xp_cost(27)                      # 跨维度固定 27 级
[source_is_warp_plate]    multiply_xp_cost(0)                  # 传送板出发免费
[target_is_global]        multiply_xp_cost(0)                  # 传送到全局石碑免费
[source_is_inventory_button] add_cooldown(inventory_button, 300) # 背包按钮冷却 300 秒
min_xp_cost(0) / max_xp_cost(27)
```

- 修改经验消耗 → 改第一、二行；
- 想让传送免费 → 无条件加 `multiply_xp_cost(0)`（不推荐，破坏平衡）；
- 完整条件语法见官方 [Warp Rules](https://mods.twelveiterations.com/minecraft/waystones/1.21.1/guides/warp-rules)。

管理命令（OP）：`/waystones activate|forget|place|list|gui|twinbound|cooldown …`，详见 [命令速查](commands.md)。

### Creeper Firework（苦力怕）

| 项 | 建议 | 说明 |
| --- | --- | --- |
| 方块破坏 | **关闭** | 无害化的核心承诺 |
| 物品损坏 | 关闭 | 避免误伤掉落物 |
| 烟花概率/外观 | 按服内氛围调整 | 纯表现，不影响平衡 |

!!! note "本服承诺"
    玩家指南写了「苦力怕爆炸不破坏方块」。**改动前务必先公告**，否则会动摇玩家信任。

### Storage Drawers（储物抽屉）

- 单抽屉基础容量与存储升级倍率（默认 2/4/8/16/32×）；
- 可禁用单个升级（例如禁用创造抽屉升级，防滥用）；
- 大多数配置可用 `Configured` 模组**游戏内热重载**；个别需重启。

### Sable / 航空学（物理上限）

`simulated-server.toml`：

- `maxBlocksMoved`：物理结构最大方块数——调大能拼大飞艇，**服务器卡顿/崩溃的主要风险点**；
- `honeyGlueRange`：蜂蜜胶框选最大范围。

> 玩家文档建议过「征得管理员同意再飞主岛」。生产服上调这两个值前，先在测试服压测。

### WATU（界面闪烁修复）

不是配置文件，而是**命令型配置**（CoroUtil），OP 在游戏内或控制台执行：

```
/coro config common set watut-server.toml dynamicGuiDontSendConstantGUIUpdates true
```

回退：`... dynamicGuiUseOldSimpleGUIVisual true`

### Jade（信息显示）

本服服务端已装 Jade——**容器内容、燃料等需要服务端数据的显示才能工作**。卸载服务端 Jade 会让玩家只能看到基础信息，请勿随意卸载。

### JEI（作弊模式）

JEI 作弊模式应只给 OP/创造模式；生存玩家不得获得该权限（原版权限系统控制，本服不单独授予）。

### WAY（位置共享）

管理员命令见 [命令速查](commands.md)。常用：

- `/way admin seeAll true`：演示/活动时临时全员可见；
- `/way admin forceOpt-in true`：禁用 opt-out（活动服用，平时不建议）；
- `/way admin teamColorNoFriendlyFire true`：同色队伍禁友伤。

### tut-core（登录凭证）

仅服务端运行，处理登录凭证与服务器管理。**凭证与配置严禁外传**；轮换流程找服主，本仓库不含任何密钥。

### 优化类模组的说明

- **Krypton Reno**：保持当前版本，不要替换成其他信雅互联前置的构建；
- **ModernFix**：黄色/红色警告可忽略；
- **All The Leaks**：上游停更，暂无替代，保留；
- **noisiumforked**：与 c2me 兼容良好，但本服未装 c2me；加装前先测试。

## 变更流程

1. 测试服修改 + 验证；
2. 备份生产服相关配置；
3. 停机窗口修改并重启；
4. 观察 15 分钟（TPS、内存、玩家反馈）；
5. 在 [更新日志](../changelog/index.md) 记录影响玩家的变更。

</div>
