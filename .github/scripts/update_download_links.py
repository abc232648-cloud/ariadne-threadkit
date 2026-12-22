"""Point the page's download buttons at the newest release's files.

Reads the newest release (JSON on stdin, from GitHub's API) and rewrites the
two button links in index.md. Prints "changed" or "unchanged".
"""
import json
import re
import sys

PAGE = "index.md"
BUTTONS = {
    "dl-windows": "_x64-setup.exe",
    "dl-linux": "_amd64.deb",
}

release = json.load(sys.stdin)
assets = {a["name"]: a["browser_download_url"] for a in release.get("assets", [])}
page = open(PAGE, encoding="utf-8").read()
new_page = page

for button_id, ending in BUTTONS.items():
    url = next((u for n, u in assets.items() if n.endswith(ending)), None)
    if not url:
        sys.exit(f"No asset ending in {ending} in {release.get('tag_name')}")
    pattern = re.compile(r'(id="' + button_id + r'" href=")[^"]*(")')
    new_page, count = pattern.subn(lambda m: m.group(1) + url + m.group(2), new_page)
    if count != 1:
        sys.exit(f"Expected one {button_id} button in {PAGE}, found {count}")

if new_page != page:
    open(PAGE, "w", encoding="utf-8").write(new_page)
    print("changed")
else:
    print("unchanged")
