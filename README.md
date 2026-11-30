# doc_mcs1 · MC 模组服模组指南

基于 [Zensical](https://github.com/zensical/zensical) 构建的 **MC 模组服务器知识库**（Minecraft **1.21.1 · NeoForge**）。

**一个仓库，构建两个站点**：

- 🎮 **玩家站**（`/doc_mcs1/`）：安装、玩法、模组、命令与速查、贡献指南；
- 🛠 **运维站**（`/doc_mcs1/ops/`）：部署、配置、备份、故障排查、模组管理。

不做权限隔离——玩家可以通过玩家站右下角的 **「🛠 运维模式」开关** 显示运维入口，或直接访问 `/ops/`。因此**任何文档里都不得写入密钥/凭证**（详见 ops/index.md）。

内容来源于仓库根目录的《MC服务器模组列表.xlsx》，覆盖服务器全部 30 个模组。

## 本地预览与构建

```bash
pip install zensical openpyxl

# 本地预览双站点（推荐）：自动构建并在 http://localhost:8000 提供服务
python3 scripts/serve_preview.py            # 默认 8000 端口
#   玩家站：http://localhost:8000/doc_mcs1/
#   运维站：http://localhost:8000/doc_mcs1/ops/

# 分别构建
zensical build --clean                              # 玩家站 → site/
zensical build --clean --config-file zensical.ops.toml  # 运维站 → site-ops/

# 合并后的产物用于部署：site/（含 site/ops/）
rm -rf site/ops && cp -r site-ops site/ops
```

> ⚠️ 不要用 `zensical serve` 预览合并产物：它会重新构建 `site/` 并清掉 `/ops/`。双站点请用 `scripts/serve_preview.py`。

## 目录结构

```
.
├── MC服务器模组列表.xlsx   # 数据源（运维维护）
├── zensical.toml           # 玩家站配置
├── zensical.ops.toml       # 运维站配置（docs_dir = ops/）
├── docs/                   # 玩家站文档
│   ├── index.md            # 首页（任务入口）
│   ├── getting-started/    # 开始使用（安装 / FAQ）
│   ├── gameplay/           # 玩法指南 + 路线图
│   ├── tools/              # 辅助工具
│   ├── tech/               # 科技模组 + 专题教程示例
│   ├── server/             # 服务器机制（命令 / 键位 / 特殊配方 / 规则）
│   ├── reference/          # 速查资料（模组一览 / 依赖 / 术语表）
│   ├── changelog/          # 更新日志
│   ├── contribute/         # 贡献指南（反馈 / 建议修改 / 正式贡献 + Giscus）
│   ├── javascripts/        # 运维模式开关
│   └── stylesheets/        # 自定义样式（含运维入口隐藏规则）
├── ops/                    # 运维站文档
├── overrides/partials/     # 主题覆盖（Giscus 评论模板）
└── scripts/                # serve_preview.py / generate_mod_list.py
```

## 部署（GitHub Pages）

一次工作流构建两个站点并合并部署。**本仓库的自动化授权没有 `workflows` 权限**，`.github/workflows/docs.yml` 需由有权限的账号通过网页添加：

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

同时在仓库 **Settings → Pages** 将 Source 设为 **GitHub Actions**（若 configure-pages 报 `Get Pages site failed`，就是这里没开）。`zensical.toml` 的 `site_url` 需与实际 Pages 地址一致。

## 从 xlsx 重新生成模组一览

```bash
python3 scripts/generate_mod_list.py           # 校验
python3 scripts/generate_mod_list.py --write   # 重新生成 docs/reference/mod-list.md
```

## 维护

- 页面元数据规范（`mc_version` / `last_verified` / `doc_status` / `comments`）与贡献流程见 [参与贡献](https://panda-is-cat.github.io/doc_mcs1/contribute/)；
- 更新服务器机制类内容后，同步更新对应页的 `last_verified`；
- 版本大版本更新时，先改 xlsx（运维填版本号），再跑生成脚本。
