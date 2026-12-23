"""Génère les cartes de projets du profil (cards/*.svg), à afficher dans README.md.

Usage : python3 make_cards.py
Chaque carte : un aperçu en haut, puis le nom, une phrase et la plateforme.
"""
import base64
import os
from html import escape

W, H, TOP = 826, 372, 250   # taille d'une carte et hauteur de l'aperçu
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
HERE = os.path.dirname(os.path.abspath(__file__))

def data_uri(name, mime):
    with open(os.path.join(HERE, "assets", name), "rb") as f:
        return f"data:{mime};base64,{base64.b64encode(f.read()).decode()}"

def card(slug, title, desc, meta, preview):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-label="{escape(title)} : {escape(desc)}"><title>{escape(title)}</title>'
        f'<defs><clipPath id="c-{slug}"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>'
        f'<g clip-path="url(#c-{slug})"><rect width="{W}" height="{H}" fill="#111318"/>'
        f'<svg width="{W}" height="{TOP}" viewBox="0 0 {W} {TOP}">{preview}</svg></g>'
        f'<text x="34" y="{TOP + 56}" font-family="{SANS}" font-size="40" font-weight="700" fill="#f4f4f5">{escape(title)}</text>'
        f'<text x="34" y="{TOP + 96}" font-family="{SANS}" font-size="23" fill="#9ca3af">{escape(desc)}</text>'
        f'<text x="{W - 34}" y="{TOP + 54}" font-family="{SANS}" font-size="23" fill="#9ca3af" text-anchor="end">{escape(meta)}</text>'
        "</svg>"
    )

# ---------- aperçus ----------

