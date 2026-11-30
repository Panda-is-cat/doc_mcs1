---
description: "故障排查手册——客户端闪退自查、崩溃日志读法、常见冲突矩阵、性能问题定位。"
tags: [服务器机制, 排错]
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 🧯 故障排查

无论你是玩家还是服主，排查问题都从这里开始。

## 玩家：客户端闪退/进不去

1. 确认使用 **NeoForge 1.21.1** 启动；
2. 对照[安装与加入游戏](../getting-started/install.md)确认必装模组齐全、无混入的其他版本模组；
3. 查看崩溃报告：`.minecraft/logs/latest.log` 或 `crash-reports/` 中最新文件，搜索 `Caused by:`；
4. 附上日志到群里/[反馈 Issue](https://github.com/Panda-is-cat/doc_mcs1/issues/new/choose)。

### 客户端常见原因

| 现象 | 原因 | 处理 |
| --- | --- | --- |
| 启动即闪退 | 缺前置 / 模组版本与加载器不符 | 对照必装清单，重装 |
| 进服就断开 | 必装包与服务器不同步 | 更新必装包 |
| Create/飞艇周边闪退 | 与寻路、自动交互、光照重写类 mod 冲突 | 先移除自己加的可疑 mod |
| Chat Heads 异常 | OptiFine 不兼容 / 识别模式 | 不装 OptiFine；设置改 Heuristic only |
| 画面/光影异常 | Iris + 部分光影（已知现象） | 换个光影或关闭 |
| 地形生成相关崩溃 | 地形类 mod 冲突 | 移除自己加的地形 mod |

## 崩溃日志速读（进阶）

在日志中搜索关键词，从下往上读：

| 关键词 | 含义 |
| --- | --- |
| `Caused by:` | 异常根因的起点——大多数问题的答案在这里 |
| `Mixin apply failed` | 该模组与当前版本/其他模组不兼容 |
| `NoSuchMethodError` / `NoSuchFieldError` | 版本不匹配（库太旧/太新） |
| `Ticking entity` / `Ticking block entity` | 某实体/方块实体 tick 时崩 → 它所属模组的问题 |
| `OutOfMemoryError` | 内存不足（物理结构过大、泄漏、堆太小） |
| `Failed to load chunk` | 地形生成类模组问题 |

<div class="ops-only" markdown>

<span class="tag-ops">运维视角</span>

## 通用排查原则

1. **先分清端**：服务端崩溃（控制台报错、服务器掉线）还是客户端崩溃（玩家自己闪退）？
2. **拿日志**：`logs/latest.log`（当前）+ `logs/debug.log`；客户端同。
3. **二分法**：怀疑某模组 → 先在测试服移除/替换，不要直接在生产服「试一下」。
4. **一次只改一个变量**。

## 常见冲突矩阵（本服已知）

| 现象 | 根因 | 处理 |
| --- | --- | --- |
| Create 崩溃/画面异常 | 重写光照渲染引擎的客户端优化 mod 冲突 | 换掉该渲染 mod，或装专用兼容 mod |
| 航空学/物理结构闪退 | 与交互、寻路类客户端模组冲突（自动攻击/寻路） | 移除该类模组 |
| 飞艇异常/不可见 | Sodium 0.8.12+ 需要 Aero 1.3.0+ | 对齐版本 |
| 石碑在飞艇上不能用 | 缺少 waystones-sable 或版本不匹配 | 核对必装压缩包 |
| WATU 界面闪烁 | 动态 GUI 更新过频 | `/coro config common set watut-server.toml dynamicGuiDontSendConstantGUIUpdates true` |
| 地形生成相关崩溃 | noisiumforked 与其他地形类 mod 冲突 | 二选一；与 c2me 兼容良好 |
| Krypton 行为异常 | 用了错误版本的构建 | 保持 krypton-fnp 现有版本 |
| 大量 ModernFix 红色警告 | 模组随意性输出 | 忽略（真崩溃才需处理） |

## 性能问题定位

| 症状 | 可能原因 | 排查 |
| --- | --- | --- |
| TPS 周期性下跌 | 物理结构/大量实体/农场 | `/tick health`（BedSheet）看热点 |
| 内存持续上涨 | All The Leaks 针对的泄漏类型仍在 | 观察 GC 日志；考虑加大堆/排查最近加的模组 |
| 进出游戏慢 | ModernFix 未生效/重复索引 | 检查 modernfix 配置与日志 |
| 区块加载慢 | 地形生成模组冲突 | 检查 noisiumforked 是否报错 |
| 单个玩家卡、其他人正常 | 该玩家客户端问题 | 让其检查按键冲突/额外模组/光影 |

## 例行检查清单（每周）

- [ ] `latest.log` 中 `ERROR` 数量与新增项
- [ ] 内存使用趋势（是否接近上限）
- [ ] 物理结构大小（是否出现超大 `maxBlocksMoved` 占用）
- [ ] 玩家反馈汇总（群聊/Issue）

## 上报模板

向服主/开发者反馈时附上：

```
环境：服务端（生产/测试）｜ Minecraft 1.21.1 · NeoForge <版本>
时间与现象：<何时、什么操作后、多少玩家受影响>
日志摘录：<Caused by 起 20 行>
已尝试：<重启/移除 xx 模组/换配置>
```

</div>
