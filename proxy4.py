# -*- coding: utf-8 -*-
"""
반월 근태관리 (웹 버전, app4) — 로컬 프록시 / 실행기

이 프로그램이 하는 일 (exe로 만들어 직원 PC마다 한 번만 배포):
  1) 켤 때마다 GitHub에서 최신 화면(app4.html)을 받아 둔다 (인터넷이 안 되면 마지막에 받은 것 사용)
  2) 이 PC 안에서만(127.0.0.1) 작은 서버를 열고, 브라우저(크롬/엣지) 창을 띄운다
  3) 화면(HTML)이 worksadmin 서버에 보내는 요청을 대신 전달한다 (브라우저는 다른 사이트를 직접 못 부르므로)
  4) 즐겨찾기·마스터 목록·자리 배치 같은 설정을 exe 옆 json 파일에 저장/읽기한다
  5) 브라우저 창을 닫으면 잠시 뒤 스스로 종료한다

화면 동작은 전부 app.html 쪽에 있으므로, 평소 수정은 GitHub의 app.html만 바꾸면 된다.
이 파일(proxy.py)을 고쳤을 때만 exe를 다시 빌드해야 한다.
"""
import os
import sys
import json
import time
import socket
import threading
import struct
import hashlib
import subprocess
import webbrowser
import ssl
import tempfile
import http.client
import urllib.parse
import urllib.request
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PROXY_VERSION = "4.9"
BASE_URL = "https://worksadmin.dygroup.co.kr"          # 근태 서버 (이 주소로만 전달한다)
APP_URL = "https://raw.githubusercontent.com/sdypaperbanwol/attendance-desktop/main/app4.html"
PORTS = list(range(8830, 8841))                         # 쓸 수 있는 포트 후보
CONFIG_FILE = "banwol_attendance_config.json"           # py 버전과 같은 파일 (즐겨찾기·마스터 목록 그대로 이어짐)
LAYOUT_FILE = "banwol_sheet_layout.json"
APP_CACHE = "app4_cache.html"
CLOSE_GRACE_SEC = 4                                     # 창을 닫은 뒤 이 시간 안에 다시 열리지 않으면 종료
IDLE_EXIT_SEC = 90                                      # 브라우저가 이 시간 동안 소식이 없으면 종료
FETCH_TIMEOUT = 6          # 저장해 둔 화면이 없을 때 기다리는 시간
FETCH_TIMEOUT_CACHED = 2   # 저장해 둔 화면이 있으면 2초만 기다리고 없으면 저장본으로 켠다
UPSTREAM_TIMEOUT = 30
MAX_BODY = 5 * 1024 * 1024


# PyInstaller가 exe에 넣도록 알려주는 목록 (실행되지는 않음): 엑셀 만들기, 인증서
def _bundle_hint():  # 호출되지 않음 — PyInstaller가 아래 라이브러리를 exe에 넣게 하려는 용도
    import openpyxl, openpyxl.styles, openpyxl.cell.rich_text, openpyxl.cell.text, openpyxl.worksheet.properties  # noqa
    import certifi  # noqa


def make_ssl_context():
    """윈도우 인증서 + certifi 인증서를 함께 쓴다 (Win7처럼 오래된 PC에서 GitHub 접속이 막히는 것 방지)"""
    ctx = ssl.create_default_context()
    try:
        import certifi
        ctx.load_verify_locations(cafile=certifi.where())
    except Exception:
        pass
    return ctx


_ssl_lock = threading.Lock()
_ssl_ctx = [None]


def get_ssl_ctx():
    """인증서 로딩이 느려서(윈도우 인증서 저장소) 창을 연 뒤에 만든다"""
    if _ssl_ctx[0] is None:
        with _ssl_lock:
            if _ssl_ctx[0] is None:
                _ssl_ctx[0] = make_ssl_context()
    return _ssl_ctx[0]


def exe_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def data_dir():
    d = exe_dir()
    try:
        t = os.path.join(d, ".w_test")
        with open(t, "w") as f:
            f.write("1")
        os.remove(t)
        return d
    except Exception:
        d = os.path.join(os.environ.get("APPDATA") or os.path.expanduser("~"), "반월근태관리")
        os.makedirs(d, exist_ok=True)
        return d


DATA_DIR = data_dir()
LOG_PATH = os.path.join(DATA_DIR, "banwol_proxy4.log")
_lock = threading.Lock()
state = {"closing_at": None, "last_ping": time.time(), "pinged": False, "started": time.time(), "port": None, "app_url": APP_URL}


def log(msg):
    try:
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%d %H:%M:%S ") + str(msg) + "\n")
        if os.path.getsize(LOG_PATH) > 200000:  # 로그가 커지면 새로 시작
            os.replace(LOG_PATH, LOG_PATH + ".old")
    except Exception:
        pass


def get_app_url():
    try:
        with open(os.path.join(exe_dir(), "banwol_update4.json"), encoding="utf-8") as f:
            u = (json.load(f) or {}).get("url")
            if u:
                return u
    except Exception:
        pass
    return APP_URL


def looks_ok(html):
    return "<html" in html.lower() and "BANWOL_APP4" in html


def load_app_html():
    """최신 화면을 받아서 캐시에 저장. 실패하면 캐시 사용. 둘 다 없으면 안내 화면."""
    url = state["app_url"]
    cache = os.path.join(DATA_DIR, APP_CACHE)
    err = ""
    try:
        sep = "&" if "?" in url else "?"
        full = url if url.startswith("file:") else "%s%st=%d" % (url, sep, int(time.time()))
        req = urllib.request.Request(full, headers={"User-Agent": "banwol-proxy", "Cache-Control": "no-cache"})
        tmo = FETCH_TIMEOUT_CACHED if os.path.exists(cache) else FETCH_TIMEOUT
        with urllib.request.urlopen(req, timeout=tmo, context=get_ssl_ctx()) as r:
            html = r.read().decode("utf-8")
        if looks_ok(html):
            tmp = cache + ".tmp"
            with open(tmp, "w", encoding="utf-8", newline="") as f:
                f.write(html)
            os.replace(tmp, cache)
            return html
        err = "받은 파일이 올바른 화면이 아닙니다"
    except Exception as e:
        err = str(e)
    log("화면 받기 실패: " + err)
    if os.path.exists(cache):
        try:
            with open(cache, encoding="utf-8") as f:
                html = f.read()
            if looks_ok(html):
                return html
        except Exception:
            pass
    return ("<meta charset=utf-8><body style='font-family:Malgun Gothic,sans-serif;padding:40px'>"
            "<h2>화면을 불러오지 못했습니다</h2><p>인터넷(회사망) 연결을 확인한 뒤 다시 실행해 주세요.</p>"
            "<pre style='color:#888'>%s</pre></body>" % err.replace("<", "&lt;"))


LOADING_HTML = """<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>반월 근태관리</title>
<style>html,body{margin:0;height:100%;background:#f1f5f9;font-family:'Malgun Gothic','맑은 고딕',sans-serif;color:#334155}
.w{height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px}
.s{width:42px;height:42px;border:5px solid #cbd5e1;border-top-color:#2563eb;border-radius:50%;animation:r 0.9s linear infinite}
@keyframes r{to{transform:rotate(360deg)}}h1{margin:0;font-size:20px}p{margin:0;color:#64748b;font-size:14px}</style></head>
<body><div class="w"><div class="s"></div><h1>반월 근태관리</h1><p>로딩 중… 잠시만 기다려 주세요.</p></div>
<script>setTimeout(function(){ location.replace("/app"); }, 30);</script></body></html>"""


def read_json(name):
    try:
        with open(os.path.join(DATA_DIR, name), encoding="utf-8") as f:
            return json.load(f) or {}
    except Exception:
        return {}


