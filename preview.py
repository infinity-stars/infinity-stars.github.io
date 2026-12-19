"""Preview the site locally with extensionless HTML links."""

from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class PreviewHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        file = Path(super().translate_path(path))
        if not file.suffix and not file.exists() and file.with_suffix(".html").is_file():
            return str(file.with_suffix(".html"))
        return str(file)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 4173), PreviewHandler) as server:
        print("Serving http://127.0.0.1:4173/")
        server.serve_forever()
