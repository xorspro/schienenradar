#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut die beiden HTML-Dateien aus src/.

index.html                 Online-Variante: laedt src/data.json zur Laufzeit nach
schienenradar-offline.html Daten inline, laesst sich per Doppelklick oeffnen
"""
import hashlib
import os
import re

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)

with open(os.path.join(root, "src", "template.html"), encoding="utf-8") as f:
    tpl = f.read()
with open(os.path.join(root, "src", "data.json"), "rb") as f:
    raw = f.read()
data = raw.decode("utf-8")
version = hashlib.sha256(raw).hexdigest()[:10]

INLINE_RE = re.compile(
    r'<script id="inline-data" type="application/json">/\*__DATA__\*/</script>'
)
assert INLINE_RE.search(tpl), "Platzhalter fuer die Inline-Daten fehlt in src/template.html"

# Online: Inline-Daten entfernen, nur die Datenversion fuer den Cache eintragen
online = INLINE_RE.sub("", tpl).replace("/*__DATA_VERSION__*/", version)
with open(os.path.join(root, "index.html"), "w", encoding="utf-8", newline="") as f:
    f.write(online)

# Offline: Daten einbetten, "</" in JSON-Strings entschärfen
inline = data.replace("</", "<\\/")
offline = INLINE_RE.sub(
    lambda m: '<script id="inline-data" type="application/json">' + inline + "</script>",
    tpl,
).replace("/*__DATA_VERSION__*/", version)
with open(os.path.join(root, "schienenradar-offline.html"), "w", encoding="utf-8", newline="") as f:
    f.write(offline)

print("index.html", round(os.path.getsize(os.path.join(root, "index.html")) / 1e3, 1), "kB")
print("schienenradar-offline.html", round(os.path.getsize(os.path.join(root, "schienenradar-offline.html")) / 1e6, 2), "MB")
print("src/data.json", version)
