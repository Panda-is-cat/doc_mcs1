---
description: "故障排查手册——崩溃日志读法、常见冲突矩阵、性能问题定位路径。"
tags:
  - 运维
  - 排错
mc_version: "1.21.1"
last_verified: 2026-11-22
doc_status: verified
---

# 🧯 故障排查

## 排查总原则

1. **先分清端**：服务端崩溃（控制台报错、服务器掉线）还是客户端崩溃（玩家自己闪退）？
2. **拿日志**：`logs/latest.log`（当前）+ `logs/debug.log`；客户端同。
3. **二分法**：怀疑某模组 → 先在测试服移除/替换，不要直接在生产服「试一下」。
4. **一次只改一个变量**。

## 崩溃日志速读

在日志中搜索关键词，从下往上读：

| 关键词 | 含义 |
| --- | --- |
| `Caused by:` | 异常根因的起点——大多数问题的答案在这里 |
| `Mixin apply failed` | 某个 mixin 注入失败 → 该模组与当前版本/其他模组不兼容 |
| `NoSuchMethodError` / `NoSuchFieldError` | 版本不匹配（库太旧/太新） |
| `Ticking entity` / `Ticking block entity` | 某实体/方块实体 tick 时崩 → 它所属模组的问题 |
| `OutOfMemoryError` | 内存不足（物理结构过大、泄漏、堆太小） |
| `Failed to load chunk` | 地形生成类模组问题（noisiumforked/c2me/世界） |

## 常见冲突矩阵（本服已知）

| 现象 | 根因 | 处理 |
| --- | --- | --- |
| Create 崩溃/画面异常 | 重写光照渲染引擎的客户端优化 mod 冲突 | 换掉该渲染 mod，或装专用兼容 mod |
| 航空学/物理结构闪退 | 与交互、寻路类客户端模组冲突（自动攻击/寻路） | 移除该类模组 |
| 飞艇异常/不可见 | Sodium 0.8.12+ 需要 Aero 1.3.0+ | 对齐版本 |
| Iris 光影画面问题 | 已知现象 | 提示玩家关光影 |
| 石碑在飞艇上不能用 | 缺少 waystones-sable 或版本不匹配 | 核对必装压缩包 |
| Chat Heads 头像错位/崩溃 | 新版 OptiFine 不兼容 | 不安装 OptiFine；识别模式改 Heuristic only |
| 背包偶尔刷精英怪背包 | 模组特性（也许可配置） | 属预期行为 |
| WATU 界面闪烁 | 动态 GUI 更新过频 | `/coro config … dynamicGuiDontSendConstantGUIUpdates true` |
| 地形生成相关崩溃 | noisiumforked 与其他地形类 mod 冲突 | 二选一；与 c2me 兼容良好 |
| Krypton 行为异常 | 用了错误版本的构建 | 保持 krypton-fnp 现有版本 |
| 大量 ModernFix 红色警告 | 模组随意性输出 | 忽略（真崩溃才需处理） |

## 性能问题定位

| 症状 | 可能原因 | 排查 |
| --- | --- | --- |
| TPS 周期性下跌 | 物理结构/大量实体/农场 | `/tick health`（BedSheet）看热点；`/spark`（如装）剖析 |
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
