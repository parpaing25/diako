# -*- coding: utf-8 -*-
"""cartes_editeur.py — les cartes de carrousel de l'éditeur du jour Di'ako (studio du 02/12/2026).

Appelé par editeur_du_jour.py:rendre_images. Les séries 1 à 3 gardent leurs gabarits (fabriquer2/3) :
ces cartes-ci ne servent qu'aux publications de l'éditeur.

Ce qu'elles corrigent (planches du 02/12, publications du 29/11 au 03/12) :
  · le guillemet « “ » de 170 px chevauchait le logo, et posait une citation sur un texte qui n'en est
    pas une (une liste d'adresses, une description) : plus de guillemet, un sur-titre à la place ;
  · les listes (« · Hotely Fi (restaurant) » × 6, en Georgia 60 px) deviennent de vraies lignes :
    un titre, un nom par ligne, l'étiquette à droite seulement quand les genres se mélangent ;
  · la carte chiffres n'affiche plus de case « 0 hôtels » : seulement ce qui existe, au singulier
    quand il y en a un ; rien du tout, et elle le dit.
  · la carte « nom malgache » d'un plat : le nom lu dans la base (dishes.name_mg), en grand.

Charte : couleurs de src/index.css (fabriquer.py), polices système et Georgia, aucune police téléchargée.
"""
from __future__ import annotations

import html as _html

import fabriquer as f1

PAPIER, ENCRE, TEAL, TEAL_FORT, CORAIL_TEXTE = f1.PAPIER, f1.ENCRE, f1.TEAL, f1.TEAL_FORT, f1.CORAIL_TEXTE
GRIS, FILET = "#5A6B6E", "#E2D8CA"

CSS = f1.CSS + f"""
.e-cadre{{position:absolute;inset:0;background:{PAPIER};padding:64px 80px 56px;display:flex;flex-direction:column}}
.e-haut{{display:flex;justify-content:space-between;align-items:center;color:{TEAL_FORT};font-size:30px;font-weight:700}}
.e-logo{{display:flex;align-items:center;gap:14px;color:{ENCRE};font-weight:800;font-size:32px}}
.e-logo img{{width:56px;height:56px}}
.e-corps{{flex:1;min-height:0;display:flex;flex-direction:column;justify-content:center;padding:24px 0;--k:1}}
.e-kicker{{color:{TEAL_FORT};font-size:calc(var(--k)*32px);font-weight:800;letter-spacing:3px;text-transform:uppercase;line-height:1.25}}
.e-trait{{width:96px;height:6px;border-radius:3px;background:{TEAL};margin:calc(var(--k)*26px) 0 calc(var(--k)*34px)}}
.e-texte{{color:{ENCRE};font-family:Georgia,"Times New Roman",serif;font-size:calc(var(--k)*var(--t)*1px);line-height:1.32;
  white-space:pre-line}}
.e-note{{margin-top:calc(var(--k)*34px);color:{GRIS};font-size:calc(var(--k)*34px);font-weight:600;line-height:1.35}}
.e-titre{{color:{ENCRE};font-size:calc(var(--k)*60px);font-weight:800;line-height:1.1}}
.e-liste{{margin-top:calc(var(--k)*38px);border-top:4px solid {ENCRE}}}
.e-ligne{{display:flex;justify-content:space-between;align-items:baseline;gap:28px;
  padding:calc(var(--k)*24px) 0;border-bottom:2px solid {FILET}}}
.e-nom{{color:{ENCRE};font-size:calc(var(--k)*46px);font-weight:700;line-height:1.15}}
.e-tag{{color:{TEAL_FORT};font-size:calc(var(--k)*32px);font-weight:700;white-space:nowrap;text-align:right}}
.e-bas{{display:flex;justify-content:space-between;align-items:center;border-top:4px solid {TEAL};padding-top:22px;
  color:{TEAL_FORT};font-size:30px;font-weight:700;gap:30px}}
.e-bas div:first-child{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
/* nom malgache */
.e-mg{{color:{ENCRE};font-family:Georgia,"Times New Roman",serif;font-weight:700;font-size:calc(var(--k)*var(--t)*1px);
  line-height:1.04}}
.e-fr{{color:{CORAIL_TEXTE};font-size:calc(var(--k)*54px);font-style:italic;font-weight:600;margin-top:calc(var(--k)*34px);
  line-height:1.2}}
/* chiffres */
.e-grille{{display:flex;gap:30px;margin-top:calc(var(--k)*46px)}}
.e-case{{flex:1;background:#fff;border:4px solid {TEAL};border-radius:28px;padding:calc(var(--k)*42px) 30px;text-align:center}}
.e-n{{color:{TEAL};font-family:Georgia,"Times New Roman",serif;font-weight:700;font-size:calc(var(--k)*150px);line-height:1}}
.e-l{{color:{ENCRE};font-size:calc(var(--k)*40px);font-weight:700;margin-top:12px}}
.e-seul{{display:flex;align-items:center;justify-content:center;gap:40px;padding:calc(var(--k)*40px) 50px}}
.e-seul .e-l{{margin-top:0;font-size:calc(var(--k)*48px)}}
"""

