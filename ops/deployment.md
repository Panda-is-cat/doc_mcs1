---
description: "双站点部署与发布——本地构建、GitHub Actions、GitHub Pages 设置与常见报错。"
tags:
  - 运维
  - 部署
mc_version: "1.21.1"
last_verified: 2026-11-22
doc_status: verified
---

# 🚀 部署与发布

## 架构回顾

```mermaid
graph LR
    R[本仓库] --> B1[zensical build<br/>zensical.toml]
    R --> B2[zensical build --clean -f zensical.ops.toml<br/>zensical.ops.toml]
    B1 --> S1[site/ 玩家站]
    B2 --> S2[site-ops/ 运维站]
    S1 --> M[合并：site/ops ← site-ops/]
    S2 --> M
    M --> P[GitHub Pages<br/>/doc_mcs1/ + /doc_mcs1/ops/]
```

## 本地构建（与 CI 一致）

```bash
pip install zensical openpyxl

# 1) 玩家站 → site/
zensical build --clean

# 2) 运维站 → site-ops/
zensical build --clean --config-file zensical.ops.toml

# 3) 合并：把运维站放进玩家站的 ops/ 子目录
rm -rf site/ops && cp -r site-ops site/ops

# 4) 本地预览（http://localhost:8000/doc_mcs1/ 与 /doc_mcs1/ops/）
zensical serve -a 0.0.0.0:8000
```

!!! info "`--config-file` 参数名"
    Zensical 支持 `-f/--config-file` 指定配置文件（见 `zensical build --help` 输出为准）。若参数名有差异，以 `zensical build --help` 为准。

`site-ops/` 内容说明：运维站的 `assets/`、`stylesheets/`、`javascripts/` 独立于玩家站，互不干扰；合并后 `site/ops/` 即为运维站完整内容。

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
      - run: zensical build --clean --config-file zensical.ops.toml
      - run: rm -rf site/ops && cp -r site-ops site/ops
      - uses: actions/upload-pages-artifact@v5
        with:
          path: site
      - uses: actions/deploy-pages@v5
        id: deployment
```

## GitHub Pages 设置

1. 仓库 **Settings → Pages**：**Source** 选择 **GitHub Actions**（不是 Deploy from a branch）；
2. 仓库地址与 `zensical.toml` 的 `site_url` 保持一致：`https://panda-is-cat.github.io/doc_mcs1/`；
3. 推送到 `main` 后自动构建部署；
4. 如使用自定义域名，改 `zensical.toml` / `zensical.ops.toml` 的 `site_url`，并添加 CNAME（Settings → Pages 填写 Custom domain）。

## 常见报错

??? question "`Get Pages site failed` / `Not Found`（configure-pages 步骤）"
    Pages 站点**还没启用**：Settings → Pages → Source 选 **GitHub Actions** 保存，然后 Re-run 工作流。仅开启 Actions 权限不够。

??? question "推送被拒：`workflow` 文件没有 `workflows` 权限"
    当前授权无法创建/更新 `.github/workflows/*`：由仓库管理员通过网页添加，或给该 token 授予 workflows 权限。

??? question "站点 404 / 资源路径错乱"
    99% 是 `site_url` 与实际访问路径不一致。本站部署在项目路径 `/doc_mcs1/` 下，`site_url` 必须是 `https://panda-is-cat.github.io/doc_mcs1/`，运维站必须是 `.../doc_mcs1/ops/`。

??? question "玩家站正常但 `/ops/` 空白"
    说明合并步骤没执行或执行顺序错：必须在 `upload-pages-artifact` 之前完成 `cp -r site-ops site/ops`。

## 发布节奏

- 文档 PR 合并 → 自动部署（无需手动操作）；
- 服务器大版本更新：先更新模组清单与版本号，再同步改相关文档页的 `last_verified`；
- 每次部署后抽查：首页、玩法页、`/ops/` 首页。
