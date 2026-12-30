"""
api_server.py
=============
Backend Python nhẹ (http.server + duckdb) đọc dữ liệu từ kho_mau/kho_mau.duckdb
để frontend (dashboard/index.html) gọi API trực tiếp.

Chạy:
  cd H:\\hocki1nam4\\SRS\\Nhom20_N3
  python dashboard/api_server.py
Sau đó mở: http://localhost:8000/index.html
"""

import json
import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

import duckdb
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.abspath(os.path.join(BASE_DIR, ".."))
DUCKDB_PATH = os.path.join(ROOT_DIR, "kho_mau", "kho_mau.duckdb")
FALLBACK_CSV = os.path.join(ROOT_DIR, "harness", "fct_chi_so.csv")


def get_chi_so_data():
    """Đọc marts.fct_chi_so từ kho_mau.duckdb; nếu bảng rỗng (0 dòng) thì đọc từ harness/fct_chi_so.csv."""
    if os.path.exists(DUCKDB_PATH):
        con = duckdb.connect(DUCKDB_PATH, read_only=True)
        try:
            df = con.execute(
                "SELECT ma_chi_so, ky AS nam_hoc, chieu, gia_tri FROM marts.fct_chi_so"
            ).df()
            if not df.empty:
                return {"source": "kho_mau.duckdb (marts.fct_chi_so)", "data": df.to_dict(orient="records")}
        finally:
            con.close()

    if os.path.exists(FALLBACK_CSV):
        df = pd.read_csv(FALLBACK_CSV)
        return {"source": "harness/fct_chi_so.csv (fallback khi marts.fct_chi_so = 0 dòng)", "data": df.to_dict(orient="records")}

    return {"source": "none", "data": []}


def get_cong_thuc_data():
    """Đọc định nghĩa công thức từ marts.metric_definitions trong kho_mau.duckdb."""
    if os.path.exists(DUCKDB_PATH):
        con = duckdb.connect(DUCKDB_PATH, read_only=True)
        try:
            df = con.execute("SELECT * FROM marts.metric_definitions").df()
            return {"source": "kho_mau.duckdb (marts.metric_definitions)", "data": df.to_dict(orient="records")}
        finally:
            con.close()
    return {"source": "none", "data": []}


class DashboardHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def _send_json(self, payload, status=200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/health":
            self._send_json({"status": "ok", "duckdb_exists": os.path.exists(DUCKDB_PATH)})
        elif path == "/api/chi_so":
            self._send_json(get_chi_so_data())
        elif path == "/api/cong_thuc":
            self._send_json(get_cong_thuc_data())
        else:
            super().do_GET()


if __name__ == "__main__":
    port = 8000
    server = ThreadingHTTPServer(("127.0.0.1", port), DashboardHandler)
    print(f"Backend đang chạy tại http://127.0.0.1:{port}")
    print(f"Mở Dashboard: http://127.0.0.1:{port}/index.html")
    server.serve_forever()