# Le corps rétrécit (variable --k, de 1 à 0,62) jusqu'à tenir entre l'en-tête et le pied, sans déborder en largeur.
SERRER = """
<script>
(() => {
  const c = document.querySelector('.e-corps'); if (!c) return;
  let k = 1;
  const deborde = () => c.scrollHeight > c.clientHeight + 1 ||
    [...c.querySelectorAll('*')].some(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).whiteSpace !== 'nowrap');
  while (k > 0.62 && deborde()) { k -= 0.02; c.style.setProperty('--k', k.toFixed(2)); }
})();
</script>"""


def _t(texte: str) -> str:
    """Échappe le HTML, puis l'apostrophe typographique (comme fabriquer.typo)."""
    return f1.typo(_html.escape(texte or "", quote=False))


def _n(nom: str) -> str:
    """Un nom propre ne se coupe pas à son trait d'union (« Hell-/Ville » au rendu du 02/12) : trait insécable U+2011."""
    return _t(nom).replace("-", "‑")


def _cadre(p: dict, corps: str, n: int, total: int, logo: str) -> str:
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="cadre"><div class="e-cadre">
  <div class="e-haut"><div class="e-logo"><img src="{logo}" alt="">Di'ako</div><div>{n}/{total}</div></div>
  <div class="e-corps">{corps}</div>
  <div class="e-bas"><div>{p['icone']} {_t(p['titre'])}</div><div>diako.fonenako.mg</div></div>
</div></div>{SERRER}</body></html>"""


def _sur_titre(kicker: str | None) -> str:
    return f'<div class="e-kicker">{_t(kicker)}</div><div class="e-trait"></div>' if kicker else ""


def taille_texte(texte: str) -> int:
    """Un texte court s'écrit plus grand : quatre mots seuls au milieu d'une carte font vide."""
    n = len(texte or "")
    return 78 if n <= 70 else 68 if n <= 150 else 60 if n <= 260 else 54


def html_texte(p: dict, texte: str, n: int, total: int, logo: str, kicker: str | None = None,
               note: str | None = None) -> str:
    corps = (f'<div>{_sur_titre(kicker)}<div class="e-texte" style="--t:{taille_texte(texte)}">{_t(texte)}</div>'
             + (f'<div class="e-note">{_t(note)}</div>' if note else "") + "</div>")
    return _cadre(p, corps, n, total, logo)


def html_liste(p: dict, d: dict, n: int, total: int, logo: str) -> str:
    """d = {"titre": str, "lignes": [(nom, étiquette ou None)], "kicker": str|None, "note": str|None}."""
    lignes = "".join(f'<div class="e-ligne"><div class="e-nom">{_n(nom)}</div>'
                     + (f'<div class="e-tag">{_t(tag)}</div>' if tag else "") + "</div>"
                     for nom, tag in d["lignes"])
    corps = (f'<div>{_sur_titre(d.get("kicker"))}<div class="e-titre">{_n(d["titre"])}</div>'
             f'<div class="e-liste">{lignes}</div>'
             + (f'<div class="e-note">{_t(d["note"])}</div>' if d.get("note") else "") + "</div>")
    return _cadre(p, corps, n, total, logo)


def taille_nom(nom: str) -> int:
    n = len(nom or "")
    return 150 if n <= 10 else 128 if n <= 14 else 108 if n <= 20 else 88


def html_nom_mg(p: dict, d: dict, n: int, total: int, logo: str) -> str:
    """d = {"mg": nom malgache lu dans la base, "fr": nom français}. Aucune phrase : deux noms."""
    corps = (f'<div>{_sur_titre("En malgache")}<div class="e-mg" style="--t:{taille_nom(d["mg"])}">{_n(d["mg"])}</div>'
             f'<div class="e-fr">{_n(d["fr"])}</div></div>')
    return _cadre(p, corps, n, total, logo)


def _fmt(n: int) -> str:
    return f"{n:,}".replace(",", " ")


def html_chiffres(p: dict, ch: dict, n: int, total: int, logo: str) -> str:
    """Hôtels et restaurants comptés à la fabrication. Une case à zéro n'est pas montrée."""
    v = ch["villes"][p["cle"]]
    cases = [(v.get("hotels") or 0, "hôtel", "hôtels"), (v.get("restaurants") or 0, "restaurant", "restaurants")]
    cases = [(x, un if x == 1 else plusieurs) for x, un, plusieurs in cases if x > 0]
    titre = f'<div class="e-titre">Sur Diako, à {_n(v["libelle"])}</div>'
    if not cases:
        corps = (f'<div>{titre}<div class="e-texte" style="--t:60;margin-top:40px">Pas encore d’hôtel ni de '
                 f'restaurant.</div><div class="e-note">Une adresse manque ? Ajoutez-la.</div></div>')
    elif len(cases) == 1:
        x, l = cases[0]
        corps = (f'<div>{titre}<div class="e-grille"><div class="e-case e-seul"><div class="e-n">{_fmt(x)}</div>'
                 f'<div class="e-l">{l}</div></div></div><div class="e-note">Une adresse manque ? Ajoutez-la.</div></div>')
    else:
        cs = "".join(f'<div class="e-case"><div class="e-n">{_fmt(x)}</div><div class="e-l">{l}</div></div>' for x, l in cases)
        corps = f'<div>{titre}<div class="e-grille">{cs}</div><div class="e-note">Une adresse manque ? Ajoutez-la.</div></div>'
    q = dict(p, icone=p.get("icone", "📍"), titre=v.get("region") or p["titre"])
    return _cadre(q, corps, n, total, logo)
