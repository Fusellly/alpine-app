#!/usr/bin/env python3
"""Fills the page templates in src/ from site.json and writes the site to the repository root."""
import html
import json
import pathlib

root = pathlib.Path(__file__).parent
cfg = json.loads((root / "site.json").read_text())
css = (root / "src/style.css").read_text().strip()
mail = f'E-Mail: <a href="mailto:{cfg["email"]}">{cfg["email"]}</a>'
controller = "<br>".join([html.escape(cfg["name"])] + [html.escape(line) for line in cfg.get("address", [])] + [mail])
values = {"CSS": css, "EMAIL": cfg["email"], "NAME": html.escape(cfg["name"]), "DATE": cfg["date"], "CONTROLLER": controller}
for page in ["index.html", "datenschutz.html"]:
    text = (root / "src" / page).read_text()
    for key, value in values.items():
        text = text.replace("{{" + key + "}}", value)
    assert "{{" not in text, page
    (root / page).write_text(text)
print("built")
