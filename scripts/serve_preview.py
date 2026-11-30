#!/usr/bin/env python3
"""本地预览（单站点）。

1. 构建站点（site/）；
2. 在 0.0.0.0:8000 起一个静态服务器，自动剥掉 /doc_mcs1 前缀，
   使 http://localhost:8000/doc_mcs1/ 可以访问——与 GitHub Pages 的部署路径一致。

用法：
    python3 scripts/serve_preview.py [port]
"""

import http.server
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
PREFIX = "/doc_mcs1"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


def run(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)


def build():
    run(["zensical", "build", "--clean"])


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
    build()
    handler = lambda *a, **kw: PrefixStripHandler(*a, directory=str(SITE), **kw)  # noqa: E731
    server = http.server.ThreadingHTTPServer(("0.0.0.0", PORT), handler)
    print(f"Preview: http://localhost:{PORT}{PREFIX}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
