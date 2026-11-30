---
description: "参与贡献——反馈问题、建议修改、正式投稿，三级贡献流程与评论/反馈规范。"
tags:
  - 贡献
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 🤝 参与贡献

文档能保持准确，靠的是每一位玩家的反馈。不用会 Git，也能参与——总有一级适合你。

## 贡献方式总览

| 等级 | 你做什么 | 需要 GitHub | 入口 |
| --- | --- | --- | --- |
| **一级 · 反馈** | 报告错误/过时内容/缺少内容 | 可不需要 | [提交 Issue](#level-1) |
| **二级 · 建议修改** | 直接在网页上改文字并预览 | 需要 | [编辑此页](#level-2) |
| **三级 · 正式贡献** | Fork → 改 → PR，维护者审核 | 需要 | [正式 PR 流程](#level-3) |

!!! tip "评论 ≠ 反馈 ≠ 贡献"
    每个页面底部都有 **Giscus 评论区**——适合讨论玩法、提问；发现**事实错误**请走 Issue；想**直接改内容**走「编辑此页」。三者各司其职，别让评论区变成错误堆积场。

## 一级 · 反馈问题 {#level-1}

点开仓库 Issue 列表：**<https://github.com/Panda-is-cat/doc_mcs1/issues/new/choose>**

建议按下面格式填写（复制即可）：

```markdown
问题页面：（页面标题 + 链接，例如「传送石碑 Waystones」）
问题类型：内容错误 / 内容过时 / 表达不清 / 缺少内容 / 图片失效
问题描述：（具体哪里不对）
建议修改：（你认为应该怎么写，可选）
适用版本：Minecraft 1.21.1 · NeoForge（默认即可）
截图（可选）
```

!!! note "完全匿名反馈"
    如果你没有 GitHub 账号，可以在服务器交流群直接 @ 维护者，或发送以上格式的私信。匿名反馈**无法用于账号类操作**（封禁、权限），也请理解维护者无法一一确认身份。

## 二级 · 在网页上建议修改 {#level-2}

每个页面右上角有 **「编辑此页」** 图标（铅笔），点击后：

1. GitHub 打开对应 Markdown 文件（需要登录，没有账号会引导注册）；
2. 直接在网页里改；
3. 下方「Commit changes」→ 选择 **Create a new branch for this commit and start a pull request**；
4. 提交 PR，等待维护者审核合并后自动发布。

!!! warning "别改这些地方"
    - 不要动 `docs/` 之外的结构性文件（除非你知道自己在做什么）；
    - 配方/数值请标注来源（JEI 截图或官方 Wiki 链接）；
    - 图片不要用未授权的素材。

## 三级 · 正式贡献 {#level-3}

1. **Fork** 本仓库；
2. 新建分支：`git checkout -b docs/your-topic`；
3. 本地预览：`pip install zensical && zensical serve`；
4. 提交并推送；
5. 发起 **Pull Request**，描述中写清楚：**适用版本（1.21.1 NeoForge）、修改原因、是否经游戏内验证**；
6. 维护者按 CI（自动构建）+ 人工（游戏内容准确性）审核后合并；
7. 自动部署到 GitHub Pages。

### 专题教程模板

新教程建议遵循统一结构（参考示例：[第一条生产线](../tech/first-line.md)）：

```markdown
---
description: "一句话说清本教程目标"
tags: [玩法, 自动化]
mc_version: "1.21.1"
last_verified: YYYY-MM-DD
doc_status: draft   # 验证通过后改为 verified
comments: true
---

# 标题（动词开头，例如「建立你的第一条……」）

难度 / 阶段 / 类型 / 预计耗时 / 前置

01 · 目标          最终你会拥有什么
02 · 为什么         解决什么问题
03 · 前置知识       动手前需要知道什么
04 · 实现思路       mermaid 或结构图
05 · 核心步骤       只讲必要操作
06 · 常见问题       折叠问答
07 · 下一步         链接到后续教程
```

## 页面元数据规范

重要页面使用统一 Front Matter，便于维护与统计：

```yaml
---
description: 页面一句话描述
tags: [轻量玩法, 传送]
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified     # draft / needs-review / verified / outdated / archived
comments: true           # 全站页面均开启 Giscus 评论
---
```

状态含义：

| 状态 | 含义 |
| --- | --- |
| `draft` | 草稿，内容未经游戏内验证 |
| `needs-review` | 等待审核 |
| `verified` | 已在本服验证 |
| `outdated` | 可能过时（版本更新后常见） |
| `archived` | 已归档，仅作历史参考 |

## 评论与讨论（Giscus）

每个页面底部都已接入 [Giscus](https://giscus.app/)（基于 GitHub Discussions）：

- 需要 **GitHub 登录**后才能评论；
- 页面与 Discussion 按 **`pathname`** 关联——改页面路径会丢失评论关联，改动前请想好；
- 评论已**全局启用**（全站 `comments: true`）：每个页面底部都是可用的 Giscus 讨论区（评论分类：`General`）；
- 配置位于 `overrides/partials/comments.html`（`data-repo-id` / `data-category-id` 均已填写）；仓库需保持 Discussions 开启、giscus App 安装有效。

### 更换评论分类 / 重新配置

1. 确认仓库 Discussions 处于开启状态（Settings → General → Features）；
2. 确认 [giscus GitHub App](https://github.com/apps/giscus) 仍安装在本仓库——报错「giscus is not installed on this repository」就是它掉了；
3. 打开 <https://giscus.app/zh-CN>，填仓库名与目标分类，生成配置；
4. 把生成的 `data-category`、`data-category-id` 替换 `overrides/partials/comments.html` 中的 `giscus_category` / `giscus_category_id` 两处（`data-repo-id` 不用动）；
5. 提交并部署。

> 若评论区整体消失或报错，优先检查：Discussions 是否被关闭、giscus App 是否被卸载、分类是否被删除。

### 匿名身份方案（设计说明）

真正的匿名身份无法跨设备识别，且容易被伪造。如果未来需要「区分不同匿名访客」，可以：

1. 浏览器首次访问时生成随机访客 ID（如 `A7F2`）存入 `localStorage`；
2. 显示为「匿名玩家 #A7F2」；
3. 同一浏览器再次提交继续使用原 ID；清除数据/换设备 = 新用户。

!!! danger "这不是身份认证"
    该方案仅用于**展示区分**，不能用于封禁/权限/信任评级；如需防垃圾，必须配合限流、验证码或人工审核。现阶段建议：**评论走 GitHub 登录，反馈走 Issue 模板，匿名用户直接在群里联系维护者**。

## 维护与部署

- CI：PR 触发 `zensical build --clean` 构建检查（见 README 中的工作流）；不合并未通过构建的 PR；
- 内容准确性由维护者人工审核（配方、版本、截图）；
- 合并到 `main` 后自动部署到 GitHub Pages（单站点，`/doc_mcs1/`）；
- 服务器模组大版本更新时，维护者会批量检查 `last_verified` 超过 6 个月的页面。
