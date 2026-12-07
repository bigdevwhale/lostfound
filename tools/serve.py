"""Serves design/ on 127.0.0.1 and lets design/markup.html save placement maps.

    python tools/serve.py [port]      # default 41733

Only PUT /img/<scene>_place.png is accepted (a PNG body); everything else is plain static serving.
"""
import re
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_proto import build  # noqa: E402

D = Path(__file__).resolve().parent.parent / "design"


class H(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_PUT(self):
        m = re.fullmatch(r"/img/([a-z0-9_]+)_place\.png", self.path)
        n = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(n) if 0 < n < 20_000_000 else b""
        if not m or not body.startswith(b"\x89PNG"):
            self.send_error(400)
            return
        (D / "img" / f"{m.group(1)}_place.png").write_bytes(body)
        build()                                   # the prototype inlines the maps
        self.send_response(204)
        self.end_headers()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 41733
    print(f"http://127.0.0.1:{port}/")
    ThreadingHTTPServer(("127.0.0.1", port), partial(H, directory=str(D))).serve_forever()
