"""Loopback-only HTTP server for the Open Source Hub mobile web UI."""
import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .hub_service import HubService

UI_FILE = Path(__file__).resolve().parent / "ui" / "index.html"


def make_handler(service):
    class Handler(BaseHTTPRequestHandler):
        server_version = "OpenSmartphoneHub/0.1"

        def log_message(self, fmt, *args):
            return

        def _json(self, status, value):
            body = json.dumps(value, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)

        def _asset(self, path, content_type):
            try:
                body = path.read_bytes()
            except OSError:
                return self._json(500, {"error": "Hub UI asset is missing"})
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("X-Content-Type-Options", "nosniff")
            if content_type.startswith("text/html"):
                self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; connect-src 'self'; img-src 'self' data:")
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            self.wfile.write(body)

        def _allowed_origin(self):
            try:
                host_info = urlparse("//" + self.headers.get("Host", ""))
                host = (host_info.hostname or "").lower()
                if host not in ("127.0.0.1", "localhost") or host_info.port not in (None, self.server.server_port):
                    return False
            except ValueError:
                return False
            origin = self.headers.get("Origin")
            if origin:
                try:
                    parsed = urlparse(origin)
                    if parsed.scheme != "http" or parsed.hostname not in ("127.0.0.1", "localhost"):
                        return False
                    if parsed.port not in (None, self.server.server_port):
                        return False
                except ValueError:
                    return False
            return True

        def _body(self):
            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                raise ValueError("Invalid Content-Length")
            if length < 0 or length > 4096:
                raise ValueError("Request body too large")
            raw = self.rfile.read(length)
            value = json.loads(raw.decode("utf-8")) if raw else {}
            if not isinstance(value, dict):
                raise ValueError("JSON request body must be an object")
            return value

        def do_GET(self):
            if not self._allowed_origin():
                return self._json(403, {"error": "Localhost origin required"})
            parsed = urlparse(self.path)
            if parsed.path in ("/", "/index.html"):
                return self._asset(UI_FILE, "text/html; charset=utf-8")
            if parsed.path == "/app.css":
                return self._asset(UI_FILE.with_name("app.css"), "text/css; charset=utf-8")
            if parsed.path == "/app.js":
                return self._asset(UI_FILE.with_name("app.js"), "application/javascript; charset=utf-8")
            if parsed.path == "/api/resources":
                args = parse_qs(parsed.query)
                return self._json(200, {"items": service.search(
                    args.get("q", [""])[0], args.get("category", ["all"])[0]
                ), "categories": service.categories()})
            if parsed.path == "/api/downloads":
                return self._json(200, {"items": service.downloads(), "storage": service.storage()})
            if parsed.path.startswith("/api/jobs/"):
                job_id = parsed.path.rsplit("/", 1)[-1]
                try:
                    return self._json(200, service.job_status(job_id))
                except KeyError as exc:
                    return self._json(404, {"error": str(exc)})
            return self._json(404, {"error": "Not found"})

        def do_POST(self):
            if not self._allowed_origin():
                return self._json(403, {"error": "Localhost origin required"})
            try:
                body = self._body()
                if self.path == "/api/downloads":
                    return self._json(202, service.start_download(body.get("resource_id", "")))
                if self.path.startswith("/api/jobs/") and self.path.endswith("/cancel"):
                    job_id = self.path.split("/")[-2]
                    return self._json(200, service.cancel_download(job_id))
                return self._json(404, {"error": "Not found"})
            except FileExistsError as exc:
                return self._json(409, {"error": str(exc)})
            except (ValueError, KeyError) as exc:
                return self._json(400, {"error": str(exc)})
            except Exception as exc:
                return self._json(500, {"error": str(exc)[:200]})

        def do_DELETE(self):
            if not self._allowed_origin():
                return self._json(403, {"error": "Localhost origin required"})
            parsed = urlparse(self.path)
            if parsed.path.startswith("/api/downloads/"):
                resource_id = parsed.path.rsplit("/", 1)[-1]
                try:
                    return self._json(200, service.delete_download(resource_id))
                except FileNotFoundError as exc:
                    return self._json(404, {"error": str(exc)})
                except (ValueError, KeyError) as exc:
                    return self._json(400, {"error": str(exc)})
            return self._json(404, {"error": "Not found"})

    return Handler


def serve(host="127.0.0.1", port=8765, root=None):
    if host not in ("127.0.0.1", "localhost"):
        raise ValueError("Open Source Hub server must bind to loopback only")
    service = HubService(root=root) if root is not None else HubService()
    server = ThreadingHTTPServer((host, port), make_handler(service))
    print("Open Source Hub UI: http://127.0.0.1:{}/".format(server.server_port))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


def main(argv=None):
    parser = argparse.ArgumentParser(description="Run the local Open Source Hub phone UI")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args(argv)
    serve(args.host, args.port)


if __name__ == "__main__":
    main()
