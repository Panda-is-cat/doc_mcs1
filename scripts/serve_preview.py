#!/usr/bin/env python3
"""本地预览双站点（玩家站 + 运维站）。

做法：
1. 构建玩家站（site/）与运维站（site-ops/）；
2. 合并为 site-preview/（玩家站为主体，运维站放入 /ops/ 子目录）；
3. 在 0.0.0.0:8000 起一个静态服务器，自动剥掉 /doc_mcs1 前缀，
   使 http://localhost:8000/doc_mcs1/ 与 http://localhost:8000/doc_mcs1/ops/ 都能访问。

注意：不要用 `zensical serve` 预览合并产物——它会重新构建 site/ 并清掉 /ops/。

用法：
    python3 scripts/serve_preview.py [port]
"""

import http.server
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREVIEW = ROOT / "site-preview"
PREFIX = "/doc_mcs1"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


def run(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)


def build_all():
    run(["zensical", "build", "--clean"])
    run(["zensical", "build", "--clean", "--config-file", "zensical.ops.toml"])
    if PREVIEW.exists():
        shutil.rmtree(PREVIEW)
    shutil.copytree(ROOT / "site", PREVIEW)
    if (PREVIEW / "ops").exists():
        shutil.rmtree(PREVIEW / "ops")
    shutil.copytree(ROOT / "site-ops", PREVIEW / "ops")
    print(f"merged -> {PREVIEW}")


class PrefixStripHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        if path == PREFIX:
            path = "/"
        elif path.startswith(PREFIX + "/"):
            path = path[len(PREFIX):]
        return super().translate_path(path)

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()


def main():
    build_all()
    handler = lambda *a, **kw: PrefixStripHandler(*a, directory=str(PREVIEW), **kw)  # noqa: E731
    server = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), handler)
    print(f"Preview: http://localhost:{PORT}{PREFIX}/  (ops: http://localhost:{PORT}{PREFIX}/ops/)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