def write_json(name, data):
    path = os.path.join(DATA_DIR, name)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


class Handler(BaseHTTPRequestHandler):
    server_version = "BanwolProxy/" + PROXY_VERSION
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):  # 콘솔 출력 끄기
        pass

    # ── 공통 ──
    def _host_ok(self):
        host = (self.headers.get("Host") or "").lower()
        return host in ("127.0.0.1:%s" % state["port"], "localhost:%s" % state["port"])

    def _origin_ok(self):
        o = self.headers.get("Origin")
        if not o:
            return True
        return o.lower() in ("http://127.0.0.1:%s" % state["port"], "http://localhost:%s" % state["port"])

    def _send(self, code, body=b"", ctype="application/json; charset=utf-8", extra=None):
        if isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _read_body(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n > MAX_BODY:
            raise ValueError("본문이 너무 큽니다")
        return self.rfile.read(n) if n else b""

    def _guard(self):
        """다른 웹사이트가 이 서버를 몰래 부르지 못하게: Host/Origin 확인 + 커스텀 헤더 필수"""
        if not self._host_ok() or not self._origin_ok():
            self._send(403, json.dumps({"message": "허용되지 않은 접근입니다."}))
            return False
        if self.headers.get("X-Banwol") != "1":
            self._send(403, json.dumps({"message": "잘못된 요청입니다."}))
            return False
        return True

    # ── 라우팅 ──
    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html", "/app"):
            state["closing_at"] = None  # 새로고침/다시 열기면 종료 취소
        if path in ("/", "/index.html"):
            # 창이 열리자마자 "로딩 중" 화면을 바로 보여주고, 진짜 화면(/app)이 준비되면 그쪽으로 넘어간다
            if not self._host_ok():
                return self._send(403, "forbidden", "text/plain")
            return self._send(200, LOADING_HTML, "text/html; charset=utf-8")
        if path == "/app":
            if not self._host_ok():
                return self._send(403, "forbidden", "text/plain")
            html = load_app_html()
            return self._send(200, html, "text/html; charset=utf-8")
        if path == "/local/who":  # 이미 켜져 있는지 확인용 (읽을 정보 없음)
            return self._send(200, json.dumps({"app": "banwol-proxy4", "version": PROXY_VERSION}),
                              extra={"Access-Control-Allow-Origin": "null"})
        if path.startswith("/local/") or path.startswith("/api/"):
            if not self._guard():
                return
            return self._route()
        self._send(404, "not found", "text/plain")

    def _other(self):
        path = self.path.split("?", 1)[0]
        if path.startswith("/local/") or path.startswith("/api/"):
            if not self._guard():
                return
            return self._route()
        self._send(404, "not found", "text/plain")

    def _route(self):
        path, _, query = self.path.partition("?")
        try:
            if path == "/local/closing":  # 창이 닫히는 중. 몇 초 안에 다시 요청이 없으면 종료
                state["closing_at"] = time.time() + CLOSE_GRACE_SEC
                return self._send(200, json.dumps({"ok": True}))
            if path == "/local/ping":
                state["closing_at"] = None
                state["last_ping"] = time.time()
                state["pinged"] = True
                return self._send(200, json.dumps({"ok": True, "version": PROXY_VERSION}))
            if path == "/local/quit":
                self._send(200, json.dumps({"ok": True}))
                threading.Thread(target=lambda: (time.sleep(0.3), os._exit(0)), daemon=True).start()
                return
            if path == "/local/config":
                if self.command == "GET":
                    return self._send(200, json.dumps(read_json(CONFIG_FILE), ensure_ascii=False))
                if self.command == "PUT":
                    data = json.loads(self._read_body().decode("utf-8") or "{}")
                    if not isinstance(data, dict):
                        raise ValueError("객체여야 합니다")
                    with _lock:
                        cur = read_json(CONFIG_FILE)
                        cur.update(data)
                        write_json(CONFIG_FILE, cur)
                    return self._send(200, json.dumps({"ok": True}))
            if path == "/local/layout":
                if self.command == "GET":
                    return self._send(200, json.dumps(read_json(LAYOUT_FILE), ensure_ascii=False))
                if self.command == "PUT":
                    data = json.loads(self._read_body().decode("utf-8") or "{}")
                    if not isinstance(data, dict):
                        raise ValueError("객체여야 합니다")
                    with _lock:
                        write_json(LAYOUT_FILE, data)
                    return self._send(200, json.dumps({"ok": True}))
            if path == "/local/sms" and self.command == "POST":
                return self._sms()
            if path == "/local/erp" and self.command == "POST":
                return self._erp()
            if path == "/local/erp/reset" and self.command == "POST":
                self._read_body()  # 본문을 읽어 비워야 연결을 재사용하는 다음 요청이 깨지지 않는다
                _erp_reset()
                return self._send(200, json.dumps({"ok": True}))
            if path.startswith("/local/export/") and self.command == "POST":
                return self._export(path.rsplit("/", 1)[1])
            if path.startswith("/api/"):
                return self._forward(path, query)
            self._send(404, json.dumps({"message": "없는 경로입니다."}))
        except Exception as e:
            log("처리 오류 %s %s: %s" % (self.command, path, e))
            self._send(500, json.dumps({"message": "프록시 오류: %s" % e}, ensure_ascii=False))

    def _forward(self, path, query):
        body = self._read_body() if self.command in ("POST", "PUT", "PATCH", "DELETE") else None
        headers = {"User-Agent": "banwol-proxy"}
        for h in ("Authorization", "Content-Type", "Accept"):
            if self.headers.get(h):
                headers[h] = self.headers[h]
        try:
            code, data, ctype = upstream_request(self.command, path + ("?" + query if query else ""), body, headers)
        except Exception as e:
            log("전달 실패 %s %s: %s" % (self.command, path, e))
            return self._send(502, json.dumps({"message": "근태 서버에 연결할 수 없습니다: %s" % e}, ensure_ascii=False))
        self._send(code, data, ctype)

    def _sms(self):
        """SolAPI 문자 발송. 키·시크릿·발신번호는 이 PC 설정 파일(sms_key, sms_secret, sms_from)에서 읽는다.
        화면에서 사람이 확인 창의 발송 버튼을 눌렀을 때만 호출된다(자동·반복 발송 없음)."""
        import hmac, uuid, re as _re
        from datetime import datetime as _dt, timezone as _tz
        data = json.loads(self._read_body().decode("utf-8") or "{}")
        msgs = data.get("messages") or []
        cfg = read_json(CONFIG_FILE)
        key, sec, frm = str(cfg.get("sms_key") or "").strip(), str(cfg.get("sms_secret") or "").strip(), _re.sub(r"\D", "", str(cfg.get("sms_from") or ""))
        if not key or not sec or not frm:
            return self._send(400, json.dumps({"message": "설정 탭에서 SolAPI 키·시크릿·발신번호를 먼저 입력하십시오."}, ensure_ascii=False))
        if not isinstance(msgs, list) or not msgs or len(msgs) > 200:
            return self._send(400, json.dumps({"message": "발송 대상은 1~200건이어야 합니다."}, ensure_ascii=False))
        out = []
        for m in msgs:
            to = _re.sub(r"\D", "", str((m or {}).get("to") or ""))
            text = str((m or {}).get("text") or "").strip()
            if not _re.match(r"^01\d{8,9}$", to) or not text or len(text) > 500:
                return self._send(400, json.dumps({"message": "번호 또는 내용이 올바르지 않습니다: %s" % to[-4:]}, ensure_ascii=False))
            out.append({"to": to, "from": frm, "text": text})
        date = _dt.now(_tz.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
        salt = uuid.uuid4().hex
        sig = hmac.new(sec.encode("utf-8"), (date + salt).encode("utf-8"), hashlib.sha256).hexdigest()
        req = urllib.request.Request("https://api.solapi.com/messages/v4/send-many/detail",
            data=json.dumps({"messages": out}, ensure_ascii=False).encode("utf-8"), method="POST",
            headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "banwol-proxy",
                     "Authorization": "HMAC-SHA256 apiKey=%s, date=%s, salt=%s, signature=%s" % (key, date, salt, sig)})
        try:
            with urllib.request.urlopen(req, timeout=30, context=make_ssl_context()) as r:
                code, body = r.status, r.read()
        except urllib.error.HTTPError as e:
            code, body = e.code, e.read()
        except Exception as e:
            log("문자 발송 실패: %s" % e)
            return self._send(502, json.dumps({"message": "문자 서버에 연결할 수 없습니다: %s" % e}, ensure_ascii=False))
        log("문자 발송 요청 %d건 → %s" % (len(out), code))
        self._send(code, body)

    def _erp(self):
        """사내 시스템(설정 탭에서 이 PC에만 저장한 주소)으로 조회 요청을 대신 보낸다.
        - 주소는 설정 파일(erp_profile.base)에서만 읽고, 사내망 주소(사설 IP)만 허용한다.
        - 로그인·조회 요청만 통과시킨다(저장·수정·삭제 성격의 요청은 막는다).
        - 요청 내용(비밀번호 포함)은 기록하지 않는다."""
        data = json.loads(self._read_body().decode("utf-8") or "{}")
        path, fields = str(data.get("path") or ""), data.get("fields") or {}
        if not path.startswith("/") or "//" in path or ".." in path or "?" in path or "#" in path or len(path) > 200:
            return self._send(400, json.dumps({"message": "요청 경로가 올바르지 않습니다."}, ensure_ascii=False))
        if not isinstance(fields, dict) or len(fields) > 30:
            return self._send(400, json.dumps({"message": "요청 내용이 올바르지 않습니다."}, ensure_ascii=False))
        sv = _erp_save_rule()
        is_save = _erp_save_ok(sv, path, fields)
        for k, v in fields.items():
            lim = 100000 if (is_save and k == sv["paramsKey"]) else 4000
            if not isinstance(v, str) or len(v) > lim:
                return self._send(400, json.dumps({"message": "요청 내용이 올바르지 않습니다."}, ensure_ascii=False))
            if is_save and k == sv["methodKey"]:
                continue
            if len(v) <= 30 and _ERP_BLOCK.match(v.strip()):
                return self._send(403, json.dumps({"message": "허용되지 않는 요청입니다(조회·로그인과 설정에 지정한 등록 요청만 가능)."}, ensure_ascii=False))
        try:
            base = _erp_base()
        except ValueError as e:
            return self._send(400, json.dumps({"message": str(e)}, ensure_ascii=False))
        with _erp_lock:  # 한 번에 하나씩, 너무 빠르게 연달아 보내지 않는다
            wait = 0.3 - (time.time() - _erp["last"])
            if wait > 0:
                time.sleep(wait)
            if _erp["base"] != base:
                _erp_reset()
                _erp["base"] = base
            hdr = {"Content-Type": "application/x-www-form-urlencoded; charset=UTF-8", "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) banwol-proxy/" + PROXY_VERSION}
            hdr.update(_erp_extra_headers())
            req = urllib.request.Request(base + path, data=urllib.parse.urlencode(fields).encode("utf-8"), headers=hdr)
            try:
                with _erp["op"].open(req, timeout=60) as r:
                    body = r.read(20 * 1024 * 1024)
                    code, ctype = r.status, r.headers.get("Content-Type", "text/plain; charset=utf-8")
            except urllib.error.HTTPError as e:
                body, code, ctype = e.read(), e.code, e.headers.get("Content-Type", "text/plain")
            except Exception as e:
                log("사내 시스템 요청 실패: %s" % e)
                return self._send(502, json.dumps({"message": "사내 시스템에 연결할 수 없습니다(회사망인지 확인): %s" % e}, ensure_ascii=False))
            finally:
                _erp["last"] = time.time()
        log("사내 시스템 요청 %s → %s%s" % (path, code, " (등록)" if is_save else ""))
        self._send(code, body, ctype)

    def _rows_xlsx(self, data):
        rows = data.get("rows")
        if not isinstance(rows, list) or not rows or len(rows) > 20000 or any(not isinstance(r, list) or len(r) > 60 for r in rows):
            return self._send(400, json.dumps({"message": "출력할 데이터가 올바르지 않습니다."}, ensure_ascii=False))
        import openpyxl
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = (str(data.get("sheet") or "Sheet1")[:31]) or "Sheet1"
        for r in rows:
            ws.append([("" if c is None else (c if isinstance(c, (int, float)) else str(c))) for c in r])
        with tempfile.TemporaryDirectory(prefix="banwol_out_") as d:
            p = os.path.join(d, "rows.xlsx")
            wb.save(p)
            with open(p, "rb") as f:
                return self._send(200, f.read(), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

    def _export(self, kind):
        data = json.loads(self._read_body().decode("utf-8") or "{}")
        if kind == "rows":  # 표 데이터(행 목록)를 그대로 엑셀 한 장으로
            return self._rows_xlsx(data)
        sheets = data.get("sheets") or []
        if not sheets:
            return self._send(400, json.dumps({"message": "출력할 데이터가 없습니다."}, ensure_ascii=False))
        with tempfile.TemporaryDirectory(prefix="banwol_out_") as d:
            if kind == "xlsx":
                p = os.path.join(d, "out.xlsx")
                build_status_workbook(sheets, p)
                with open(p, "rb") as f:
                    return self._send(200, f.read(), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
            if kind == "html":
                p = os.path.join(d, "out.html")
                build_status_html(sheets, p, stamp=data.get("stamp", ""), auto_print=True)
                with open(p, "rb") as f:
                    return self._send(200, f.read(), "text/html; charset=utf-8")
            if kind == "pdf":
                h = os.path.join(d, "out.html")
                pdf = os.path.join(d, "out.pdf")
                build_status_html(sheets, h, stamp=data.get("stamp", ""), auto_print=False)
                if not html_to_pdf(h, pdf):
                    return self._send(501, json.dumps({"message": "PDF 변환에 실패했습니다(엣지/크롬을 찾지 못했거나 변환 오류)."}, ensure_ascii=False))
                with open(pdf, "rb") as f:
                    return self._send(200, f.read(), "application/pdf")
        self._send(404, json.dumps({"message": "없는 출력 형식입니다."}, ensure_ascii=False))


# ── 사내 시스템(ERP) 조회 중계: 주소·프로그램명은 이 파일에 없고, 이 PC 설정 파일의 erp_profile 에만 있다 ──
import re as _re_erp
import http.cookiejar
import ipaddress
_ERP_BLOCK = _re_erp.compile(r"^(process|save|insert|update|delete|remove|create|modify|cud)", _re_erp.I)
_erp_lock = threading.Lock()
_erp = {"op": None, "base": None, "last": 0.0}


def _erp_reset():
    _erp["op"] = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    _erp["base"] = None


_ERP_HDR_OK = ("X-Requested-With", "Origin", "Referer", "Accept", "Accept-Language")


def _erp_extra_headers():
    """설정(erp_profile.headers)에 적은 화면(ajax) 요청 머리글만 덧붙인다. 허용한 이름 5개만, 값은 짧은 문자열만."""
    prof = read_json(CONFIG_FILE).get("erp_profile")
    h = (prof or {}).get("headers") if isinstance(prof, dict) else None
    out = {}
    if isinstance(h, dict):
        for k in _ERP_HDR_OK:
            v = h.get(k)
            if isinstance(v, str) and 0 < len(v) <= 300 and "\n" not in v and "\r" not in v:
                out[k] = v
    return out


def _erp_save_rule():
    """설정(erp_profile.save)에 적어 둔 '등록 요청 1종류'만 허용하기 위한 규칙. 없으면 저장 성격 요청은 전부 막힌다."""
    prof = read_json(CONFIG_FILE).get("erp_profile")
    sv = (prof or {}).get("save") if isinstance(prof, dict) else None
    if not isinstance(sv, dict):
        return None
    need = ("path", "methodKey", "method", "paramsKey", "flagKey", "flagValue")
    if any(not isinstance(sv.get(k), str) or not sv.get(k) for k in need):
        return None
    return sv


def _erp_save_ok(sv, path, fields):
    """허용 조건: 지정한 경로 + 지정한 요청 이름 + 행이 1~maxRows개 + 모든 행이 '새로 등록' 표시(수정·삭제 불가)"""
    if sv is None or path != sv["path"] or fields.get(sv["methodKey"]) != sv["method"]:
        return False
    try:
        rows = json.loads(fields.get(sv["paramsKey"]) or "")
    except Exception:
        return False
    mx = min(int(sv.get("maxRows") or 50), 200)
    if not isinstance(rows, list) or not (1 <= len(rows) <= mx):
        return False
    return all(isinstance(r, dict) and r.get(sv["flagKey"]) == sv["flagValue"] for r in rows)


def _erp_base():
    prof = read_json(CONFIG_FILE).get("erp_profile")
    b = str((prof or {}).get("base") or "").strip().rstrip("/") if isinstance(prof, dict) else ""
    u = urllib.parse.urlparse(b)
    if u.scheme not in ("http", "https") or not u.hostname:
        raise ValueError("설정 탭에서 ERP 연결 설정을 먼저 넣어 주십시오.")
    try:
        ip = ipaddress.ip_address(u.hostname)
        ok = ip.is_private and not ip.is_loopback and not ip.is_link_local
    except ValueError:
        ok = False
    if not ok:
        raise ValueError("사내망 주소(사설 IP)만 사용할 수 있습니다.")
    return b


_erp_reset()


# ── 근태 서버로 요청 전달 (연결을 재사용해서 빠르게) ──
_tl = threading.local()
_UP = urllib.parse.urlparse(BASE_URL)


def _new_conn():
    if _UP.scheme == "https":
        return http.client.HTTPSConnection(_UP.hostname, _UP.port or 443, timeout=UPSTREAM_TIMEOUT, context=get_ssl_ctx())
    return http.client.HTTPConnection(_UP.hostname, _UP.port or 80, timeout=UPSTREAM_TIMEOUT)


def upstream_request(method, path_query, body, headers):
    """(상태코드, 본문, Content-Type). 재사용하던 연결이 끊겼으면 한 번 새 연결로 다시 시도"""
    last = None
    for attempt in (0, 1):
        conn = getattr(_tl, "conn", None) if attempt == 0 else None
        if conn is None:
            conn = _new_conn()
        try:
            hdrs = dict(headers)
            hdrs["Connection"] = "keep-alive"
            conn.request(method, path_query, body=body, headers=hdrs)
            r = conn.getresponse()
            data = r.read()
            _tl.conn = conn
            return r.status, data, r.getheader("Content-Type", "application/json")
        except Exception as e:
            last = e
            try:
                conn.close()
            except Exception:
                pass
            _tl.conn = None
    raise last


for _m in ("POST", "PUT", "DELETE", "PATCH", "HEAD"):
    setattr(Handler, "do_" + _m, Handler._other)




# ════════════════════════════════════════════════════════════════════
# 근태현황표 엑셀/PDF/인쇄용 HTML 만들기 — 기존 py 프로그램(dy_v33.py)의 출력 코드를 그대로 옮긴 부분
# ════════════════════════════════════════════════════════════════════
from pathlib import Path
from datetime import datetime
import re

SHEET_NOTES = (
    "* 교대근무자는 휴게시간을 포함하여 상기와 같이 근무했음을 확인합니다.",
    "* 본 근태현황표의 근무시간은 인정(조정)시간 기준이며, 실제 출퇴근 기록보다 우선합니다.",
    "* 위 자료는 WorksAdmin 데이터를 출력한 것이며, 원본은 WorksAdmin에 있습니다.",
)

CONFIRM_TEXT = "✔ 확인"



def fmt_colon(hhmm: str) -> str:
    s = (hhmm or "").strip()
    if len(s) == 4 and s.isdigit():
        return f"{s[:2]}:{s[2:]}"
    return ""


def fit_note(text: str, width: float, height: float, base: float = 9.0, minimum: float = 5.5,
             step: float = 0.5, line_h: float = 1.28):
    """'내 용' 칸 글씨 자동 축소 (엑셀·PDF용 추정). width/height/글씨크기는 같은 단위(pt 또는 px).
    base부터 minimum까지 줄여가며 칸에 다 들어가는 가장 큰 크기를 고르고, 그래도 넘치면 끝을 '…'로 줄인다.
    반환: (글씨크기, 표시할 글)"""
    text = (text or "").strip()
    if not text:
        return base, ""

    def cw(ch, size):
        if ch == " ":
            return size * 0.3
        return size * (1.0 if ord(ch) >= 0x2E80 else 0.58)

    def n_lines(t, size):
        avail = max(1.0, width) * 0.94
        total = 0
        for para in t.split("\n"):
            cur, lines = 0.0, 1
            for word in para.split(" "):
                w = sum(cw(c, size) for c in word)
                sp = cw(" ", size) if cur else 0
                if cur and cur + sp + w > avail:
                    lines += 1
                    cur = 0.0
                    sp = 0
                if w > avail:  # 한 단어가 한 줄보다 길면 글자 단위로 끊김
                    for c in word:
                        if cur + cw(c, size) > avail:
                            lines += 1
                            cur = 0.0
                        cur += cw(c, size)
                else:
                    cur += sp + w
            total += lines
        return total

    def fits(t, size):
        return n_lines(t, size) * size * line_h <= height

    size = base
    while size >= minimum - 1e-9:
        if fits(text, size):
            return size, text
        size -= step
    size = minimum
    t = text
    while len(t) > 1 and not fits(t + "…", size):
        t = t[:-1].rstrip()
    return size, t + "…"


def sheet_time_lines(row: dict):
    """근무시간 칸 두 줄: (위: 수정출퇴근, 아래: 비콘 출퇴근)"""
    a_s, a_e = row.get("adj_start", "-"), row.get("adj_end", "-")
    top = "" if (a_s == "-" and a_e == "-") else f"{fmt_colon(a_s)}~{fmt_colon(a_e)}"
    ci, co = row.get("check_in", "-"), row.get("check_out", "-")
    bottom = "~" if (ci == "-" and co == "-") else f"{'' if ci == '-' else ci}~{'' if co == '-' else co}"
    return top, bottom


def sheet_tiers(blocks: dict, edit_mode: bool = False):
    """[(왼쪽 제목, 왼쪽 블록, 오른쪽 제목, 오른쪽 블록 또는 None)] — 주간은 맨 위, 인원은 전부 왼쪽, 미배치는 맨 아래"""
    tiers = []
    if edit_mode or blocks["주간"]["n"] > 0:
        tiers.append(("주간", "주간", "주간", None))
    tiers.append(("A조", "A", "B조", "B"))
    tiers.append(("C조", "C", "D조", "D"))
    if edit_mode or blocks["미배치"]["n"] > 0:
        tiers.append(("미배치", "미배치", "", None))
    return tiers


def sheet_tier_rows(blocks: dict, lb, rb) -> int:
    nl = blocks[lb]["n"] if lb else 0
    nr = blocks[rb]["n"] if rb else 0
    return max(nl, nr) + 1  # 손으로 추가할 빈 줄 1칸


def date_title(work_date: str) -> str:
    try:
        d = datetime.strptime(work_date, "%Y-%m-%d")
        return f"{d.year} 년 {d.month} 월 {d.day} 일"
    except ValueError:
        return work_date


def _safe_sheet_name(name: str, used: set) -> str:
    base = re.sub(r"[\[\]:*?/\\]", " ", name or "근태현황").strip()[:28] or "근태현황"
    cand, n = base, 2
    while cand in used:
        cand = f"{base[:26]}_{n}"
        n += 1
    used.add(cand)
    return cand


def build_status_workbook(sheets: list, path: str):
    """sheets: sheet_entry() 결과 목록 → 인쇄용 엑셀(A4 세로, 파트당 1시트) 저장"""
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
    from openpyxl.worksheet.properties import PageSetupProperties
    from openpyxl.cell.rich_text import CellRichText, TextBlock
    from openpyxl.cell.text import InlineFont

    FONT = "맑은 고딕"
    hair = Side(style="hair", color="808080")
    thick = Side(style="medium", color="000000")
    gray = PatternFill("solid", fgColor="D9D9D9")
    light = PatternFill("solid", fgColor="EDEDED")
    center = Alignment(horizontal="center", vertical="center", wrap_text=True)

    def outline(ws, r1, c1, r2, c2, side):
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                cell = ws.cell(r, c)
                b = cell.border
                cell.border = Border(
                    left=side if c == c1 else b.left, right=side if c == c2 else b.right,
                    top=side if r == r1 else b.top, bottom=side if r == r2 else b.bottom)

    def inner(ws, r1, c1, r2, c2):
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                ws.cell(r, c).border = Border(left=hair, right=hair, top=hair, bottom=hair)

    wb = Workbook()
    wb.remove(wb.active)
    used = set()
    for sh in sheets:
        blocks = sh["blocks"]
        ws = wb.create_sheet(_safe_sheet_name(sh.get("title"), used))
        for i, w in enumerate([11, 15, 6.5, 14, 11] * 2, start=1):
            ws.column_dimensions[chr(64 + i)].width = w

        ws.merge_cells("A1:E3")
        ws["A1"] = f"{sh.get('title', '')} 근태 현황"
        ws["A1"].font = Font(name=FONT, size=20, bold=True)
        ws["A1"].alignment = center
        ws.merge_cells("A4:E4")
        ws["A4"] = date_title(sh.get("date", ""))
        ws["A4"].font = Font(name=FONT, size=11, bold=True)
        ws["A4"].alignment = Alignment(horizontal="left", vertical="center")

        ap = sh.get("approvals") or {"tam": [], "mid": [], "boss": None}
        ws.merge_cells("F1:F4")
        ws["F1"] = "결\n재"
        ws["F1"].alignment = center
        ws["F1"].font = Font(name=FONT, size=10, bold=True)
        boxes = [("담당", "G", "H", ap["tam"])]
        if ap["mid"]:
            boxes += [("", "I", "I", ap["mid"]), ("부서장", "J", "J", [ap["boss"]] if ap["boss"] else [])]
        else:
            boxes += [("부서장", "I", "J", [ap["boss"]] if ap["boss"] else [])]
        for ttl, c1, c2, names in boxes:
            if c1 != c2:
                ws.merge_cells(f"{c1}1:{c2}1")
                ws.merge_cells(f"{c1}2:{c2}4")
            else:
                ws.merge_cells(f"{c1}2:{c1}4")
            ws[f"{c1}1"] = ttl
            ws[f"{c1}1"].alignment = center
            ws[f"{c1}1"].font = Font(name=FONT, size=9, bold=True)
            names = [n for n in names if n]
            if names:
                ws[f"{c1}2"] = "\n".join(f"{n} ✔" for n in names)
                ws[f"{c1}2"].font = Font(name=FONT, size=11 if len(names) <= 2 else (9 if len(names) == 3 else 8),
                                         bold=True, color="166534")
            ws[f"{c1}2"].alignment = center
        inner(ws, 1, 6, 4, 10)
        outline(ws, 1, 6, 4, 10, thick)
        for rr in range(1, 5):
            ws.row_dimensions[rr].height = 18
        ws.row_dimensions[5].height = 8

        r = 6
        for ltitle, lb, rtitle, rb in sheet_tiers(blocks):
            n = sheet_tier_rows(blocks, lb, rb)
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
            ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=10)
            ws.cell(r, 1, ltitle)
            ws.cell(r, 6, rtitle)
            inner(ws, r, 1, r + 1 + n, 10)
            for c in (1, 6):
                ws.cell(r, c).font = Font(name=FONT, size=11, bold=True)
                ws.cell(r, c).alignment = center
            for c in range(1, 11):
                ws.cell(r, c).fill = gray
            ws.row_dimensions[r].height = 20
            for off in (0, 5):
                for i, h in enumerate(("성 명", "근무시간", "연장", "내 용", "서 명")):
                    cell = ws.cell(r + 1, 1 + off + i, h)
                    cell.font = Font(name=FONT, size=10, bold=True)
                    cell.alignment = center
                    cell.fill = light
            ws.row_dimensions[r + 1].height = 20
            for k in range(n):
                rr = r + 2 + k
                ws.row_dimensions[rr].height = 36
                for off, blk in ((0, lb), (5, rb)):
                    for i in range(5):
                        ws.cell(rr, 1 + off + i).alignment = center
                    row = blocks[blk]["rows"][k] if (blk and k < len(blocks[blk]["rows"]) and k < blocks[blk]["n"]) else None
                    if row is None:
                        continue
                    top, bottom = sheet_time_lines(row)
                    ws.cell(rr, 1 + off, row.get("name", "")).font = Font(name=FONT, size=11, bold=True)
                    ws.cell(rr, 2 + off).value = CellRichText(
                        TextBlock(InlineFont(rFont=FONT, sz=11, b=True, color="1F3A8A"), top + "\n"),
                        TextBlock(InlineFont(rFont=FONT, sz=8, color="666666"), bottom))
                    ot = row.get("overtime", "-")
                    ws.cell(rr, 3 + off, "" if ot == "-" else ot).font = Font(name=FONT, size=10)
                    nsz, ntxt = fit_note(row.get("note_raw", ""), 14 * 5.4, 34, base=9, minimum=5.5)
                    ws.cell(rr, 4 + off, ntxt).font = Font(name=FONT, size=nsz)
                    if row.get("dept_confirm") == "완료":
                        ws.cell(rr, 5 + off, CONFIRM_TEXT).font = Font(name=FONT, size=9, bold=True, color="15803D")
            outline(ws, r, 1, r + 1 + n, 5, thick)
            outline(ws, r, 6, r + 1 + n, 10, thick)
            r += 2 + n

        r += 1
        for t in SHEET_NOTES:
            ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
            ws.cell(r, 1, t).font = Font(name=FONT, size=9)
            r += 1
        ws.merge_cells(start_row=r - 3, start_column=8, end_row=r - 1, end_column=10)
        ws.cell(r - 3, 8, "신대양제지반월(주)").font = Font(name=FONT, size=13, bold=True, color="1F4E9E")
        ws.cell(r - 3, 8).alignment = Alignment(horizontal="right", vertical="center")

        ws.page_setup.paperSize = ws.PAPERSIZE_A4
        ws.page_setup.orientation = "portrait"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 1
        ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
        ws.print_options.horizontalCentered = True
        ws.page_margins.left = ws.page_margins.right = 0.4
        ws.page_margins.top = ws.page_margins.bottom = 0.5
        ws.print_area = f"A1:J{r}"
    wb.save(path)


def find_pdf_browsers():
    """PDF 변환에 쓸 수 있는 크롬/엣지 실행 파일 경로 목록 (크롬 먼저, 엣지 다음)"""
    import shutil
    chrome, edge = [], []
    for env in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.environ.get(env)
        if not base:
            continue
        chrome.append(os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"))
        edge.append(os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"))
    cands = chrome + edge + ["/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser"]
    for name in ("chrome", "google-chrome", "chromium", "msedge"):
        p = shutil.which(name)
        if p:
            cands.append(p)
    out = []
    for c in cands:
        if os.path.isfile(c) and c not in out:
            out.append(c)
    return out


def html_to_pdf(html_path: str, pdf_path: str, timeout: int = 60) -> bool:
    """크롬/엣지를 화면 없이 실행해 HTML을 PDF로 저장. 브라우저와 옵션을 바꿔 가며 되는 것을 찾는다. 실패 이유는 로그에 남긴다"""
    import subprocess
    import tempfile
    import shutil
    exes = find_pdf_browsers()
    if not exes:
        log("PDF 실패: 엣지/크롬을 찾지 못함")
        return False
    url = Path(html_path).as_uri()
    kw = {}
    if sys.platform.startswith("win"):
        kw["creationflags"] = 0x08000000  # CREATE_NO_WINDOW
    for exe in exes:
        # (이름, 옵션) — 맨 앞이 직접 실행해서 확인된 가장 단순한 옵션
        variants = [
            ("기본", ["--headless=new", "--disable-gpu", "--no-pdf-header-footer"]),
            ("기본+대기", ["--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--no-first-run", "--no-sandbox", "--virtual-time-budget=4000"]),
            ("옛방식", ["--headless", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf-no-header", "--no-sandbox"]),
        ]
        for vname, flags in variants:
            prof = tempfile.mkdtemp(prefix="banwol_pdf_")
            try:
                try:
                    if os.path.exists(pdf_path):
                        os.remove(pdf_path)
                except OSError:
                    pass
                cmd = [exe] + flags + ["--user-data-dir=" + prof, "--print-to-pdf=" + pdf_path, url]
                try:
                    r = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                                       timeout=timeout, **kw)
                    err = (r.stderr or b"").decode("utf-8", "replace").strip()[-300:]
                    if os.path.isfile(pdf_path) and os.path.getsize(pdf_path) > 1000:
                        return True
                    log("PDF 실패 [%s / %s]: 종료코드 %s, 파일 %s, 출력: %s" % (os.path.basename(exe), vname, r.returncode, os.path.isfile(pdf_path), err))
                except Exception as e:
                    log("PDF 실패 [%s / %s]: %s: %s" % (os.path.basename(exe), vname, type(e).__name__, e))
            finally:
                # 브라우저가 임시 폴더(lockfile)를 잠시 더 잡고 있을 수 있어서, 못 지워도 오류로 보지 않고 몇 번 시도한 뒤 넘어간다
                for _ in range(5):
                    shutil.rmtree(prof, ignore_errors=True)
                    if not os.path.exists(prof):
                        break
                    time.sleep(0.4)
    return False


def build_status_html(sheets: list, path: str, stamp: str = "", auto_print: bool = True):
    """sheets: sheet_entry() 목록 → 인쇄용 HTML(파트당 A4 세로 1장). 브라우저에서 열면 인쇄 창이 뜬다."""
    from html import escape as E

    def names_html(names):
        names = [n for n in names if n]
        if not names:
            return ""
        fs = 13 if len(names) <= 2 else (11 if len(names) == 3 else 9)
        return "".join(f'<div style="font-size:{fs}px">{E(n)} ✔</div>' for n in names)

    pages = []
    for sh in sheets:
        blocks = sh["blocks"]
        ap = sh.get("approvals") or {"tam": [], "mid": [], "boss": None}
        boxes = [("담당", ap["tam"])]
        if ap["mid"]:
            boxes.append(("", ap["mid"]))
        boxes.append(("부서장", [ap["boss"]] if ap["boss"] else []))
        appr = '<table class="appr"><tr><td class="al" rowspan="2">결<br>재</td>' + \
               "".join(f"<th>{E(t)}</th>" for t, _ in boxes) + "</tr><tr>" + \
               "".join(f'<td class="ab">{names_html(n)}</td>' for _, n in boxes) + "</tr></table>"
        out = [f'<section class="page"><div class="top"><div class="ttl"><h1>{E(sh.get("title", ""))} 근태 현황</h1>'
               f'<div class="date">{E(date_title(sh.get("date", "")))}</div></div>{appr}</div>']
        for ltitle, lb, rtitle, rb in sheet_tiers(blocks):
            n = sheet_tier_rows(blocks, lb, rb)
            t = ['<table class="tier"><colgroup>' + "".join(
                f'<col style="width:{w}%">' for w in (6.5, 10.5, 4, 8.5, 6.5) * 2) + "</colgroup>"]
            t.append(f'<tr><th class="bar" colspan="5">{E(ltitle)}</th><th class="bar" colspan="5">{E(rtitle)}</th></tr>')
            t.append("<tr>" + "".join(f'<th class="hd">{h}</th>' for h in ("성 명", "근무시간", "연장", "내 용", "서 명") * 2) + "</tr>")
            for k in range(n):
                cells = []
                for blk in (lb, rb):
                    row = blocks[blk]["rows"][k] if (blk and k < len(blocks[blk]["rows"]) and k < blocks[blk]["n"]) else None
                    if row is None:
                        cells.append("<td></td>" * 5)
                        continue
                    top, bottom = sheet_time_lines(row)
                    ot = row.get("overtime", "-")
                    _nz, _nt = fit_note(row.get("note_raw", ""), 8.5 / 100 * 194 / 25.4 * 96 - 6, 42, base=10, minimum=7)
                    cells.append(
                        f'<td class="nm">{E(row.get("name", ""))}</td>'
                        f'<td class="tm">{f"<b>{E(top)}</b><br>" if top else ""}<small>{E(bottom)}</small></td>'
                        f'<td>{"" if ot == "-" else E(ot)}</td>'
                        f'<td class="nt" style="font-size:{_nz}px">{E(_nt)}</td>'
                        f'<td class="sg">{CONFIRM_TEXT if row.get("dept_confirm") == "완료" else ""}</td>')
                t.append("<tr>" + "".join(cells) + "</tr>")
            t.append("</table>")
            out.append("".join(t))
        leaves = sh.get("leaves")
        if leaves is not None:  # 휴가자가 없어도 빈 칸은 항상 그린다
            items = "".join(f'<span class="lvi"><b>{E(l.get("name", ""))}</b> {E(l.get("kind", ""))}</span>' for l in leaves)
            out.append(f'<table class="tier lvbox"><tr><th class="bar lvh">휴가</th><td class="lvl">{items}</td></tr></table>')
        out.append('<div class="foot"><div class="notes">' + "".join(f"<div>{E(x)}</div>" for x in (SHEET_NOTES[:-1] + (SHEET_NOTES[-1] + (f" ({stamp})" if stamp else ""),))) +
                   '</div><div class="logo">신대양제지반월(주)</div></div></section>')
        pages.append("".join(out))
    css = """
@page { size: A4 portrait; margin: 8mm; }
* { box-sizing: border-box; }
body { margin: 0; background: #e5e7eb; font-family: 'Malgun Gothic','맑은 고딕',sans-serif; color: #111; }
.bar-tools { position: sticky; top: 0; background: #1f2937; color: #fff; padding: 8px 14px; font-size: 13px; z-index: 5; }
.bar-tools button { margin-left: 10px; padding: 4px 14px; font-size: 13px; cursor: pointer; }
.page { width: 194mm; margin: 12px auto; padding: 0; background: #fff; box-shadow: 0 1px 6px rgba(0,0,0,.3); page-break-after: always; transform-origin: top left; }
.page:last-child { page-break-after: auto; }
.top { display: flex; justify-content: space-between; align-items: flex-start; padding-bottom: 6px; }
.ttl h1 { font-size: 26px; margin: 10px 0 14px 28px; }
.date { font-size: 13px; font-weight: bold; margin-left: 4px; }
.appr { border-collapse: collapse; border: 2px solid #111; }
.appr th, .appr td { border: 1px solid #111; text-align: center; font-size: 11px; }
.appr th { width: 80px; height: 20px; }
.appr .al { width: 24px; font-weight: bold; }
.appr .ab { height: 62px; vertical-align: middle; font-weight: bold; color: #166534; }
.tier { width: 100%; border-collapse: collapse; margin-bottom: 8px; border: 2px solid #111; table-layout: fixed; }
.tier th, .tier td { border: 1px solid #888; text-align: center; font-size: 12px; padding: 2px 3px; overflow: hidden; }
.tier .bar { background: #d9d9d9; font-size: 13px; height: 22px; }
.tier .hd { background: #ececec; font-size: 11px; height: 18px; }
.tier tr:not(:first-child):not(:nth-child(2)) td { height: 36px; }
.tier td:nth-child(5n+1), .tier th:nth-child(5n+1) { border-left: 2px solid #111; }
.tier .bar + .bar { border-left: 2px solid #111; }
.nm { font-weight: bold; font-size: 13px; }
.lvbox { margin-top: -4px; }
.tier .lvh { width: 6.5%; height: auto; padding: 4px 3px; }
.tier td.lvl { text-align: left; padding: 4px 10px; font-size: 12px; line-height: 1.7; }
.lvi { display: inline-block; margin-right: 14px; white-space: nowrap; }
.lvi b { font-size: 13px; }
.tm b { color: #1d4ed8; font-size: 13px; }
.tm small { color: #6b7280; font-size: 10px; }
.nt { font-size: 10px; }
.sg { color: #15803d; font-weight: bold; font-size: 11px; }
.foot { display: flex; justify-content: space-between; align-items: flex-end; margin-top: 6px; font-size: 11px; }
.logo { font-size: 17px; font-weight: bold; color: #1f4e9e; }
@media print { body { background: #fff; } .bar-tools { display: none; } .page { margin: 0; box-shadow: none; width: 194mm; } }
"""
    js = """
function fit() {
  var H = 281 / 25.4 * 96;  // A4 높이 - 여백(mm) → px
  document.querySelectorAll('.page').forEach(function (p) {
    p.style.zoom = 1;
    var h = p.scrollHeight;
    if (h > H) { p.style.zoom = (H / h).toFixed(3); }
  });
}
window.addEventListener('load', function () { fit(); if (AUTO_PRINT) { setTimeout(function () { window.print(); }, 400); } });
window.addEventListener('beforeprint', fit);
"""
    js = f"var AUTO_PRINT = {'true' if auto_print else 'false'};\n" + js
    html_doc = ('<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>근태현황 인쇄</title>'
                f"<style>{css}</style></head><body>"
                '<div class="bar-tools">인쇄 창이 자동으로 열립니다. 닫혔으면 <button onclick="window.print()">인쇄</button></div>'
                + "".join(pages) + f"<script>{js}</script></body></html>")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html_doc)



def already_running():
    """이미 이 프로그램이 켜져 있으면 그 포트 번호를 돌려준다"""
    for p in PORTS:
        try:
            with urllib.request.urlopen("http://127.0.0.1:%d/local/who" % p, timeout=1.5) as r:
                if json.loads(r.read().decode("utf-8")).get("app") == "banwol-proxy4":
                    return p
        except Exception:
            continue
    return None


def _reg_browser(exe_name):
    """윈도 레지스트리(App Paths)에 등록된 설치 경로 — 설치 위치가 달라도 찾는다"""
    try:
        import winreg
    except Exception:
        return []
    out = []
    for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
        try:
            with winreg.OpenKey(hive, "SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\App Paths\\" + exe_name) as k:
                v = winreg.QueryValueEx(k, "")[0]
                if v:
                    out.append(v)
        except Exception:
            pass
    return out


def browser_candidates():
    chrome, edge = [], []
    for env in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA", "PROGRAMW6432"):
        b = os.environ.get(env)
        if not b:
            continue
        chrome.append(os.path.join(b, "Google", "Chrome", "Application", "chrome.exe"))
        edge.append(os.path.join(b, "Microsoft", "Edge", "Application", "msedge.exe"))
    chrome += _reg_browser("chrome.exe")
    edge += _reg_browser("msedge.exe")
    seen, res = set(), []
    for x in chrome + edge:      # 크롬 먼저, 없을 때만 엣지
        if x and x not in seen and os.path.exists(x):
            seen.add(x)
            res.append(x)
    return res


def open_window(url):
    """크롬/엣지가 있으면 주소창 없는 앱 창(--app)으로, 없으면 기본 브라우저로 연다"""
    for exe in browser_candidates():
        try:
            subprocess.Popen([exe, "--app=" + url, "--window-size=1500,900"])
            return
        except Exception as e:
            log("브라우저 실행 실패 %s: %s" % (exe, e))
    webbrowser.open(url)


def watchdog(server):
    while True:
        time.sleep(1)
        now = time.time()
        ca = state.get("closing_at")
        if ca and now > ca:
            log("창이 닫혀서 종료")
            os._exit(0)
        idle = now - state["last_ping"]
        limit = IDLE_EXIT_SEC if state["pinged"] else 180  # 아직 한 번도 안 열렸으면 넉넉히
        if idle > limit:
            log("브라우저가 닫혀서 종료")
            try:
                server.shutdown()
            except Exception:
                pass
            os._exit(0)


def serve_prepare():
    try:
        get_ssl_ctx()
    except Exception as e:
        log("인증서 준비 실패: %s" % e)


_mutex_handle = [None]
MUTEX_NAME = "Local\\banwol_attendance_proxy4"  # 일반/64/32 버전이 모두 같은 이름 = 서로 동시 실행 불가
WINDOW_TITLE = "반월 근태관리"


def bring_existing_to_front():
    """이미 열려 있는 근태관리 창을 찾아 최소화를 풀고 맨 앞으로 가져온다. 찾으면 True (윈도우 전용)"""
    if os.name != "nt":
        return False
    try:
        import ctypes
        from ctypes import wintypes
        u = ctypes.windll.user32
        found = []
        EnumProc = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)

        def cb(hwnd, _):
            try:
                n = u.GetWindowTextLengthW(hwnd)
                if n > 0:
                    buf = ctypes.create_unicode_buffer(n + 1)
                    u.GetWindowTextW(hwnd, buf, n + 1)
                    t = buf.value
                    if t == WINDOW_TITLE or t.startswith(WINDOW_TITLE + " -") or t.endswith("- " + WINDOW_TITLE):
                        found.append(hwnd)
            except Exception:
                pass
            return True

        u.EnumWindows(EnumProc(cb), 0)
        if not found:
            return False
        hwnd = found[0]
        if u.IsIconic(hwnd):
            u.ShowWindow(hwnd, 9)  # SW_RESTORE
        else:
            u.ShowWindow(hwnd, 5)  # SW_SHOW
        u.keybd_event(0x12, 0, 0, 0)  # Alt를 한 번 눌러 앞으로 가져오기 제한을 푼다
        u.keybd_event(0x12, 0, 2, 0)
        u.SetForegroundWindow(hwnd)
        u.BringWindowToTop(hwnd)
        return True
    except Exception as e:
        log("창 앞으로 가져오기 실패: %s" % e)
        return False


def acquire_single():
    """하나만 실행되게 한다. 이미 켜져 있으면 새로 열지 않고, 열려 있는 창만 앞으로 가져온 뒤 False"""
    if os.name != "nt":
        p = already_running()
        if p:
            return False
        return True
    import ctypes
    k = ctypes.WinDLL("kernel32", use_last_error=True)
    k.CreateMutexW.restype = ctypes.c_void_p
    k.CreateMutexW.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_wchar_p]
    k.CloseHandle.argtypes = [ctypes.c_void_p]
    for i in range(20):  # 방금 종료 중인 프로그램이 있으면 잠깐 기다린다
        ctypes.set_last_error(0)
        h = k.CreateMutexW(None, False, MUTEX_NAME)
        if ctypes.get_last_error() != 183:  # ERROR_ALREADY_EXISTS
            _mutex_handle[0] = h
            return True
        k.CloseHandle(h)
        p = already_running()
        if p:
            if not bring_existing_to_front():
                open_window("http://127.0.0.1:%d/" % p)  # 창을 못 찾았을 때만 새 창
            return False
        time.sleep(0.3)
    # 켜져 있는 것으로 보이는데 서버는 못 찾음(시작 중이거나 종료 중): 중복 실행하지 않고 창만 찾아 본다
    bring_existing_to_front()
    return False



# ───────── 프록시 자동 업데이트 (exe 전용) ─────────
# 켜져 있는 동안 뒤에서 GitHub의 version.json 을 읽어, 새 버전이 있으면 새 exe 를 받아 검증한 뒤
# 현재 exe 를 .old 로 바꾸고 새 exe 를 원래 이름으로 저장한다. 창을 다시 띄우지 않고, 다음에 켤 때 새 버전으로 켜진다.
MANIFEST_URL = "https://raw.githubusercontent.com/sdypaperbanwol/attendance-desktop/main/version.json"
PRODUCT = "proxy4"           # version.json 안에서 이 프로그램의 항목 이름
UPDATE_SKIP_FILE = "banwol_update_skip.json"


def _ver_tuple(v):
    try:
        return tuple(int(x) for x in str(v).strip().split("."))
    except Exception:
        return None


def _exe_bits():
    return struct.calcsize("P") * 8


def _read_url(url, timeout, binary=False):
    sep = "&" if "?" in url else "?"
    full = url if url.startswith("file:") else "%s%st=%d" % (url, sep, int(time.time()))
    req = urllib.request.Request(full, headers={"User-Agent": "banwol-proxy", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=timeout, context=get_ssl_ctx()) as r:
        return r.read() if binary else r.read().decode("utf-8")


def get_manifest_url():
    try:
        with open(os.path.join(exe_dir(), "banwol_update4.json"), encoding="utf-8") as f:
            u = (json.load(f) or {}).get("manifest")
            if u:
                return u
    except Exception:
        pass
    return MANIFEST_URL


def selftest_exe(path, timeout=60):
    '''받은 exe 가 실제로 켜지는지 확인한다 (켜서 버전만 파일에 쓰고 바로 끝나게 한다)'''
    out = path + ".selftest"
    try:
        if os.path.exists(out):
            os.remove(out)
        subprocess.run([path, "--selftest", out], timeout=timeout, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        with open(out, encoding="utf-8") as f:
            return f.read().startswith("BANWOL_OK")
    except Exception as e:
        log("자체 점검 실패: %s" % e)
        return False
    finally:
        try:
            os.remove(out)
        except Exception:
            pass


def check_and_update(exe_path, manifest_url=None, bits=None, cur=None, selftest=None):
    '''새 버전이 있으면 받아서 교체한다. 결과 문자열을 돌려준다 (로그·시험용)'''
    cur = cur or PROXY_VERSION
    bits = bits or _exe_bits()
    selftest = selftest or selftest_exe
    d = os.path.dirname(exe_path)
    if not os.access(d, os.W_OK):
        return "skip:no-write"
    try:
        man = json.loads(_read_url(manifest_url or get_manifest_url(), 4)).get(PRODUCT) or {}
    except Exception as e:
        return "skip:manifest %s" % e
    newv = man.get("version")
    if not _ver_tuple(newv) or not _ver_tuple(cur) or _ver_tuple(newv) <= _ver_tuple(cur):
        return "uptodate"
    try:
        with open(os.path.join(DATA_DIR, UPDATE_SKIP_FILE), encoding="utf-8") as f:
            if (json.load(f) or {}).get("version") == newv:
                return "skip:failed-before"
    except Exception:
        pass
    item = man.get("x64" if bits == 64 else "x86") or {}
    url, sha = item.get("url"), str(item.get("sha256") or "").lower()
    if not url or len(sha) != 64:
        return "skip:no-entry"
    new_path = exe_path + ".new"
    try:
        data = _read_url(url, 120, binary=True)
        if hashlib.sha256(data).hexdigest() != sha:
            raise ValueError("해시 불일치")
        with open(new_path, "wb") as f:
            f.write(data)
        if not selftest(new_path):
            raise ValueError("새 exe 가 켜지지 않음")
        old_path = exe_path + ".old"
        if os.path.exists(old_path):
            os.remove(old_path)
        os.replace(exe_path, old_path)            # 실행 중인 exe 도 이름은 바꿀 수 있다
        try:
            os.replace(new_path, exe_path)
        except Exception:
            os.replace(old_path, exe_path)        # 실패하면 원래대로
            raise
        log("업데이트 완료 %s -> %s (다음에 켜면 새 버전)" % (cur, newv))
        return "updated:%s" % newv
    except Exception as e:
        log("업데이트 실패 %s: %s" % (newv, e))
        try:
            write_skip = os.path.join(DATA_DIR, UPDATE_SKIP_FILE)
            with open(write_skip, "w", encoding="utf-8") as f:
                json.dump({"version": newv}, f)
        except Exception:
            pass
        try:
            if os.path.exists(new_path):
                os.remove(new_path)
        except Exception:
            pass
        return "failed:%s" % e


def cleanup_old_exe():
    try:
        if getattr(sys, "frozen", False):
            o = sys.executable + ".old"
            if os.path.exists(o):
                os.remove(o)
    except Exception:
        pass


def background_update():
    time.sleep(8)   # 화면이 뜨는 동안은 건드리지 않는다
    try:
        if getattr(sys, "frozen", False):
            r = check_and_update(os.path.abspath(sys.executable))
            if not r.startswith("uptodate"):
                log("자동 업데이트: %s" % r)
    except Exception as e:
        log("자동 업데이트 오류: %s" % e)



def main():
    if "--selftest" in sys.argv:   # 자동 업데이트가 새 exe 를 점검할 때 쓰는 모드
        try:
            out = sys.argv[sys.argv.index("--selftest") + 1]
            with open(out, "w", encoding="utf-8") as f:
                f.write("BANWOL_OK %s %d" % (PROXY_VERSION, _exe_bits()))
            return 0
        except Exception:
            return 1
    cleanup_old_exe()
    state["app_url"] = get_app_url()
    if not acquire_single():
        return 0
    server = None
    for port in PORTS:
        try:
            server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
            state["port"] = port
            break
        except OSError:
            continue
    if server is None:
        log("사용 가능한 포트가 없음")
        return 1
    server.daemon_threads = True
    threading.Thread(target=watchdog, args=(server,), daemon=True).start()
    threading.Thread(target=serve_prepare, daemon=True).start()
    open_window("http://127.0.0.1:%d/" % state["port"])
    log("시작 포트 %s" % state["port"])
    threading.Thread(target=background_update, daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
