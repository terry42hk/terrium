#!/usr/bin/env python3
"""Minimal example receiver for Event Messager. Python 3 standard library only.

It shows what a receiver must do; it is not a production server.
- Accept POST with a JSON body of exactly four fields: job, status, time, machine.
- Check the header "Authorization: Bearer <token>" against your token.
- Reply 2xx only after the notice is safely accepted. Event Messager treats
  2xx as "delivered" and anything else as "retry later".
- Treat every field as plain text to show a person. Never act on it.

Event Messager only sends to https:// URLs, so put this behind an HTTPS
reverse proxy or tunnel of your choice. It listens on 127.0.0.1 only.

    STATUS_NOTIFY_TOKEN=... python3 receiver_example.py [port]
"""
import hmac
import json
import os
import re
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

TOKEN = os.environ.get("STATUS_NOTIFY_TOKEN", "")
FIELDS = {"job", "status", "time", "machine"}
STATUSES = {"done", "needs-human", "blocked", "failed", "bad-format", "no-reply"}
SAFE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:+-]{0,99}$")
MAX_BODY = 4096


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        auth = self.headers.get("Authorization", "")
        if not TOKEN or not hmac.compare_digest(auth, "Bearer " + TOKEN):
            return self._reply(401)
        try:
            n = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            return self._reply(400)
        if n <= 0 or n > MAX_BODY:
            return self._reply(413 if n > MAX_BODY else 400)
        try:
            data = json.loads(self.rfile.read(n))
        except ValueError:
            return self._reply(400)
        if not isinstance(data, dict) or set(data) != FIELDS:
            return self._reply(422)
        if not all(isinstance(data[k], str) and SAFE.match(data[k]) for k in FIELDS):
            return self._reply(422)
        if data["status"] not in STATUSES:
            return self._reply(422)
        # Replace this print with your own push: chat message, phone notice, email.
        print("[%s] %s: %s (%s)" % (data["time"], data["job"], data["status"], data["machine"]), flush=True)
        self._reply(204)

    def _reply(self, code):
        self.send_response(code)
        self.end_headers()

    def log_message(self, *args):  # keep request lines (and headers) out of the console
        pass


if __name__ == "__main__":
    if not TOKEN:
        sys.exit("set STATUS_NOTIFY_TOKEN first")
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8787
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
