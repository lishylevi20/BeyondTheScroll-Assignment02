"""Receiver-side evidence for the mesh test (D-017).

For each registered L05 session, read that session's OWN transcript
(~/.claude/projects/<project>/<sessionId>.jsonl) and extract every cross-session message
it *received* (`<cross-session-message ... from-name="X">BODY</cross-session-message>`).
A delivery counts only if it appears in the receiver's transcript.

Usage:
    python -I scripts/agents/extract_messages.py <out.md> [--run mesh-01]
Prints a directed delivery matrix (row = sender, column = receiver) to stdout.
"""
import json
import pathlib
import re
import sys

HOME = pathlib.Path.home()
PROJ = HOME / ".claude" / "projects" / "C--Users-user-L05"
SESS = HOME / ".claude" / "sessions"
NAMES = ["L05-master", "L05-research", "L05-production", "L05-detector"]
MSG = re.compile(
    r'<cross-session-message from="[^"]*" from-name="(?P<frm>[^"]+)"[^>]*>\s*(?P<body>.*?)\s*</cross-session-message>',
    re.S,
)


def sessions() -> dict:
    out = {}
    for f in SESS.glob("*.json"):
        try:
            s = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if s.get("name") in NAMES:
            out[s["name"]] = s["sessionId"]
    return out


def strings(obj):
    """Yield every string inside a JSON record (message content may be nested)."""
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from strings(v)


def received(session_id: str):
    path = PROJ / f"{session_id}.jsonl"
    seen, rows = set(), []
    if not path.exists():
        return None
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        if rec.get("type") == "assistant":  # skip our own tool inputs / echoes
            continue
        ts = rec.get("timestamp", "")
        for s in strings(rec):
            for m in MSG.finditer(s):
                body = m.group("body").strip()
                key = (m.group("frm"), body)
                if key in seen:
                    continue
                seen.add(key)
                rows.append((ts, m.group("frm"), body))
    return rows


def main() -> int:
    out_path = pathlib.Path(sys.argv[1])
    run = sys.argv[sys.argv.index("--run") + 1] if "--run" in sys.argv else "mesh-01"
    ids = sessions()
    log, got = [], {}
    for rcv in NAMES:
        sid = ids.get(rcv)
        rows = received(sid) if sid else None
        log.append(f"\n### Received by {rcv} (session {sid or 'NOT REGISTERED'})\n")
        if rows is None:
            log.append("_No transcript found._\n")
            continue
        for ts, frm, body in rows:
            log.append(f"- `{ts}` **from {frm}**: `{body}`")
            got.setdefault((frm, rcv), []).append(body)
    out_path.write_text("\n".join(log) + "\n", encoding="utf-8")

    def has(frm, rcv, kind):
        return any(b.startswith(f"[{kind}]") and run in b for b in got.get((frm, rcv), []))

    print(f"PING/PONG round trips for {run}* (row = PING sender, col = PONG responder)")
    print("".ljust(16) + "".join(n.ljust(16) for n in NAMES))
    passes = 0
    for a in NAMES:
        cells = []
        for b in NAMES:
            if a == b:
                cells.append("-")
                continue
            ping = has(a, b, "PING")  # in b's transcript
            pong = has(b, a, "PONG")  # in a's transcript
            cell = "PASS" if ping and pong else ("FAIL" if ping or pong else "UNTESTED")
            passes += cell == "PASS"
            cells.append(f"{cell}({int(ping)}{int(pong)})")
        print(a.ljust(16) + "".join(c.ljust(16) for c in cells))
    print(f"Full mesh: {passes} of 12 links work  [cell = verdict(PING-received-by-col, PONG-received-by-row)]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
