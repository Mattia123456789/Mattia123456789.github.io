#!/usr/bin/env python3
"""
Scansiona la cartella assets/ e genera assets/manifest.json.
Eseguilo ogni volta che aggiungi, rinomini o togli un'immagine:

    python3 generate_manifest.py

Convenzioni:
  assets/profile/            -> la prima immagine è la foto della home
  assets/backgrounds/<pagina>.jpg  -> sfondo sfocato della pagina
                                   (home, commissions, tos, about, models, skin, animations, other)
  assets/covers/<categoria>.jpg    -> immagine del riquadro in home (models, skin, animations, other)
  assets/social/<nome>.svg|png     -> logo social (x, discord, modrinth, curseforge, kofi)
  assets/footer/<nome>.svg|png     -> asset footer (tos, timezone, discord)
  assets/works/<categoria>/        -> lavori della categoria (il nome file diventa il titolo)
"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(ROOT, "assets")
IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg"}


def files_in(folder):
    path = os.path.join(ASSETS, folder)
    if not os.path.isdir(path):
        return []
    out = []
    for name in sorted(os.listdir(path)):
        if os.path.splitext(name)[1].lower() in IMG_EXT and not name.startswith("."):
            out.append(name)
    return out


def by_stem(folder):
    """Mappa nome-senza-estensione -> percorso relativo, es. {'x': 'assets/social/x.svg'}."""
    result = {}
    for name in files_in(folder):
        stem = os.path.splitext(name)[0].lower()
        result[stem] = f"assets/{folder}/{name}"
    return result


def title_from(name):
    stem = os.path.splitext(name)[0]
    return stem.replace("-", " ").replace("_", " ").strip().title()


manifest = {
    "profile": None,
    "backgrounds": by_stem("backgrounds"),
    "covers": by_stem("covers"),
    "social": by_stem("social"),
    "footer": by_stem("footer"),
    "works": {},
}

profile_files = files_in("profile")
if profile_files:
    manifest["profile"] = f"assets/profile/{profile_files[0]}"

for cat in ["models", "skin", "animations", "other"]:
    manifest["works"][cat] = [
        {"src": f"assets/works/{cat}/{name}", "title": title_from(name)}
        for name in files_in(f"works/{cat}")
    ]

out_path = os.path.join(ASSETS, "manifest.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)

total = sum(len(v) for v in manifest["works"].values())
print(f"manifest.json scritto: {total} lavori, "
      f"{len(manifest['social'])} social, {len(manifest['footer'])} asset footer, "
      f"{len(manifest['backgrounds'])} sfondi.")
