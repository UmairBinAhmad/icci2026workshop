#!/usr/bin/env python3
"""
Generic local HTTPS server for the YOLO webcam browser app.

Serves any files in this folder (HTML, ONNX models, etc.) over HTTPS so
phones (including iPhone Safari) can use the camera.

Usage (from this folder):
    python3 serve.py
    python3 serve.py --port 8765

Optional URL on the page:
    https://<ip>:8765/?model=my-custom.onnx
"""

from __future__ import annotations

import argparse
import datetime as dt
import ipaddress
import json
import socket
import ssl
import subprocess
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse


DIR = Path(__file__).resolve().parent
CERT_FILE = DIR / "dev-cert.pem"
KEY_FILE = DIR / "dev-key.pem"


def local_ips() -> list[str]:
    """Return likely LAN IPv4 addresses phones can reach on the same Wi-Fi."""
    found: set[str] = set()

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect(("8.8.8.8", 80))
            found.add(sock.getsockname()[0])
    except OSError:
        pass

    try:
        hostname = socket.gethostname()
        for info in socket.getaddrinfo(hostname, None, socket.AF_INET):
            found.add(info[4][0])
    except OSError:
        pass

    usable = []
    for ip in sorted(found):
        try:
            addr = ipaddress.ip_address(ip)
        except ValueError:
            continue
        if addr.is_loopback or addr.is_link_local:
            continue
        usable.append(ip)
    return usable or ["127.0.0.1"]


def list_onnx_models() -> list[str]:
    """List .onnx files in this folder and ./models (newest first)."""
    found: list[Path] = []
    found.extend(path for path in DIR.glob("*.onnx") if path.is_file())
    found.extend(path for path in (DIR / "models").glob("*.onnx") if path.is_file())

    # Return paths relative to the web root so the browser can fetch them.
    models = []
    for path in found:
        rel = path.relative_to(DIR).as_posix()
        models.append(rel)

    models.sort(key=lambda name: (DIR / name).stat().st_mtime, reverse=True)
    return models


def ensure_cert(extra_ips: list[str]) -> None:
    """
    Create a self-signed certificate that covers localhost and this machine's LAN IPs.
    Safari needs HTTPS before it will allow the camera on a phone.
    """
    if CERT_FILE.exists() and KEY_FILE.exists():
        return

    names = ["localhost", "127.0.0.1"] + extra_ips
    san = []
    for index, name in enumerate(dict.fromkeys(names), start=1):
        try:
            ipaddress.ip_address(name)
            san.append(f"IP.{index}={name}")
        except ValueError:
            san.append(f"DNS.{index}={name}")

    conf = DIR / "dev-openssl.cnf"
    conf.write_text(
        "\n".join(
            [
                "[req]",
                "distinguished_name = req_distinguished_name",
                "x509_extensions = v3_req",
                "prompt = no",
                "[req_distinguished_name]",
                "CN = yolo-browser-local",
                "[v3_req]",
                "keyUsage = critical, digitalSignature, keyEncipherment",
                "extendedKeyUsage = serverAuth",
                "subjectAltName = @alt_names",
                "[alt_names]",
                *san,
                "",
            ]
        ),
        encoding="utf-8",
    )

    # Args: none. Output: writes CERT_FILE and KEY_FILE beside this script.
    cmd = [
        "openssl",
        "req",
        "-x509",
        "-newkey",
        "rsa:2048",
        "-nodes",
        "-keyout",
        str(KEY_FILE),
        "-out",
        str(CERT_FILE),
        "-days",
        "825",
        "-config",
        str(conf),
    ]
    subprocess.run(cmd, check=True, cwd=DIR)
    print(f"Created {CERT_FILE.name} and {KEY_FILE.name}")


class YoloHandler(SimpleHTTPRequestHandler):
    """
    Serve the YOLO browser app and expose a tiny /api/models helper.
    Class labels themselves are read from the ONNX file in the browser.
    """

    def end_headers(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/api/models":
            self._send_json({"models": list_onnx_models()})
            return
        super().do_GET()

    def _send_json(self, payload: dict) -> None:
        """Send a small JSON response for the browser UI."""
        body = json.dumps(payload).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt: str, *args) -> None:
        sys.stdout.write(
            "%s - - [%s] %s\n"
            % (self.address_string(), self.log_date_time_string(), fmt % args)
        )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generic HTTPS server for YOLO ONNX webcam detection"
    )
    parser.add_argument("--host", default="0.0.0.0", help="Bind address (default 0.0.0.0)")
    parser.add_argument("--port", type=int, default=8765, help="Port (default 8765)")
    args = parser.parse_args()

    ips = local_ips()
    ensure_cert(ips)
    models = list_onnx_models()

    handler = partial(YoloHandler, directory=str(DIR))
    server = ThreadingHTTPServer((args.host, args.port), handler)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile=str(CERT_FILE), keyfile=str(KEY_FILE))
    server.socket = context.wrap_socket(server.socket, server_side=True)

    print("")
    print("YOLO browser HTTPS server (generic ONNX)")
    print(f"Folder: {DIR}")
    print(f"Started {dt.datetime.now().isoformat(timespec='seconds')}")
    print("")
    if models:
        print("ONNX models in this folder:")
        for name in models:
            print(f"  - {name}")
        print(f"Default page tries ?model= / model.onnx / best.onnx")
        print(f"Example: https://127.0.0.1:{args.port}/?model={models[0]}")
    else:
        print("No .onnx files found yet. Drop any Ultralytics YOLO .onnx here,")
        print("or choose a file in the browser UI.")
    print("")
    print("On this Mac:")
    print(f"  https://127.0.0.1:{args.port}")
    print("")
    print("On iPhone (same Wi-Fi):")
    for ip in ips:
        print(f"  https://{ip}:{args.port}")
    print("")
    print("Safari tip: tap Advanced → Proceed, then allow Camera.")
    print("Press Ctrl+C to stop.")
    print("")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