def notchlet():
    """L'île ouverte alterne musique, calendrier et minuteur (4 s chacun)."""
    icon = data_uri("notchlet-icon.png", "image/png")
    amber = "#ffb340"
    mid = 'text-anchor="middle"'

    def text(x, y, size, content, fill="#fff", weight=400, extra=""):
        return (f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" font-weight="{weight}" '
                f'fill="{fill}" {extra}>{content}</text>')

    # Sans animation (mouvement réduit), seule la vue musique reste affichée.
    style = (
        "<style>.b,.c{opacity:0}@media (prefers-reduced-motion:no-preference){"
        ".a,.b,.c{animation:v 12s ease-in-out infinite}.a{animation-delay:-1s}.b{animation-delay:-9s}.c{animation-delay:-5s}"
        ".isl{animation:h 12s cubic-bezier(.3,1.3,.5,1) -1s infinite}"
        ".eq{transform-box:fill-box;transform-origin:center;animation:q 1s ease-in-out infinite alternate}"
        ".pr{transform-box:fill-box;transform-origin:left;animation:p 12s linear -1s infinite}}"
        "@keyframes v{0%{opacity:0}4%,30%{opacity:1}33%,100%{opacity:0}}"
        "@keyframes h{0%,30%{transform:translateY(0)}35%,63%{transform:translateY(-22px)}68%,96%{transform:translateY(-12px)}100%{transform:translateY(0)}}"
        "@keyframes q{from{transform:scaleY(.35)}to{transform:scaleY(1)}}"
        "@keyframes p{from{transform:scaleX(.6)}to{transform:scaleX(1.4)}}</style>"
    )
    bars = "".join(
        f'<rect class="eq" x="{690 + i * 11}" y="{66 - h / 2}" width="6" height="{h}" rx="3" fill="{amber}" '
        f'style="animation-duration:{d}s;animation-delay:-{d * i / 3:.2f}s"/>'
        for i, (h, d) in enumerate([(20, .7), (36, .9), (26, .6), (40, .8), (18, 1)])
    )
    music = (
        '<rect x="328" y="28" width="76" height="76" rx="16" fill="url(#na)"/>'
        '<path d="M356 82V50l28-6v32" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>'
        '<circle cx="350" cy="82" r="8" fill="#fff"/><circle cx="378" cy="76" r="8" fill="#fff"/>'
        + text(424, 62, 28, "Minuit", weight=700) + text(424, 91, 20, "Morceau de démo", "#a1a1aa") + bars +
        '<rect x="328" y="120" width="416" height="6" rx="3" fill="#3f3f46"/>'
        '<rect class="pr" x="328" y="120" width="180" height="6" rx="3" fill="#fff"/>'
        '<g fill="#fff"><path d="M464 142v22l-17-11zM447 142v22l-17-11zM608 142v22l17-11zM625 142v22l17-11z"/>'
        '<rect x="526" y="141" width="7" height="24" rx="2"/><rect x="539" y="141" width="7" height="24" rx="2"/></g>'
    )
    calendar = "".join(
        f'<rect x="328" y="{y}" width="6" height="46" rx="3" fill="{color}"/>'
        + text(348, y + 19, 23, name, weight=600) + text(348, y + 43, 18, hours, "#a1a1aa")
        for y, color, name, hours in [(26, amber, "Cours de Swift", "8:45 – 10:45"), (86, "#0a84ff", "Projet en équipe", "14:30 – 16:30")]
    ) + (
        text(690, 46, 18, "VEN.", "#a1a1aa", 600, mid)
        + text(690, 96, 50, "18", weight=700, extra=mid)
        + text(690, 124, 18, "décembre", "#a1a1aa", extra=mid)
    )
    ticks = "".join(
        f'<rect x="{334 + i * 16}" y="30" width="4" height="36" rx="2" fill="{amber}" '
        f'opacity="{1 if i % 5 == 0 else .45}"/>' for i in range(26) if i != 13
    )
    timer = (
        ticks + '<rect x="541" y="24" width="6" height="48" rx="3" fill="#fff"/>'
        f'<path d="M544 76l7 10h-14z" fill="{amber}"/>'
        f'<rect x="328" y="100" width="196" height="46" rx="23" fill="{amber}" fill-opacity=".2"/>'
        + text(426, 130, 20, "Lancer le minuteur", amber, 600, mid)
        + text(744, 142, 54, "13:00", amber, 300, 'text-anchor="end"')
    )
    chips, x = "", 300
    for cls, label, w in (("a", "Musique", 132), ("b", "Calendrier", 152), ("c", "Minuteur", 142)):
        chips += (f'<rect x="{x}" y="198" width="{w}" height="38" rx="19" fill="#000" fill-opacity=".55"/>'
                  + text(x + w / 2, 224, 20, label, extra=mid)
                  + f'<g class="{cls}"><rect x="{x}" y="198" width="{w}" height="38" rx="19" fill="#fff"/>'
                  + text(x + w / 2, 224, 20, label, "#1c1005", 600, mid) + "</g>")
        x += w + 12
    return (
        style +
        '<defs><linearGradient id="nb" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="#1a1033"/>'
        '<stop offset=".5" stop-color="#7a2348"/><stop offset="1" stop-color="#f08a24"/></linearGradient>'
        '<radialGradient id="ng" cx=".85" cy="1.1" r=".7"><stop offset="0" stop-color="#ffd27a"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="na" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f97316"/><stop offset="1" stop-color="#db2777"/></linearGradient></defs>'
        f'<rect width="{W}" height="{TOP}" fill="url(#nb)"/><rect width="{W}" height="{TOP}" fill="url(#ng)"/>'
        # l'icône a une marge de 25 px sur 256 : on l'agrandit pour qu'elle fasse 150 px, comme les autres cartes
        f'<image href="{icon}" x="52" y="32" width="186" height="186"/>'
        # l'île glisse sous le bord haut : sa hauteur change sans déformer les coins
        '<path d="M286 0H786a14 14 0 0 0-14 14H300A14 14 0 0 0 286 0Z" fill="#000"/>'
        '<rect class="isl" x="300" y="-60" width="472" height="242" rx="34" fill="#000"/>'
        f'<g class="a">{music}</g><g class="b">{calendar}</g><g class="c">{timer}</g>' + chips
    )

def habilletoi():
    icon = data_uri("habilletoi-icon.svg", "image/svg+xml")
    chips = ""
    x = 330
    for label in ("Veste en jean", "T-shirt blanc", "Baskets"):
        w = 18 + len(label) * 10
        chips += (f'<rect x="{x}" y="160" width="{w}" height="38" rx="19" fill="#fff" fill-opacity=".16"/>'
                  f'<text x="{x + w / 2}" y="185" font-family="{SANS}" font-size="16" fill="#fff" text-anchor="middle">{label}</text>')
        x += w + 12
    return (
        '<defs><linearGradient id="hb" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="#A47BFF"/>'
        '<stop offset=".55" stop-color="#6C3BF0"/><stop offset="1" stop-color="#2A1366"/></linearGradient>'
        '<clipPath id="hi"><rect x="70" y="50" width="150" height="150" rx="34"/></clipPath></defs>'
        f'<rect width="{W}" height="{TOP}" fill="url(#hb)"/>'
        '<circle cx="740" cy="40" r="90" fill="#fff" opacity=".06"/><circle cx="90" cy="240" r="120" fill="#fff" opacity=".05"/>'
        f'<image href="{icon}" x="70" y="50" width="150" height="150" clip-path="url(#hi)"/>'
        '<rect x="70" y="50" width="150" height="150" rx="34" fill="none" stroke="#fff" stroke-opacity=".25"/>'
        f'<text x="330" y="78" font-family="{SANS}" font-size="17" fill="#e9d5ff">Aujourd’hui · Montpellier</text>'
        f'<text x="330" y="138" font-family="{SANS}" font-size="56" font-weight="700" fill="#fff">☀ 18°</text>'
        f'<text x="520" y="122" font-family="{SANS}" font-size="17" fill="#e9d5ff">Ensoleillé, vent léger</text>'
        + chips
    )

