# doc_mcs1 · MC 模组服模组指南

基于 [Zensical](https://github.com/zensical/zensical) 构建的 **MC 模组服务器知识库**（Minecraft **1.21.1 · NeoForge**）。

**一个仓库，一个站点，一棵目录树**：`/doc_mcs1/`。

- 🎮 **每一页都是同一份内容**：默认显示**玩家视角**；顶部栏（明暗模式切换旁边）有一个 **🛠 单图标按钮**，点一下就地切换为**运维/维护视角**（配置细节、备份、排错、部署）——同一目录树、原地切换，**不是**独立站点或独立导航段；
- 不做权限隔离——玩家点开也完全可以，只是默认关闭避免信息噪音。因此**任何文档里都不得写入密钥/凭证**（见 [权限管理](https://panda-is-cat.github.io/doc_mcs1/server/permissions/)）。

内容来源于仓库根目录的《MC服务器模组列表.xlsx》，覆盖服务器全部 30 个模组。

## 本地预览与构建

```bash
pip install zensical openpyxl

# 本地预览（推荐）：自动构建并在 http://localhost:8000 提供服务
python3 scripts/serve_preview.py            # 默认 8000 端口，访问 http://localhost:8000/doc_mcs1/

# 仅构建
zensical build --clean                      # → site/

# 也可以直接用 zensical 自带预览
zensical serve
```

> 🛠 运维模式的状态保存在浏览器 `localStorage` 中；所有「玩家版/运维版」内容块都在同一页面内，用顶部按钮切换显示。

## 目录结构

```
.
├── MC服务器模组列表.xlsx   # 数据源（运维维护）
├── zensical.toml           # 唯一站点配置
├── docs/                   # 全部文档（唯一目录树）
│   ├── index.md            # 首页（任务入口 + 顶部 🛠 按钮介绍）
│   ├── getting-started/    # 开始使用（安装 / FAQ）
│   ├── gameplay/           # 玩法指南 + 路线图
│   ├── tools/              # 辅助工具
│   ├── tech/               # 科技模组 + 专题教程示例
│   ├── server/             # 服务器机制（命令 / 键位 / 特殊配方 / 规则 / 配置 / 模组管理 / 备份 / 故障排查 / 权限 / 部署）
│   ├── reference/          # 速查资料（模组一览 / 依赖 / 术语表）
│   ├── changelog/          # 更新日志
│   ├── contribute/         # 贡献指南（反馈 / 建议修改 / 正式贡献 + Giscus）
│   ├── javascripts/        # 运维模式开关（注入顶栏，与明暗切换同风格）
│   └── stylesheets/        # 自定义样式（含玩家/运维视角切换规则）
├── overrides/partials/     # 主题覆盖（Giscus 评论模板）
└── scripts/                # serve_preview.py / generate_mod_list.py
```

## 部署（GitHub Pages）

**本仓库的自动化授权没有 `workflows` 权限**，`.github/workflows/docs.yml` 需由有权限的账号通过网页添加或手动提交。单站点工作流如下（v1.1 起不再需要第二次构建与合并步骤）：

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

同时在仓库 **Settings → Pages** 将 Source 设为 **GitHub Actions**（若 configure-pages 报 `Get Pages site failed` / `Not Found`，就是这里没开）。`zensical.toml` 的 `site_url` 需与实际 Pages 地址一致。

历史说明：1.0 曾尝试「一个仓库两个站点」（玩家站 `/` + 运维站 `/ops/`），部署期合并脆弱，`/ops/` 线上 404，已在 1.1 移除。

## 从 xlsx 重新生成模组一览

```bash
python3 scripts/generate_mod_list.py           # 校验
python3 scripts/generate_mod_list.py --write   # 重新生成 docs/reference/mod-list.md
```

## 维护

- 页面元数据规范（`mc_version` / `last_verified` / `doc_status` / `comments`）与贡献流程见 [参与贡献](https://panda-is-cat.github.io/doc_mcs1/contribute/)；
- 更新服务器机制类内容后，同步更新对应页的 `last_verified`；
- 全站页面均开启 Giscus 评论区；`data-repo-id` 已预填，启用需在 GitHub 仓库安装 [giscus 应用](https://github.com/apps/giscus)、开启 Discussions，并把生成的 `data-category-id` 填入 `overrides/partials/comments.html`（详见参与贡献页「评论与讨论（Giscus）」）；
- 版本大版本更新时，先改 xlsx（运维填版本号），再跑生成脚本。
