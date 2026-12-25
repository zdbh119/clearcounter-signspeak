#!/usr/bin/env python3
"""ClearCounter server (stdlib only).

POST /api/translate {"video_url": "https://.../clip.mp4"}
  Live only when CLEARCOUNTER_LIVE=1 AND video_url given:
    - if SIGN_SPEAK_API_KEY env set (deployment): direct POST
      https://api.sign-speak.com/v1/sign/translations, model iris.5.glance,
      poll background job.
    - else (this VM): custom.signspeak2 connector helper
      ~/workspace/custom-connectors/custom.signspeak/bin/translate.py
      (surrogate credential injection; key never in app/repo/chat).
  Otherwise, and on any live error: clearly-labeled mock fallback
  (demo:true) — never presented as a real translation.
GET /api/health -> mode + model, no secrets.
"""
import http.server, json, os, subprocess, sys, time, urllib.request, urllib.error

PORT = int(os.environ.get("PORT", "8765"))
LIVE = os.environ.get("CLEARCOUNTER_LIVE") == "1"
API_KEY = os.environ.get("SIGN_SPEAK_API_KEY", "")
MODEL = os.environ.get("SIGN_SPEAK_MODEL", "iris.5.glance")
HELPER = os.path.expanduser("~/workspace/custom-connectors/custom.signspeak/bin/translate.py")
BASE = "https://api.sign-speak.com/v1"
MOCK = {"demo": True, "text": "I need to refill my prescription, please.",
        "confidence": 0.94, "model": MODEL,
        "note": "Mock fallback — not a live Sign-Speak translation."}

def normalize(body):
    """Map Sign-Speak response shapes to {text, confidence, segments}."""
    if not isinstance(body, dict): return {"text": "", "raw": body}
    text = body.get("text") or body.get("transcript") or body.get("translation") or ""
    segs = body.get("segments") or body.get("phrases") or []
    if not text and segs:
        text = " ".join(str(s.get("text", "")) for s in segs if isinstance(s, dict)).strip()
    conf = body.get("confidence")
    if conf is None and segs:
        vals = [s["confidence"] for s in segs if isinstance(s, dict) and isinstance(s.get("confidence"), (int, float))]
        conf = round(sum(vals) / len(vals), 3) if vals else None
    return {"demo": False, "text": text, "confidence": conf,
            "segments": segs, "model": MODEL, "status": body.get("status")}

def live_via_helper(video_url):
    p = subprocess.run([sys.executable, HELPER],
                       input=json.dumps({"video_url": video_url, "model": MODEL}),
                       capture_output=True, text=True, timeout=240)
    body = json.loads(p.stdout or "{}")
    if p.returncode != 0 or body.get("error"):
        raise RuntimeError(body.get("error") or p.stderr.strip()[:200] or "helper failed")
    return normalize(body)

def live_direct(video_url):
    payload = {"model": MODEL, "input": {"url": video_url},
               "sign_language": "ase", "language": "en"}
    def call(method, url, data=None):
        req = urllib.request.Request(url, data=json.dumps(data).encode() if data else None,
            method=method, headers={"Content-Type": "application/json",
                                    "Authorization": f"Bearer {API_KEY}"})
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode() or "{}")
    body = call("POST", f"{BASE}/sign/translations", payload)
    deadline = time.time() + 180
    while time.time() < deadline:
        st = str(body.get("status", "")).lower()
        if st in ("succeeded", "completed", "complete", "done", "failed", "error") or body.get("text") or body.get("segments"):
            break
        poll = body.get("status_url") or body.get("result_url")
        if not poll and body.get("id"): poll = f"{BASE}/sign/translations/{body['id']}"
        if not poll: break
        if poll.startswith("/"): poll = "https://api.sign-speak.com" + poll
        time.sleep(3); body = call("GET", poll)
    return normalize(body)

class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/api/health":
            return self._json({"ok": True, "live": LIVE, "model": MODEL,
                               "key_source": "env" if API_KEY else "custom.signspeak2 helper",
                               "mock_fallback": True})
        return super().do_GET()
    def do_POST(self):
        if self.path != "/api/translate": return self.send_error(404)
        try: req = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        except Exception: req = {}
        video_url = req.get("video_url") or req.get("url") or ""
        if not LIVE or not video_url:
            return self._json({**MOCK, "reason": "live disabled" if not LIVE else "no video_url"})
        try:
            result = live_direct(video_url) if API_KEY else live_via_helper(video_url)
            if not result.get("text"): raise RuntimeError("empty translation")
            return self._json(result)
        except Exception as e:  # honest fallback, never fake live
            return self._json({**MOCK, "live_error": str(e)[:300]})
    def _json(self, obj, code=200):
        data = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def log_message(self, *a): pass

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    print(f"ClearCounter http://localhost:{PORT} live={LIVE} model={MODEL}")
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
