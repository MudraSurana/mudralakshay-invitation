"""Builds the guest-list versions of the invite from the main index.html.

Run:  python3 build.py
Edit only the main index.html; this script rewrites evenings/ and wedding-night/.
"""
import pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent
BASE = "https://mudrasurana.github.io/mudralakshay-invitation/"
ASSETS = ["logo-card.jpg", "music.mp3", "thumb.jpg", ".nojekyll"]

VERSIONS = {
    "evenings": {
        "show": "[1, 3]",                      # Sangeet, Barat Welcome & Dinner
        "dates": "2 &amp; 3 Jan 2027 · Jodhpur",
        "desc": "2 &amp; 3 Jan 2027",
        "label": "Sacred Celebrations", "heading": "Events Schedule",
        "spots": '<p><b>GARDEN</b>Sangeet, Barat Welcome &amp; Dinner</p>',
    },
    "wedding-night": {
        "show": "[3]",                         # Barat Welcome & Dinner only
        "dates": "3 Jan 2027 · Jodhpur",
        "desc": "3 Jan 2027",
        "label": "The Celebration", "heading": "Wedding Evening",
        "spots": '<p><b>GARDEN</b>Barat Welcome &amp; Dinner</p>',
    },
}

def swap(s, old, new):
    assert old in s, old[:60]
    return s.replace(old, new)

src = (ROOT / "index.html").read_text(encoding="utf-8")
for folder, v in VERSIONS.items():
    s = src
    s = swap(s, "const SHOW = null;", f"const SHOW = {v['show']};")
    s = swap(s, '<p class="top">2 &amp; 3 Jan 2027 · Jodhpur</p>', f'<p class="top">{v["dates"]}</p>')
    s = swap(s, '<span class="label">Sacred Celebrations</span><h2 class="heading">Events Schedule</h2>',
             f'<span class="label">{v["label"]}</span><h2 class="heading">{v["heading"]}</h2>')
    s = swap(s, '<p><b>GARDEN</b>Sangeet, Barat Welcome &amp; Dinner</p><p><b>COURTYARD</b>Haldi, Battisi &amp; Mayra</p>', v["spots"])
    s = s.replace("2 & 3 Jan 2027 · Amritam Palace", f"{v['desc'].replace('&amp;', '&')} · Amritam Palace")
    s = swap(s, f'<meta property="og:url" content="{BASE}">', f'<meta property="og:url" content="{BASE}{folder}/">')
    out = ROOT / folder
    (out / "photos").mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(s, encoding="utf-8")
    for a in ASSETS:
        if (ROOT / a).exists(): shutil.copy2(ROOT / a, out / a)
    for ph in (ROOT / "photos").glob("*.jpg"): shutil.copy2(ph, out / "photos" / ph.name)
    print("built", folder)
