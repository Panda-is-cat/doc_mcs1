---
description: "本站文档如何构建与部署——单仓库单站点、GitHub Pages、本地预览与常见报错。"
tags: [服务器机制, 部署]
mc_version: "1.21.1"
last_verified: 2026-11-30
doc_status: verified
comments: true
---

# 🚀 部署与发布

<div class="player-only" markdown>

本页说明**本文档站本身如何构建和发布**。玩家需要知道的是：

- 本站是**公开**的，任何人都能看（包括维护向内容）；
- 内容开源，发现你认为「不该让玩家看到」的东西请[提 Issue](https://github.com/Panda-is-cat/doc_mcs1/issues/new/choose)；
- 想参与改进文档 → [参与贡献](../contribute/index.md)。

!!! info "想看部署细节？"
    点顶部 **🛠 图标** 开启运维模式查看完整部署文档。

</div>

<div class="ops-only" markdown>

<span class="tag-ops">运维视角</span>

## 架构

自 **v1.1** 起，文档站为**单站点单目录树**：一个 Zensical 构建输出 `site/`，包含全部页面（含维护向内容，通过开关就地显示）。不再构建和部署 `/ops/` 子站点。

```mermaid
graph LR
    R[本仓库] --> B[zensical build<br/>zensical.toml]
    B --> S[site/]
    S --> P[GitHub Pages<br/>/doc_mcs1/]
```

## 本地构建与预览

```bash
pip install zensical openpyxl

# 推荐：一键构建并预览（含 CJK 页面检查）
python3 scripts/serve_preview.py            # http://localhost:8000/doc_mcs1/

# 仅构建
zensical build --clean

# 仅预览（已构建过）
zensical serve   # 注意：serve 会重新构建 site/，但不会再丢失 /ops/（已不存在）
```

## GitHub Actions（推荐工作流）

> ⚠️ 本仓库的自动化 token **没有 `workflows` 权限**，工作流文件需要由有权限的账号通过网页提交，或授予该权限后再提交。

文件：`.github/workflows/docs.yml`

```yaml
name: Documentation
on:
  push:
    branches:
      - main

permissions:
  contents: read
  pages: write
  id-token: write

jobs:
  deploy:
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    runs-on: ubuntu-latest
    steps:
      - uses: actions/configure-pages@v6
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v6
        with:
          python-version: 3.x
      - run: pip install zensical
      - run: zensical build --clean
      - uses: actions/upload-pages-artifact@v5
        with:
          path: site
      - uses: actions/deploy-pages@v5
        id: deployment
```

## GitHub Pages 设置（404 的根因）

1. 仓库 **Settings → Pages**：**Source** 选择 **GitHub Actions**（不是 Deploy from a branch）；
2. `zensical.toml` 的 `site_url` 必须与实际地址一致：`https://panda-is-cat.github.io/doc_mcs1/`；
3. 推送到 `main` 后自动构建部署；
4. 若 `configure-pages` 报 `Get Pages site failed` / `Not Found`：就是第 1 步没生效，选上保存后 **Re-run**；
5. 如使用自定义域名，改 `site_url` 并在 Settings → Pages 填写 Custom domain。

## 历史说明（为什么 /ops/ 消失了）

- v1.0：单站点；
- v1.1：曾尝试「一个仓库两个站点」（玩家站 `/` + 运维站 `/ops/`）。该方案依赖部署时合并两个构建产物，**部署到 GitHub Pages 时 /ops/ 404**；且运维入口靠 CSS 隐藏导航，效果不稳定。v1.1 内已重构为单站点 + 顶部开关原地切换，见 [更新日志](../changelog/index.md)。

## 发布节奏

- 文档 PR 合并 → 自动部署（无需手动操作）；
- 服务器大版本更新：先更新模组清单与版本号，再同步改相关文档页的 `last_verified`；
- 每次部署后抽查：首页、玩法页、一两个维护页（开/关运维模式各查一次）。

</div>
