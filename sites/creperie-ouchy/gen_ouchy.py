import json, re, html as H
P = json.load(open("/private/tmp/claude-501/-Users-elior-Desktop-prog/3902b961-764b-4343-97aa-db629c7c0c0e/scratchpad/scrape/ouchycrep/products.json"))
def txt(s): return re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()
def price(p):
    v = int(p["prices"]["price"]) / 100
    s = f"{v:.2f}"
    return s[:-3] + ".–" if s.endswith(".00") else s
def title(n):
    n = txt(n)
    letters = [c for c in n if c.isalpha()]
    if letters and sum(c.isupper() for c in letters) / len(letters) > 0.8:
        n = n.capitalize()
        for w in ("Nutella", "Kinder", "Grand Marnier", "Bounty", "BBQ", "Chocolat"):
            n = re.sub(re.escape(w), w, n, flags=re.I) if w.lower() in n.lower() else n
    return n
groups = {"galettes": [], "crepes": [], "salades": [], "glaces": [], "supp": []}
compose = None
for p in P:
    cats = [c["name"] for c in p.get("categories", [])]; name = txt(p["name"])
    if name.startswith("COMPOZEZ"): compose = p; continue
    if "Suppléments" in cats: groups["supp"].append(p)
    elif any(c.startswith("GALETTES") for c in cats): groups["galettes"].append(p)
    elif "SALADES" in cats: groups["salades"].append(p)
    elif any("GLAC" in c for c in cats) or name == "Nos glaces": groups["glaces"].append(p)
    else: groups["crepes"].append(p)
def featured(p): return any("mises en avant" in c["name"] for c in p.get("categories", []))
for k in groups: groups[k].sort(key=lambda p: (not featured(p), -int(p["prices"]["price"]), txt(p["name"])))
PHOTOS = {"BERGÈRE": "Bergere2.jpg", "ITALIENNE": "Italienne2.jpg", "NORMANDE": "Normande2.jpg", "NUTELLA": "Nutella.jpg", "FRAISES ET NUTELLA": "Fraises-et-nutella.jpg", "SALADE DE FROMAGE DE CHÉVRE CHAUD": "Salade-de-chevre-chaud.jpg"}
def desc(p): return txt(p.get("short_description") or p.get("description") or "")
def item(p):
    d = desc(p)
    dh = '<p class="it-desc">' + H.escape(d) + '</p>' if d else ''
    return '<li><div class="it-head"><span class="it-name">' + H.escape(title(p["name"])) + '</span><span class="dots"></span><span class="it-price">' + price(p) + '</span></div>' + dh + '</li>'
def section(key, h, sub=""):
    sh = '<p class="menu-sub">' + sub + '</p>' if sub else ''
    return '<div class="menu-group" id="menu-' + key + '"><h3>' + h + '</h3>' + sh + '<ul class="items">' + "".join(item(p) for p in groups[key]) + '</ul></div>'
feat = [p for p in P if txt(p["name"]) in PHOTOS]
def dish(p):
    d = desc(p); n = H.escape(title(p["name"]))
    small = '<small>' + H.escape(d) + '</small>' if d else ''
    return '<figure class="dish"><img src="img/' + PHOTOS[txt(p["name"])] + '" alt="' + n + '" loading="lazy" width="900" height="675"><figcaption><b>' + n + '</b><span>' + price(p) + '</span>' + small + '</figcaption></figure>'
feat_html = "".join(dish(p) for p in feat)
compose_desc = desc(compose).replace("GARNITURES", "Garnitures") if compose else ""
supp = ", ".join(title(p["name"]).lower() + " " + price(p) for p in groups["supp"])
tpl = open("/private/tmp/claude-501/-Users-elior-Desktop-prog/3902b961-764b-4343-97aa-db629c7c0c0e/scratchpad/ouchy_template.html").read()
page = (tpl.replace("@@FEAT@@", feat_html)
           .replace("@@GALETTES@@", section("galettes", "Galettes salées", "100 % sarrasin, sans gluten"))
           .replace("@@COMPOSE@@", H.escape(compose_desc))
           .replace("@@CREPES@@", section("crepes", "Crêpes sucrées"))
           .replace("@@SALADES@@", section("salades", "Salades", "Grandes salades d'avril à octobre"))
           .replace("@@GLACES@@", section("glaces", "Glaces et coupes", "Suppléments : " + supp)))
open("/Users/elior/Desktop/prog/opteamize-demos/sites/creperie-ouchy/index.html", "w").write(page)
print("ok", len(page), "| galettes", len(groups["galettes"]), "crêpes", len(groups["crepes"]), "salades", len(groups["salades"]), "glaces", len(groups["glaces"]))