def weblooping():
    def entity(x, y, name, fields):
        h = 50 + 24 * len(fields)
        rows = "".join(
            f'<text x="{x + 14}" y="{y + 62 + 24 * i}" font-family="{MONO}" font-size="15" fill="#1f2937"'
            + (' text-decoration="underline"' if i == 0 else "") + f'>{f}</text>' for i, f in enumerate(fields))
        return (f'<rect x="{x}" y="{y}" width="170" height="{h}" rx="8" fill="#fff" stroke="#2563eb" stroke-width="2"/>'
                f'<path d="M{x} {y + 8}a8 8 0 0 1 8-8h154a8 8 0 0 1 8 8v26H{x}z" fill="#dbeafe"/>'
                f'<text x="{x + 85}" y="{y + 24}" font-family="{MONO}" font-size="15" font-weight="700" fill="#1e3a8a" text-anchor="middle">{name}</text>'
                + rows)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.3" fill="#cbd5e1"/>' for x in range(14, W, 26) for y in range(14, TOP, 26))
    return (
        f'<rect width="{W}" height="{TOP}" fill="#f8fafc"/>{dots}'
        '<path d="M232 110H352M474 110H594" stroke="#334155" stroke-width="2"/>'
        f'<text x="262" y="100" font-family="{MONO}" font-size="15" fill="#b45309">0,n</text>'
        f'<text x="534" y="100" font-family="{MONO}" font-size="15" fill="#b45309">1,1</text>'
        + entity(62, 60, "CLIENT", ["id_client", "nom", "email"])
        + entity(594, 60, "COMMANDE", ["num_cmd", "date_cmd"])
        + '<ellipse cx="413" cy="110" rx="62" ry="32" fill="#fff" stroke="#2563eb" stroke-width="2"/>'
        f'<text x="413" y="116" font-family="{MONO}" font-size="16" font-weight="700" fill="#1e3a8a" text-anchor="middle">Passer</text>'
        '<rect x="262" y="186" width="302" height="44" rx="8" fill="#0f172a"/>'
        f'<text x="280" y="214" font-family="{MONO}" font-size="14" fill="#93c5fd">CREATE TABLE <tspan fill="#fbbf24">commande</tspan> (…);</text>'
    )

def masterbait():
    bg, fish = data_uri("masterbait-bg.jpg", "image/jpeg"), data_uri("masterbait-fish.png", "image/png")
    return (
        f'<image href="{bg}" width="{W}" height="{TOP}" preserveAspectRatio="xMidYMid slice"/>'
        f'<g><image href="{fish}" x="-22" y="-10" width="270" height="270">'
        '<animateTransform attributeName="transform" type="translate" values="0 0;0 -8;0 0" dur="3s" repeatCount="indefinite"/></image></g>'
        f'<text x="330" y="112" font-family="{SANS}" font-size="30" font-weight="800" fill="#fff" letter-spacing="2">REQUIN BLANC</text>'
        f'<text x="330" y="150" font-family="{SANS}" font-size="20" font-weight="700" fill="#fff" letter-spacing="2">POIDS : 1 087,4 KG</text>'
        f'<rect x="330" y="170" width="132" height="34" rx="17" fill="#facc15"/>'
        f'<text x="396" y="193" font-family="{SANS}" font-size="16" font-weight="800" fill="#713f12" text-anchor="middle">DORÉ · ×3</text>'
    )

CARDS = [
    ("notchlet", "Notchlet", "Une Dynamic Island pour Mac", "macOS · Swift", notchlet),
    ("habilletoi", "HabilleToi", "Ta tenue du jour selon la météo", "iOS · Android", habilletoi),
    ("weblooping", "WebLooping", "MCD, MLD et SQL dans le navigateur", "Web", weblooping),
    ("masterbait", "MasterBait", "Jeu de pêche… gare à Cthulhu", "Python · Pygame", masterbait),
]

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "cards"), exist_ok=True)
    for slug, title, desc, meta, fn in CARDS:
        svg = card(slug, title, desc, meta, fn())
        assert "<script" not in svg
        with open(os.path.join(HERE, "cards", f"{slug}.svg"), "w", encoding="utf-8") as f:
            f.write(svg)
        print(slug, f"{len(svg) // 1024} Ko")
