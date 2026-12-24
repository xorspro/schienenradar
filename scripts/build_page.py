#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut index.html aus src/template.html und src/data.json."""
import os

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)

with open(os.path.join(root, "src", "template.html"), encoding="utf-8") as f:
    tpl = f.read()
with open(os.path.join(root, "src", "data.json"), encoding="utf-8") as f:
    data = f.read()

assert "/*__DATA__*/" in tpl, "Platzhalter /*__DATA__*/ fehlt in src/template.html"

out = os.path.join(root, "index.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(tpl.replace("/*__DATA__*/", data))

print("index.html", round(os.path.getsize(out) / 1e6, 2), "MB")
