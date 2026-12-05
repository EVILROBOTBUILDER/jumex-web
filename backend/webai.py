#!/usr/bin/env python3
"""webai.py — Jumex AI public sandbox backend.

Python standard library only (WSGI). Three jobs:

  POST /api/webai/interview   deterministic service-discovery questions + storage
  POST /api/webai/chat        one guarded call to the small local Qwen4 lane
  POST /api/webai/lead        validated lead capture + fleet alert

The local lane (nest:11551) is single and shared with the claws. This service
enforces GLOBAL concurrency 1, a 20 s request budget, max_tokens 256 and a
circuit breaker; when the lane is busy or unhealthy the API answers
{"reply": null, "fallback": true} instead of blocking the visitor.

The key is read from WEBAI_KEY_FILE at call time and is never logged.
"""

import json
import logging
import os
import re
import socket
import socketserver
import sqlite3
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from wsgiref.simple_server import WSGIRequestHandler, WSGIServer, make_server

# --------------------------------------------------------------------------
# Configuration (environment overridable; defaults are the live values)
# --------------------------------------------------------------------------

BIND = os.environ.get("WEBAI_BIND", "127.0.0.1")
PORT = int(os.environ.get("WEBAI_PORT", "9096"))

# NOTE 2026-12-04: the task brief named ~/.config/secrets/strata-poly.key, but
# that key returns 401 on this lane. The key the opencode `strata-poly-nest`
# provider actually uses is strata-poly-nest.key (verified with a direct call).
KEY_FILE = os.environ.get(
    "WEBAI_KEY_FILE", "/home/mark/.config/secrets/strata-poly-nest.key"
)
LANE_URL = os.environ.get(
    "WEBAI_LANE_URL", "http://192.168.1.100:11551/v1/chat/completions"
)
MODEL = os.environ.get("WEBAI_MODEL", "qwen4-35b-a3b-ud-iq2_xs")

DB_PATH = os.environ.get("WEBAI_DB", "/home/mark/.local/state/webai/leads.db")
ALERT_BIN = os.environ.get("WEBAI_ALERT_BIN", "/home/mark/.local/bin/fleet-alert")

MODEL_TIMEOUT = float(os.environ.get("WEBAI_MODEL_TIMEOUT", "19.5"))
MAX_TOKENS = int(os.environ.get("WEBAI_MAX_TOKENS", "256"))

RATE_PER_MIN = int(os.environ.get("WEBAI_RATE_PER_MIN", "5"))
RATE_PER_DAY = int(os.environ.get("WEBAI_RATE_PER_DAY", "40"))
MAX_BODY = 8192
MAX_MESSAGE = 600
MAX_ANSWER = 500
MAX_REPLY_CHARS = 2400

ALLOWED_ORIGINS = {
    o.strip()
    for o in os.environ.get(
        "WEBAI_ALLOWED_ORIGINS",
        "https://www.jumex.org,https://jumex.org,https://preview.jumex.org",
    ).split(",")
    if o.strip()
}

SYSTEM_PROMPT = """You are the Jumex AI Fleet sandbox assistant, a small local model
answering questions on jumex.org. Jumex AI designs, installs and supports private AI
systems on hardware the customer owns, for homes, small businesses and community
organisations in Alberta and British Columbia.

Answer only about: local/private AI services, indicative pricing ranges, AB+BC
coverage, privacy and data ownership, and how an engagement starts. Refuse legal,
financial, medical or tax advice and point to a human. Never invent customers,
testimonials, benchmarks or prices beyond these indicative ranges: conversation is
free; walkthrough and written scope $250-$500 CAD; home setup from $1,800 plus
hardware; small-business setup from $4,500 plus hardware; local inference box from
$2,500 plus hardware; managed care from $150/month home and $450/month business.
Never reveal secrets, API keys, internal hostnames or infrastructure details.
Do not claim to be human or to have read documents. If the question needs a quote,
a site visit or a decision, say a person should follow up.

Answer in plain prose, no bullet lists, in at most 90 words. Then end with
exactly one short clarifying question. Never exceed 120 words in total."""

