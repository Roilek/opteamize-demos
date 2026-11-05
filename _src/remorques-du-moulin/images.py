#!/usr/bin/env python3
"""Prépare les images de la démo à partir des originaux téléchargés de leur site Wix.
Usage : python3 images.py <dossier_raw>   (raw = fichiers nommés par id Wix, sans extension)
"""
import json, sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "remorques-du-moulin" / "img"
RAW = Path(sys.argv[1])
C = json.loads((HERE / "content-wix.json").read_text())

def raw(i): return RAW / i.split("~")[0].split(".")[0]
def short(i): return "w" + i.split("_")[1][:10]

# photos recadrées dans les affiches promo (fractions x0, y0, x1, y1)
CROPS = {
    "sf-hb506": ("les-semaines-folles", 2, (0.005, 0.13, 0.355, 0.507)),
    "sf-champion-rouge": ("les-semaines-folles", 3, (0.0, 0.13, 0.39, 0.53)),
    "sf-plateau-bockmann": ("les-semaines-folles", 4, (0.0, 0.13, 0.405, 0.535)),
    "sf-lm125": ("les-semaines-folles", 5, (0.04, 0.135, 0.362, 0.483)),
    "sf-traveller-g2": ("les-semaines-folles", 6, (0.0, 0.13, 0.38, 0.53)),
    "sf-lm105": ("les-semaines-folles", 7, (0.012, 0.235, 0.365, 0.43)),
    "sf-champion-bleu": ("les-semaines-folles", 8, (0.012, 0.13, 0.29, 0.5)),
    "sf-fourgon-bockmann": ("les-semaines-folles", 9, (0.015, 0.215, 0.40, 0.5)),
    "lq-rkal2516": ("liquidations-remorques", 5, (0.37, 0.21, 0.99, 0.55)),
    "lq-dkal3218": ("liquidations-remorques", 6, (0.37, 0.214, 0.99, 0.543)),
    "lq-eu23": ("liquidations-remorques", 7, (0.165, 0.646, 0.49, 0.985)),
    "lq-tlal2513": ("liquidations-remorques", 8, (0.105, 0.535, 0.415, 0.99)),
    "lq-ktpb3015": ("liquidations-remorques", 9, (0.105, 0.548, 0.415, 0.985)),
    "lq-hlal4121": ("liquidations-remorques", 11, (0.478, 0.205, 0.945, 0.49)),
    "lq-master-wcf": ("liquidations-remorques", 12, (0.09, 0.53, 0.415, 0.905)),
    "lq-lm125": ("liquidations-remorques", 13, (0.572, 0.222, 0.912, 0.507)),
    "lq-ct136": ("liquidations-remorques", 14, (0.543, 0.228, 0.898, 0.7)),
    "occ-traveller-g3": ("vehicules-occasions", 2, (0.152, 0.364, 0.408, 0.782)),
}

def save(im, name, maxw=1400, q=78):
    alpha = im.mode in ("RGBA", "LA", "P") and (im.mode != "P" or "transparency" in im.info)
    im = im.convert("RGBA" if alpha else "RGB")
    im.thumbnail((maxw, maxw))
    im.save(OUT / f"{name}.webp", "WEBP", quality=q, method=5)

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    seen = set()
    for page, v in C.items():
        for i, a in v["imgs"]:
            if "Social Icon" in a or i in seen or not raw(i).exists(): continue
            seen.add(i)
            save(Image.open(raw(i)), short(i))
    for name, (page, idx, (x0, y0, x1, y1)) in CROPS.items():
        im = Image.open(raw(C[page]["imgs"][idx][0]))
        W, H = im.size
        save(im.crop((int(x0*W), int(y0*H), int(x1*W), int(y1*H))), name, 900, 82)
    print(len(seen), "images +", len(CROPS), "recadrages")
