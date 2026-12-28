#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verify AIKitBase v4 build: zero lost URLs, zero broken local links, 152-FZ & verification checks."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    errors: list[str] = []

    # 1. Zero lost paths from snapshot
    existing_file = Path("/tmp/existing_paths.txt")
    if existing_file.is_file():
        for line in existing_file.read_text(encoding="utf-8").splitlines():
            rel = line.strip()
            if not rel or rel == ".":
                continue
            p = ROOT / rel
            if not p.exists():
                errors.append(f"MISSING_LEGACY_PATH: {rel}")

    # 2. Verification meta tags & IndexNow key
    root_html = (ROOT / "index.html").read_text(encoding="utf-8")
    for token in ["1b60dd43ab403600545c07c3feda8d33", "b8cf6032-2546-4f8e-b727-ef3dcaa016a6"]:
        if token not in root_html:
            errors.append(f"MISSING_META_TOKEN: {token}")
    if not (ROOT / "mm31indexnowkey2026.txt").is_file():
        errors.append("MISSING_INDEXNOW_KEY_FILE")

    # 3. Check every HTML file (broken local links + /ru/ 152-FZ check)
    html_files = sorted(ROOT.rglob("*.html"))
    checked_links = 0
    for f in html_files:
        rel_str = str(f.relative_to(ROOT))
        txt = f.read_text(encoding="utf-8")
        if rel_str.startswith("ru/"):
            if "fonts.googleapis.com" in txt:
                errors.append(f"RU_GOOGLE_FONTS_LEAK: {rel_str}")
            if "doi-subscribe-form" in txt:
                errors.append(f"RU_EMAIL_FORM_LEAK: {rel_str}")
        if rel_str.startswith("out/"):
            continue
        for attr, raw in re.findall(r'(?<![a-zA-Z0-9_-])(href|src)="([^"]+)"', txt):
            val = raw.strip()
            if not val or val.startswith(("#", "http://", "https://", "mailto:", "tel:", "data:", "javascript:")):
                continue
            if val.startswith("/api/"):
                continue
            # Ignore /go/ Worker routes (verified separately against Cloudflare)
            parsed = urlparse(val)
            path_part = parsed.path
            if "/go/" in path_part or path_part.startswith("go/"):
                continue
            checked_links += 1
            if path_part.startswith("/"):
                target = (ROOT / path_part.lstrip("/")).resolve()
            else:
                target = (f.parent / path_part).resolve()
            if not target.exists():
                errors.append(f"BROKEN_{attr.upper()}: {rel_str} -> {val}")

    print(f"HTML_FILES={len(html_files)} CHECKED_LOCAL_LINKS={checked_links} ERRORS={len(errors)}")
    for e in errors[:40]:
        print("ERROR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
