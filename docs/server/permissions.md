---
description: "权限管理——哪些命令需要 OP、管理场景剧本、tut-core 凭证原则（双视角）。"
tags: [服务器机制, 权限]
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 🔑 权限管理

## 玩家视角：哪些事我做不了？

| 能力 | 需要权限 | 说明 |
| --- | --- | --- |
| 传送、背包、JEI、待办列表…… | 否 | 正常游玩不需要任何 OP |
| 管理员命令（`/way admin`、`/waystones place`、`/player`、`/tick`） | 是（OP） | 普通玩家无法执行，也不要申请 |
| 假人（BedSheet） | 是（OP） | 有需要时向服主申请 |
| JEI 作弊模式 | 是（OP/创造） | 生存模式不可用 |
| 修改服务器配置 | 是（OP） | 不得自行修改后求服务器「适配」 |

## 玩家视角：常见场景

- **「我想开个假人挖菜」** → 群里找服主，说明地点与用途（见下方剧本）；
- **「为什么我看不到 /way admin ？」** → 正常，普通玩家没有该命令；
- **「谁有 OP？」** → 服主与值班管理员；滥用 OP 请向服主举报。

<div class="ops-only" markdown>

<span class="tag-ops">运维视角</span>

## 权限原则

1. **最小权限**：够用就行；能只给一条命令就不给整组 OP；
2. **可审计**：给谁、什么时候、原因，记在群公告/管理记录里；
3. **不共享**：管理账号不共用，控制台密码不写进任何文档与群公告。

## 授权方式

本服使用原版 OP 机制（`ops.json`），级别 4（全部权限）。需要给特定玩家**部分**管理能力时，优先用：

- Waystones：`/way admin …`（可只临时开放，活动后关闭）；
- BedSheet：`/player …`、`/tick …`（谨慎授予）；
- 原版 `/gamemode`、`/tp` 等没有细分权限——要么能玩要么不能。

!!! note "需要细分权限怎么办"
    本服未安装 LuckPerms 等权限插件；确有「只允许 /tp」这类需求时，先评估是否安装权限模组，或用**共享管理账号**（风险自担）——并记录在案。

## 各模组管理权限速览

| 模组 | 命令 | 风险 | 建议 |
| --- | --- | --- | --- |
| Waystones | `/waystones place/activate/forget/gui/cooldown …` | 中：可替玩家传送、删除其激活 | 仅服主与值班管理员 |
| WAY | `/way admin seeAll/forceOpt-in/modify …` | 中：可无视 opt-out | 活动/演示临时开，随后恢复 |
| BedSheet | `/player <名> spawn/use/attack …` | 高：假人可刷物资 | 仅测试/玩家申请挂机点时 |
| BedSheet | `/tick warp/freeze/rate` | 高：可卡死服务器 | 仅服主 |
| WATU | `/coro config common set …` | 低 | 值班管理员可用 |
| JEI | 作弊模式 | 中：等同 /give | 不向生存玩家授予 |
| tut-core | 服务器内部凭证 | **高** | 仅服主持有，不建档 |
| 原版 | `/op` `/deop` | 高 | 仅服主 |

## tut-core 凭证

- 登录凭证由 tut-core 在服务端校验，客户端不持有；
- 凭证配置**不入库、不入文档**；泄露立即找服主轮换；
- 玩家反馈「进服提示登录失败」时，优先检查：客户端是否装了**伪造模组**、网络代理、服务器是否完成维护——不是玩家操作问题。

## 管理操作审计建议

- 控制台命令日志会进入 `logs/latest.log`（保留期建议 ≥ 30 天）；
- 「谁拉了谁进来」「谁改了配置」通过群公告 + Issue 记录即可，无需额外系统。

## 临时管理场景剧本

??? example "活动演示（如飞艇表演）"
    1. 提前：`/way admin seeAll true`（全员可见队友位置）；
    2. 活动后：`/way admin seeAll false`；
    3. 核对 `ops.json` 与配置，确保没有遗留的临时开关。

??? example "排查玩家疑似卡服"
    1. 让其别动，观察 TPS（`/tick health` 或 Spark）；
    2. 若为其个人行为（大量实体/物理结构），私聊引导拆除；
    3. 必要时临时 `/gamemode spectator`，而不是直接踢人（除非严重影响其他玩家）。

??? example "玩家申请假人挂机"
    1. 确认用途（菜地？钓鱼？）与地点是否安全；
    2. `/player <固定名> spawn`，告知假人名（建议 `挂机-<玩家名>`）；
    3. 定期检查假人是否卡死；玩家离开后 `/player <名> kill`。

</div>
