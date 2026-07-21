#!/usr/bin/env python3
"""Download one photo per slot from photos/MANIFEST.json into photos/.

Run this on a machine with normal internet access (it was authored in a
sandbox whose egress policy blocked everything except GitHub, so the
downloads could not be executed there):

    python3 download_photos.py            # download + compress + write CREDITS.md
    python3 download_photos.py --only bodos,grit   # subset

Sources, per manifest entry:
  - source_type "commons":  fetched via the stable Wikimedia redirect
      https://commons.wikimedia.org/wiki/Special:FilePath/<name>?width=1600
  - source_type "website":  fetches the page and extracts og:image /
      twitter:image (falls back to the largest <img src> it can see).

Images are validated (warns below 900px wide), converted to JPEG and
recompressed to <= 300 KB when Pillow is available (pip install pillow).
Slots that fail are listed at the end and left for manual drag-in, per the
handoff README. CREDITS.md is regenerated on every run from the manifest +
what actually downloaded.
"""
import io
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHOTOS = HERE / "photos"
MANIFEST = PHOTOS / "MANIFEST.json"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"}
MAX_BYTES = 300 * 1024
MIN_WIDTH = 900

try:
    from PIL import Image
except ImportError:
    Image = None
    print("note: Pillow not installed (pip install pillow) — skipping "
          "resize/compress, saving originals as-is", file=sys.stderr)


def get(url, timeout=30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(), r.headers.get("Content-Type", ""), r.geturl()


def commons_url(file_title):
    name = file_title.removeprefix("File:").replace(" ", "_")
    return ("https://commons.wikimedia.org/wiki/Special:FilePath/"
            + urllib.parse.quote(name) + "?width=1600")


META_IMG = re.compile(
    r'<meta[^>]+(?:property|name)=["\'](?:og:image|og:image:secure_url|'
    r'twitter:image(?::src)?)["\'][^>]+content=["\']([^"\']+)["\']', re.I)
META_IMG_REV = re.compile(
    r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\']'
    r'(?:og:image|og:image:secure_url|twitter:image(?::src)?)["\']', re.I)
IMG_SRC = re.compile(r'<img[^>]+src=["\']([^"\']+\.(?:jpe?g|png|webp)[^"\']*)["\']', re.I)


def find_page_image(page_url):
    html, _, final_url = get(page_url)
    text = html.decode("utf-8", "replace")
    for rx in (META_IMG, META_IMG_REV):
        m = rx.search(text)
        if m:
            return urllib.parse.urljoin(final_url, m.group(1))
    imgs = [u for u in IMG_SRC.findall(text) if "logo" not in u.lower()
            and "icon" not in u.lower()]
    if imgs:
        return urllib.parse.urljoin(final_url, imgs[0])
    raise RuntimeError("no og:image/twitter:image/<img> found on " + page_url)


def save_photo(slot, data):
    out = PHOTOS / f"{slot}.jpg"
    if Image is None:
        out.write_bytes(data)
        return out, None
    img = Image.open(io.BytesIO(data))
    img.load()
    w, h = img.size
    warn = f"only {w}px wide (wanted >= {MIN_WIDTH})" if w < MIN_WIDTH else None
    if img.mode not in ("RGB", "L"):
        img = img.convert("RGB")
    if w > 1600:
        img = img.resize((1600, round(h * 1600 / w)), Image.LANCZOS)
    for q in (85, 75, 65, 55, 45):
        buf = io.BytesIO()
        img.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() <= MAX_BYTES:
            break
    out.write_bytes(buf.getvalue())
    return out, warn


def main():
    only = None
    if "--only" in sys.argv:
        only = set(sys.argv[sys.argv.index("--only") + 1].split(","))
    entries = json.loads(MANIFEST.read_text())
    results, failures = [], []
    for e in entries:
        slot = e["slot"]
        if only and slot not in only:
            continue
        existing = next((p for p in (PHOTOS / f"{slot}.jpg",
                                     PHOTOS / f"{slot}.png") if p.exists()), None)
        if existing:
            results.append((e, existing.name, "already present", None))
            print(f"skip  {slot}: {existing.name} already exists")
            continue
        try:
            if e["source_type"] == "commons" and e.get("commons_file"):
                url = commons_url(e["commons_file"])
                data, ctype, _ = get(url)
                src_desc = e["commons_file"] + " (Wikimedia Commons)"
            elif e["source_type"] == "website" and (e.get("page_url") or e.get("website")):
                page = e.get("page_url") or e.get("website")
                img_url = find_page_image(page)
                data, ctype, _ = get(img_url)
                src_desc = img_url
            else:
                raise RuntimeError("no source in manifest")
            if not ctype.startswith("image/") and data[:4] not in (b"\xff\xd8\xff\xe0",
                    b"\xff\xd8\xff\xe1", b"\x89PNG"):
                if b"<html" in data[:400].lower():
                    raise RuntimeError("got an HTML page, not an image")
            out, warn = save_photo(slot, data)
            results.append((e, out.name, src_desc, warn))
            print(f"ok    {slot}: {out.name}  <- {src_desc}"
                  + (f"  [WARN {warn}]" if warn else ""))
        except Exception as ex:
            failures.append((e, str(ex)))
            print(f"FAIL  {slot}: {ex}", file=sys.stderr)

    write_credits(results, failures)
    print(f"\n{len(results)} downloaded/present, {len(failures)} failed.")
    if failures:
        print("Failed slots (left as <image-slot> for manual drag-in): "
              + ", ".join(e["slot"] for e, _ in failures))
        return 1
    return 0


def write_credits(results, failures):
    lines = ["# Photo credits", "",
             "Sources per slot. Entries marked **(marketing)** are copyrighted "
             "business marketing images used for a personal, non-commercial "
             "guide — owner should decide whether to keep them.", ""]
    lines.append("| file | place | source | license / note |")
    lines.append("|---|---|---|---|")
    for e, fname, src, warn in sorted(results, key=lambda r: r[0]["slot"]):
        lic = e.get("license") or (
            "**(marketing)** business site image" if e["source_type"] == "website"
            else "see Commons file page")
        page = e.get("page_url") or e.get("website") or ""
        note = (e.get("note") or "")
        if warn:
            note = (note + "; " if note else "") + warn
        lines.append(f"| `{fname}` | {e['place']} | [{src}]({page}) | {lic}"
                     + (f" — {note}" if note else "") + " |")
    if failures:
        lines += ["", "## Not sourced (slot left empty)", ""]
        for e, err in failures:
            lines.append(f"- `{e['slot']}` — {e['place']}: {err}")
    manifest_none = [e for e in json.loads(MANIFEST.read_text())
                     if e["source_type"] == "none"]
    if manifest_none:
        lines += ["", "## No decent public photo found during research "
                      "(slot left empty)", ""]
        for e in manifest_none:
            lines.append(f"- `{e['slot']}` — {e['place']}: {e.get('note') or ''}")
    (PHOTOS / "CREDITS.md").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    sys.exit(main())
