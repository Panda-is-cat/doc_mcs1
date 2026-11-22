# doc_mcs1 · MC 模组服模组指南

基于 [Zensical](https://github.com/zensical/zensical) 构建的 **MC 模组服务器玩家指南**（Minecraft **1.21.1 · NeoForge**）。

内容由仓库根目录的《MC服务器模组列表.xlsx》整理而来，重点介绍**轻量玩法**与**辅助工具**的用法（如何使用、默认键位、可用命令、配置与常见问题），科技模组仅给出精选推荐教程，优化/库/兼容类模组仅在附录列出。

## 本地预览

```bash
pip install zensical
zensical serve          # http://localhost:8000（实时重载）
```

## 构建

```bash
zensical build          # 输出到 site/
zensical build --clean  # 清理缓存后构建
```

## 目录结构

```
.
├── MC服务器模组列表.xlsx   # 数据源（运维维护）
├── zensical.toml           # Zensical 站点配置
├── docs/                   # 文档源（Markdown）
│   ├── index.md            # 首页
│   ├── guide/              # 安装与 FAQ
│   ├── light/              # 轻量玩法
│   ├── tools/              # 辅助工具
│   ├── tech/               # 科技模组（仅推荐教程）
│   ├── other/              # 其他模组
│   ├── appendix/           # 完整清单 / 依赖 / 键位 / 命令速查
│   └── assets/             # 图片（banner、logo）
└── docs/                # 文档源（Markdown）
```

## 部署

当前 GitHub 授权没有 `workflows` 权限，因此仓库里**不包含** `.github/workflows/docs.yml`。如需自动部署到 GitHub Pages，请由有权限的账号手动添加该文件（内容如下），并在仓库 Settings → Pages 的 Source 中选择 **GitHub Actions**：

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

站点地址见 `zensical.toml` 中的 `site_url`。
