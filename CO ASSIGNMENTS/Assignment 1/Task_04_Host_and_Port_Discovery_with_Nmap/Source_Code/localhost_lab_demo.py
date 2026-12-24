"""A real, harmless lab demonstration bound only to 127.0.0.1.

It opens three temporary loopback services, reads their banners/HTTP headers,
then closes them. It does not scan a subnet or invoke Nmap/security scanners.
"""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from socketserver import BaseRequestHandler, ThreadingTCPServer
from threading import Thread
from socket import create_connection
from http.client import HTTPConnection
from pathlib import Path
import json

OUT = Path(r"C:\Users\Hitesh\Documents\Codex\2026-10-15\i-x20\ita1412_assignment1\repo_payload\CO ASSIGNMENTS\Assignment 1\Supporting_Files\LOCAL_LOOPBACK_DEMO")
DOWNLOADS = Path(r"C:\Users\Hitesh\Downloads")

class LabHTTP(BaseHTTPRequestHandler):
    server_version = "SyntheticLab/1.0"
    sys_version = ""
    def version_string(self):
        return self.server_version
    def do_GET(self):
        body = b"<html><title>Local training portal</title><body>synthetic data only</body></html>"
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        # Deliberately omitted CSP is a safe configuration check, not an exploit.
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, fmt, *args):
        pass

class LabBanner(BaseRequestHandler):
    def handle(self):
        self.request.sendall((self.server.banner + "\r\n").encode("ascii"))

class LocalOnlyTCP(ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

def start_server(server):
    t = Thread(target=server.serve_forever, daemon=True)
    t.start()
    return t

def read_banner(port):
    with create_connection(("127.0.0.1", port), timeout=2) as sock:
        return sock.recv(256).decode("ascii", "replace").strip()

def main():
    http = ThreadingHTTPServer(("127.0.0.1", 0), LabHTTP)
    ftp = LocalOnlyTCP(("127.0.0.1", 0), LabBanner)
    ftp.banner = "220 SyntheticLab FTP banner; fixture version vsftpd 2.3.4"
    ssh = LocalOnlyTCP(("127.0.0.1", 0), LabBanner)
    ssh.banner = "SSH-2.0-SyntheticLab_OpenSSH_7.2p2"
    servers = [http, ftp, ssh]
    for server in servers:
        start_server(server)
    try:
        ports = {
            "http": http.server_address[1],
            "ftp_banner": ftp.server_address[1],
            "ssh_banner": ssh.server_address[1],
        }
        ftp_text = read_banner(ports["ftp_banner"])
        ssh_text = read_banner(ports["ssh_banner"])
        conn = HTTPConnection("127.0.0.1", ports["http"], timeout=2)
        conn.request("GET", "/")
        response = conn.getresponse()
        headers = {k.lower(): v for k, v in response.getheaders()}
        body = response.read().decode("utf-8", "replace")
        conn.close()
        result = {
            "evidence_type": "ACTUAL LOCAL LOOPBACK PYTHON DEMO",
            "binding": "127.0.0.1 only; no other host was contacted",
            "tools": "Python standard library only; not Nmap, Nikto, ZAP, Nessus, GVM or Nuclei",
            "ports": ports,
            "ftp_banner": ftp_text,
            "ssh_banner": ssh_text,
            "http_status": response.status,
            "http_server_header": headers.get("server", "(missing)"),
            "content_security_policy": "present" if "content-security-policy" in headers else "missing",
            "body_contains_synthetic_marker": "synthetic data only" in body,
        }
        lines = [
            "ACTUAL LOCAL LOOPBACK PYTHON DEMO",
            "Scope: 127.0.0.1 only. Three temporary services were started and closed by this script.",
            "No VM subnet, public address, hospital or third-party host was contacted.",
            "Tools: Python standard library only; this is not an Nmap/Nikto/ZAP/Nessus/GVM/Nuclei capture.",
            f"FTP-like banner on 127.0.0.1:{ports['ftp_banner']}: {ftp_text}",
            f"SSH-like banner on 127.0.0.1:{ports['ssh_banner']}: {ssh_text}",
            f"HTTP GET 127.0.0.1:{ports['http']}/: status {response.status}",
            f"HTTP Server header: {headers.get('server', '(missing)')}",
            f"Content-Security-Policy: {'present' if 'content-security-policy' in headers else 'missing'}",
            f"Synthetic body marker present: {'yes' if 'synthetic data only' in body else 'no'}",
            "Conclusion: local banner/header collection worked. Actual assignment scanner outputs still require an authorized VM lab.",
        ]
        text = "\n".join(lines) + "\n"
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "actual_loopback_output.txt").write_text(text, encoding="utf-8")
        (OUT / "actual_loopback_result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
        (DOWNLOADS / "ITA1412_Local_Lab_Demo_Evidence.txt").write_text(text, encoding="utf-8")
        print(text, end="")
    finally:
        for server in servers:
            server.shutdown()
            server.server_close()

if __name__ == "__main__":
    main()