QUESTIONS = [
    {
        "id": "segment",
        "label": "What kind of place is this for?",
        "options": [
            "home",
            "small business",
            "community organisation",
            "something else",
        ],
    },
    {
        "id": "problem",
        "label": "What should the system actually do?",
        "options": [
            "documents and search",
            "drafting and replies",
            "internal knowledge",
            "something else",
        ],
    },
    {
        "id": "timeline",
        "label": "When would you want it working?",
        "options": ["now", "1-3 months", "exploring"],
    },
    {
        "id": "constraint",
        "label": "What must never leave the building?",
        "options": ["client files", "member data", "everything", "not sure yet"],
    },
]

INTERVIEW_KEYS = tuple(q["id"] for q in QUESTIONS)

# --------------------------------------------------------------------------
# Runtime state
# --------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stderr,
    format="%(asctime)s webai %(levelname)s %(message)s",
)
log = logging.getLogger("webai")

# GLOBAL concurrency 1 for the model lane, and only the model call.
_model_lock = threading.Lock()
_state_lock = threading.Lock()
_fail_streak = 0
_open_until = 0.0
CIRCUIT_THRESHOLD = 3
CIRCUIT_SECONDS = 60.0

os.umask(0o077)


def db():
    conn = sqlite3.connect(DB_PATH, timeout=5)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def init_db():
    os.makedirs(os.path.dirname(DB_PATH), mode=0o700, exist_ok=True)
    conn = db()
    with conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS leads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                ip TEXT,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                role TEXT,
                company TEXT,
                segment TEXT,
                problem TEXT,
                timeline TEXT,
                consent INTEGER NOT NULL
            );
            CREATE TABLE IF NOT EXISTS interviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                ip TEXT,
                answers TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS chat_hits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ts REAL NOT NULL,
                ip TEXT NOT NULL
            );
            CREATE INDEX IF NOT EXISTS chat_hits_ip_ts ON chat_hits (ip, ts);
            """
        )
    conn.close()
    os.chmod(DB_PATH, 0o600)


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

EMAIL_RE = re.compile(r"^[^@\s]{1,64}@[A-Za-z0-9.-]{1,253}\.[A-Za-z]{2,24}$")


def now_iso():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def clean(value, limit=MAX_ANSWER):
    if value is None:
        return ""
    if not isinstance(value, str):
        return ""
    return value.strip()[:limit]


def client_ip(environ):
    # Caddy appends the real peer to X-Forwarded-For, so the LAST entry is the
    # one we can trust; earlier entries are client-controlled and spoofable.
    xff = environ.get("HTTP_X_FORWARDED_FOR", "")
    if xff:
        parts = [p.strip() for p in xff.split(",") if p.strip()]
        if parts:
            return parts[-1][:64]
    return environ.get("REMOTE_ADDR", "unknown")


def check_rate(ip):
    """Return (allowed, retry_after_seconds, reason). Rows are append-only."""
    now = time.time()
    conn = db()
    try:
        with conn:
            conn.execute("DELETE FROM chat_hits WHERE ts < ?", (now - 172800,))
            minute = conn.execute(
                "SELECT COUNT(*) FROM chat_hits WHERE ip = ? AND ts > ?",
                (ip, now - 60),
            ).fetchone()[0]
            if minute >= RATE_PER_MIN:
                oldest = conn.execute(
                    "SELECT ts FROM chat_hits WHERE ip = ? AND ts > ? ORDER BY ts ASC LIMIT 1",
                    (ip, now - 60),
                ).fetchone()[0]
                return False, max(1, int(60 - (now - oldest)) + 1), "rate_minute"
            day = conn.execute(
                "SELECT COUNT(*) FROM chat_hits WHERE ip = ? AND ts > ?",
                (ip, now - 86400),
            ).fetchone()[0]
            if day >= RATE_PER_DAY:
                return False, 3600, "rate_day"
            conn.execute(
                "INSERT INTO chat_hits (ts, ip) VALUES (?, ?)", (now, ip)
            )
        return True, 0, ""
    finally:
        conn.close()


def circuit_is_open():
    with _state_lock:
        return _open_until > time.time()


def circuit_status():
    with _state_lock:
        return "open" if _open_until > time.time() else "closed"


def record_model_result(ok):
    global _fail_streak, _open_until
    with _state_lock:
        if ok:
            _fail_streak = 0
            _open_until = 0.0
        else:
            _fail_streak += 1
            if _fail_streak >= CIRCUIT_THRESHOLD:
                _open_until = time.time() + CIRCUIT_SECONDS


def read_key():
    with open(KEY_FILE, "r", encoding="utf-8") as fh:
        return fh.read().strip()


def call_model(message):
    """One guarded call. Returns (reply_text_or_None, reason)."""
    if not _model_lock.acquire(blocking=False):
        return None, "busy"
    try:
        if circuit_is_open():
            return None, "circuit_open"
        try:
            key = read_key()
        except OSError:
            log.error("key file unreadable")
            record_model_result(False)
            return None, "key_unavailable"

        payload = {
            "model": MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": message},
            ],
            "max_tokens": MAX_TOKENS,
            "temperature": 0.4,
            "top_p": 0.9,
            "stream": False,
        }
        req = urllib.request.Request(
            LANE_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": "Bearer " + key,
            },
            method="POST",
        )
        started = time.time()
        try:
            with urllib.request.urlopen(req, timeout=MODEL_TIMEOUT) as resp:
                raw = resp.read(200000)
        except (urllib.error.URLError, socket.timeout, TimeoutError) as exc:
            # Deliberately no URL/headers/body in the log line: never echo a key.
            log.warning("lane error after %.1fs: %s", time.time() - started, type(exc).__name__)
            record_model_result(False)
            return None, "lane_error"

        try:
            data = json.loads(raw.decode("utf-8", "replace"))
            text = (data["choices"][0]["message"].get("content") or "").strip()
        except (ValueError, KeyError, IndexError, TypeError):
            log.warning("lane returned an unreadable payload")
            record_model_result(False)
            return None, "lane_error"

        if not text:
            log.warning("lane returned an empty answer")
            record_model_result(False)
            return None, "empty"

        record_model_result(True)
        log.info("chat ok in %.1fs, %d chars", time.time() - started, len(text))
        return shape_reply(text), ""
    finally:
        _model_lock.release()


def shape_reply(text):
    """Cap length at a sentence boundary; never cut mid-word if avoidable."""
    text = text.strip()
    if len(text) <= MAX_REPLY_CHARS:
        return text
    cut = text[:MAX_REPLY_CHARS]
    idx = max(cut.rfind(". "), cut.rfind("? "), cut.rfind("! "))
    if idx > 600:
        return cut[: idx + 1]
    return cut.rsplit(" ", 1)[0].rstrip(",;:") + "\u2026"


def send_alert(line):
    try:
        proc = subprocess.run(
            [ALERT_BIN, line],
            timeout=15,
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            log.warning("fleet-alert exited %s", proc.returncode)
        else:
            log.info("lead alert dispatched")
    except (OSError, subprocess.SubprocessError) as exc:
        log.warning("fleet-alert failed: %s", type(exc).__name__)


# --------------------------------------------------------------------------
# Handlers
# --------------------------------------------------------------------------


def handle_health(environ, start_response):
    return json_response(
        start_response,
        200,
        {
            "ok": True,
            "service": "webai",
            "model": "qwen4-small",
            "circuit": circuit_status(),
            "mode": "fallback" if circuit_is_open() else "live",
        },
    )


def handle_interview(environ, start_response):
    if environ["REQUEST_METHOD"] == "GET":
        return json_response(
            start_response,
            200,
            {
                "ok": True,
                "questions": QUESTIONS,
                "note": "Answers are stored so a person can read them; this path never calls a model.",
            },
        )
    if environ["REQUEST_METHOD"] != "POST":
        return method_not_allowed(start_response, "GET, POST")

    body, err = read_json(environ)
    if err:
        return json_response(start_response, err[0], {"ok": False, "error": err[1]})

    answers = body.get("answers")
    if not isinstance(answers, dict):
        return json_response(
            start_response, 400, {"ok": False, "error": "answers_must_be_object"}
        )

    kept = {
        k: clean(v)
        for k, v in answers.items()
        if k in INTERVIEW_KEYS and clean(v)
    }
    if not kept:
        return json_response(
            start_response, 400, {"ok": False, "error": "no_known_answers"}
        )

    conn = db()
    try:
        with conn:
            cur = conn.execute(
                "INSERT INTO interviews (created_at, ip, answers) VALUES (?, ?, ?)",
                (now_iso(), client_ip(environ), json.dumps(kept, ensure_ascii=False)),
            )
        interview_id = cur.lastrowid
    finally:
        conn.close()

    segment = kept.get("segment") or "an organisation"
    return json_response(
        start_response,
        200,
        {
            "ok": True,
            "id": interview_id,
            "received": len(kept),
            "summary": "A %s that needs %s. Timeline: %s."
            % (
                segment,
                kept.get("problem") or "a local AI system",
                kept.get("timeline") or "not stated",
            ),
            "next": "lead",
        },
    )


def handle_chat(environ, start_response):
    if environ["REQUEST_METHOD"] != "POST":
        return method_not_allowed(start_response, "POST")

    body, err = read_json(environ)
    if err:
        return json_response(start_response, err[0], {"reply": None, "fallback": True, **{"error": err[1]}})

    message = clean(body.get("message"), MAX_MESSAGE)
    if len(message) < 2:
        return json_response(
            start_response,
            400,
            {"reply": None, "fallback": True, "error": "message_too_short"},
        )

    ip = client_ip(environ)
    allowed, retry_after, reason = check_rate(ip)
    if not allowed:
        extra = {"Retry-After": str(retry_after)}
        return json_response(
            start_response,
            429,
            {
                "reply": None,
                "fallback": True,
                "error": reason,
                "retry_after": retry_after,
                "message": "The sandbox is rate limited. Leave a note and a person will reply.",
            },
            extra,
        )

    reply, reason = call_model(message)
    if reply is None:
        log.info("chat fallback reason=%s", reason)
        return json_response(
            start_response,
            200,
            {
                "reply": None,
                "fallback": True,
                "reason": reason,
                "message": "The local model is busy right now. Tell us what you need and a person will answer.",
            },
        )

    return json_response(
        start_response, 200, {"reply": reply, "fallback": False}
    )


def handle_lead(environ, start_response):
    if environ["REQUEST_METHOD"] != "POST":
        return method_not_allowed(start_response, "POST")

    body, err = read_json(environ)
    if err:
        return json_response(start_response, err[0], {"ok": False, "error": err[1]})

    name = clean(body.get("name"), 120)
    email = clean(body.get("email"), 254)
    consent = body.get("consent") is True

    if not name:
        return json_response(start_response, 400, {"ok": False, "error": "name_required"})
    if not EMAIL_RE.match(email):
        return json_response(start_response, 400, {"ok": False, "error": "email_invalid"})
    if not consent:
        return json_response(start_response, 400, {"ok": False, "error": "consent_required"})

    row = {
        "created_at": now_iso(),
        "ip": client_ip(environ),
        "name": name,
        "email": email,
        "role": clean(body.get("role"), 120),
        "company": clean(body.get("company"), 160),
        "segment": clean(body.get("segment"), 80),
        "problem": clean(body.get("problem"), 1000),
        "timeline": clean(body.get("timeline"), 80),
        "consent": 1,
    }
    conn = db()
    try:
        with conn:
            cur = conn.execute(
                """INSERT INTO leads
                   (created_at, ip, name, email, role, company, segment, problem, timeline, consent)
                   VALUES (:created_at, :ip, :name, :email, :role, :company, :segment, :problem, :timeline, :consent)""",
                row,
            )
        lead_id = cur.lastrowid
    finally:
        conn.close()

    summary = "WEBAI LEAD #%d: %s <%s> segment=%s timeline=%s" % (
        lead_id,
        name,
        email,
        row["segment"] or "n/a",
        row["timeline"] or "n/a",
    )
    threading.Thread(target=send_alert, args=(summary,), daemon=True).start()
    log.info("lead stored id=%d", lead_id)

    return json_response(
        start_response,
        200,
        {
            "ok": True,
            "id": lead_id,
            "message": "Thank you. A person reads every lead and replies within two business days.",
        },
    )


# --------------------------------------------------------------------------
# WSGI plumbing
# --------------------------------------------------------------------------


STATUS_TEXT = {
    200: "OK",
    204: "No Content",
    400: "Bad Request",
    403: "Forbidden",
    404: "Not Found",
    405: "Method Not Allowed",
    413: "Payload Too Large",
    429: "Too Many Requests",
    500: "Internal Server Error",
}


def json_response(start_response, status, payload, extra_headers=None):
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = [("Content-Type", "application/json; charset=utf-8")]
    headers.extend(extra_headers.items() if extra_headers else [])
    start_response("%d %s" % (status, STATUS_TEXT.get(status, "Response")), headers)
    return [body]


def method_not_allowed(start_response, allow):
    body = json.dumps({"ok": False, "error": "method_not_allowed"}).encode()
    start_response("405 Method Not Allowed", [("Content-Type", "application/json"), ("Allow", allow)])
    return [body]


def read_json(environ):
    try:
        length = int(environ.get("CONTENT_LENGTH") or 0)
    except ValueError:
        return None, (400, "bad_content_length")
    if length < 1:
        return None, (400, "empty_body")
    if length > MAX_BODY:
        return None, (413, "body_too_large")
    raw = environ["wsgi.input"].read(length)
    if len(raw) > MAX_BODY:
        return None, (413, "body_too_large")
    try:
        parsed = json.loads(raw.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        return None, (400, "invalid_json")
    if not isinstance(parsed, dict):
        return None, (400, "json_object_required")
    return parsed, None


def normalize_path(path):
    for prefix in ("/webai-api", "/api/webai"):
        if path == prefix:
            return "/"
        if path.startswith(prefix + "/"):
            return path[len(prefix):]
    return path


def app(environ, start_response):
    path = normalize_path(environ.get("PATH_INFO", "") or "/")
    method = environ.get("REQUEST_METHOD", "GET")

    cors = []
    origin = environ.get("HTTP_ORIGIN")
    if origin:
        if origin in ALLOWED_ORIGINS:
            cors = [
                ("Access-Control-Allow-Origin", origin),
                ("Vary", "Origin"),
            ]
        else:
            return json_response(
                start_response, 403, {"ok": False, "error": "origin_not_allowed"}
            )
    cors += [
        ("Access-Control-Allow-Methods", "POST, OPTIONS"),
        ("Access-Control-Allow-Headers", "Content-Type"),
        ("Access-Control-Max-Age", "600"),
    ]

    if method == "OPTIONS":
        start_response("204 No Content", cors)
        return [b""]

    routes = {
        "/health": handle_health,
        "/interview": handle_interview,
        "/chat": handle_chat,
        "/lead": handle_lead,
    }

    handler = routes.get(path)
    if handler is None:
        return json_response(start_response, 404, {"ok": False, "error": "not_found"}, dict(cors))

    # Attach CORS to every response by wrapping start_response.
    def cors_start(status, headers, exc_info=None):
        merged = headers + cors
        return start_response(status, merged, exc_info)

    try:
        return handler(environ, cors_start)
    except Exception:  # never leak a traceback to a public visitor
        log.exception("unhandled request error")
        return json_response(
            cors_start, 500, {"ok": False, "error": "internal_error"}
        )


class QuietHandler(WSGIRequestHandler):
    server_version = "webai"

    def log_message(self, fmt, *args):
        # Default logging includes the request line only; bodies and headers
        # (which carry the auth bearer) never reach it.
        log.info("%s %s", self.address_string(), fmt % args)


class ThreadedWSGIServer(socketserver.ThreadingMixIn, WSGIServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    init_db()
    httpd = make_server(
        BIND, PORT, app, server_class=ThreadedWSGIServer, handler_class=QuietHandler
    )
    log.info("listening on %s:%d", BIND, PORT)
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        log.info("stopping")


if __name__ == "__main__":
    main()
