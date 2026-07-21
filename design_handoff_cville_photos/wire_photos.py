#!/usr/bin/env python3
"""Wire downloaded photos into 'Charlottesville Guide.dc.html'.

For every photos/<slot>.jpg or .png that exists, replaces

    <image-slot id="<slot>" radius="6" placeholder="..."></image-slot>

with

    <img src="photos/<slot>.jpg" alt="<placeholder text>"
         style="width:100%;height:100%;aspect-ratio:3/2;object-fit:cover;
                border-radius:6px;display:block">

keeping the surrounding <div class="ph"> wrapper unchanged, exactly as the
handoff README specifies. Slots with no photo file are left untouched.
Idempotent: run it again after adding more photos and it fills in the rest.
A one-time backup of the original HTML is kept alongside as *.orig.html.
"""
import html as htmllib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOC = HERE / "Charlottesville Guide.dc.html"
BACKUP = HERE / "Charlottesville Guide.orig.html"
PHOTOS = HERE / "photos"

SLOT_RE = re.compile(r'<image-slot id="(?P<id>[^"]+)"(?P<attrs>[^>]*)></image-slot>')
PLACEHOLDER_RE = re.compile(r'placeholder="([^"]*)"')


def main():
    text = DOC.read_text()
    if not BACKUP.exists():
        BACKUP.write_text(text)

    wired, missing = [], []

    def repl(m):
        slot = m.group("id")
        photo = next((p for p in (PHOTOS / f"{slot}.jpg", PHOTOS / f"{slot}.png")
                      if p.exists()), None)
        if photo is None:
            missing.append(slot)
            return m.group(0)
        ph = PLACEHOLDER_RE.search(m.group("attrs"))
        alt = htmllib.escape(htmllib.unescape(ph.group(1) if ph else slot),
                             quote=True)
        wired.append(slot)
        return (f'<img src="photos/{photo.name}" alt="{alt}" '
                'style="width:100%;height:100%;aspect-ratio:3/2;'
                'object-fit:cover;border-radius:6px;display:block">')

    new = SLOT_RE.sub(repl, text)
    DOC.write_text(new)
    print(f"wired {len(wired)} slots; {len(missing)} left as placeholders"
          + (": " + ", ".join(missing) if missing else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
