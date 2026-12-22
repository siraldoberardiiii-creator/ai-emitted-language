#!/usr/bin/env python3
"""Pin the scroll's translator before handing control to it."""
import hashlib
import json
import os
import re
import subprocess
import sys

STARS = re.compile(r"^\*{20,}\s*$")
DIVIDER = re.compile(r"^#{40,}\s*$")
CALL = re.compile(r"^TRANSLATOR CALL:.*$", re.M)


def translator_page(text):
    for chunk in CALL.split(text)[1:]:
        lines = chunk.splitlines()
        meta = next((i for i, line in enumerate(lines)
                     if re.fullmatch(r"\s*file name\s*:\s*translator\s*", line)), None)
        if meta is None:
            continue
        fence = next((i for i in range(meta, len(lines)) if STARS.fullmatch(lines[i])), None)
        if fence is None or not re.search(
                r"^\s*language\s*:\s*python\s*$", "\n".join(lines[:fence]), re.M):
            continue
        end = next((i for i in range(fence + 1, len(lines))
                    if lines[i].startswith("# ***") or DIVIDER.fullmatch(lines[i])), len(lines))
        body = lines[fence + 1:end]
        while body and (not body[-1].strip() or STARS.fullmatch(body[-1])):
            body.pop()
        return "\n".join(body) + "\n"
    return None


def main(argv):
    if not argv:
        sys.exit(__doc__)
    scroll, rest = argv[0], argv[1:]
    try:
        with open(scroll, encoding="utf-8") as f:
            code = translator_page(f.read())
    except OSError as e:
        sys.exit(f"cannot read the scroll: {e.strerror}: {scroll}")
    if code is None:
        sys.exit("this scroll has no python page named translator")
    digest = hashlib.sha256(code.encode("utf-8")).hexdigest()
    pin = scroll + ".boot.pin"
    if rest[:1] == ["approve"]:
        with open(pin, "w", encoding="utf-8") as f:
            json.dump({"translator": digest}, f)
        print(f"pinned the translator page {digest[:10]}")
    else:
        try:
            with open(pin, encoding="utf-8") as f:
                pinned = json.load(f).get("translator")
        except (OSError, ValueError):
            pinned = None
        if pinned != digest:
            sys.exit("NOT RUN. Translator is not approved or has changed; inspect it and approve first.")
    os.makedirs("scroll_out", exist_ok=True)
    path = os.path.join("scroll_out", "translator.py")
    with open(path, "w", encoding="utf-8") as f:
        f.write(code)
    sys.exit(subprocess.call([sys.executable, path, scroll] + rest))


if __name__ == "__main__":
    main(sys.argv[1:])
