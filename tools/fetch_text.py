#!/usr/bin/env python3
"""Fetch a URL with curl and print visible text (untrusted content; no execution)."""
import re, subprocess, sys, html

def main():
    url = sys.argv[1]
    maxc = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
    pat = sys.argv[3] if len(sys.argv) > 3 else None
    r = subprocess.run(["curl", "-sL", "--max-time", "60", "-A", "Mozilla/5.0", url],
                       capture_output=True)
    t = r.stdout.decode("utf-8", "replace")
    t = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", t)
    t = re.sub(r"(?s)<[^>]+>", " ", t)
    t = html.unescape(t)
    t = re.sub(r"[ \t\r\f\v]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    if pat:
        out = []
        for m in re.finditer(pat, t, re.I):
            s = max(0, m.start() - 300); e = min(len(t), m.end() + 500)
            out.append(t[s:e].replace("\n", " "))
            if len(out) >= 6: break
        print(("\n---\n".join(out))[:maxc] or "[no match] len=%d" % len(t))
    else:
        print(t[:maxc])
    print("\n[len=%d http_bytes=%d]" % (len(t), len(r.stdout)))

main()
