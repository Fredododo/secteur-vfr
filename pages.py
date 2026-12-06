#!/usr/bin/env python3
"""
Generation des pages publiees : carte interactive (carte_template.html), page autonome avec le releve integre,
mode d'emploi (MODE_EMPLOI.md mis en forme) et liste des sites.

Module separe du calcul des zones : une modification ici (ou de carte_template.html, MODE_EMPLOI.md) republie les
pages sans nouveau releve SOFIA (voir .github/workflows/releve.yml).
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------- Fichier OpenAir de tout le releve, a adresse fixe (zones_france.txt) ----------
# Meme contenu que le bouton « France : tout le relevé » de la page (oaReleve dans carte_template.html) : a garder
# identique. Refait a chaque releve et a chaque republication, pour les instruments qui chargent une adresse.
FICHIER_FRANCE = "zones_france.txt"
PLAFOND_FL = 115
C_RADIO, C_VERIF = "SUP AIP - activables", "SUP AIP - non interprete"
C_NA, C_IN = "SUP AIP - activable, non activee", "SUP AIP - inactive (horaires)"
CATS = ["active", C_RADIO, C_VERIF, C_NA, C_IN, "info"]
CAT_LABEL = {"active": "Zones actives", C_RADIO: "Zone de SUP AIP activable", C_VERIF: "Zone de SUP AIP non interprétée",
             C_NA: "Zone de SUP AIP activable par NOTAM, non activée", C_IN: "Zone de SUP AIP inactive",
             "info": "NOTAM d'information"}
SUP_ETAT = {C_RADIO: "activable", C_VERIF: "non interprété", C_NA: "activable par NOTAM, non activé", C_IN: "inactif"}


def _sans_accent(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", str(t)) if not unicodedata.combining(c))


def _cat_label(p):
    if p.get("sup_aip") and p.get("categorie") in SUP_ETAT:
        return f"SUP AIP {p['sup_aip']} · {SUP_ETAT[p['categorie']]}"
    return CAT_LABEL.get(p.get("categorie"), p.get("categorie") or "")


def _oa_ref(p):
    nom, notam = str(p.get("nom") or ""), p.get("notam") or ""
    r = " ".join(x for x in [notam if notam and not nom.startswith(notam) else "",
                             f"SUP {p['sup_aip']}" if p.get("sup_aip") else ""] if x)
    return f" ({r})" if r else ""


def _oa_activation(creneaux):
    import datetime as dt
    z = lambda s: dt.datetime.strptime(s, "%Y-%m-%dT%H:%MZ")
    iv = sorted((a, b) for a, b in ((z(a), z(b)) for a, b in (creneaux or [])) if b > a)
    m = []
    for a, b in iv:
        if m and a <= m[-1][1]:
            m[-1][1] = max(m[-1][1], b)
        else:
            m.append([a, b])
    f = lambda t: t.strftime("%Y-%m-%dT%H:%MZ")
    return [f"AA {f(a)}/{f(b)}" for a, b in m]


def _oa_bloc(p):
    out = [f"* {p.get('notam') or 'sans NOTAM (listing SIA)'} Q{p.get('code')} - "
           f"{_sans_accent(_cat_label(p)).replace(' · ', ' - ')} - geometrie : {p.get('geometrie')}"]
    if p.get("sup_aip"):
        out.append(f"* SUP AIP {p['sup_aip']} {str(p.get('sup_titre'))[:90]}")
    if p.get("sup_du"):
        out.append(f"* SUP AIP valide du {p['sup_du']} au {p.get('sup_au') or '?'} (listing SIA"
                   + (", dates corrigees par le SIA" if p.get("sup_corrige") else "") + ")")
    if p.get("sup_pdf"):
        out.append(f"* SUP AIP {p['sup_aip']} (PDF officiel) : {p['sup_pdf']}")
    if p.get("motif"):
        out.append(f"* {p['motif']}")
    if p.get("frequences"):
        out.append(f"* Activite reelle connue de : {p['frequences']}")
    if p.get("telephones"):
        out.append(f"* Telephone : {p['telephones']}")
    if p.get("item_d"):
        out.append(f"* Item D : {str(p['item_d'])[:150]}")
    fq = re.match(r"^(?:(.+) )?(\d{3}\.\d{1,3})$", str(p.get("frequences") or "").split(" / ")[0])
    out += ["AC UNC", f"AY {p['classe'] if p.get('classe') in ('R', 'Q', 'P') else 'R'}",
            f"AN {str(p.get('nom'))[:45]}{' ' + fq[2] if fq else ''}{_oa_ref(p)}"]
    if fq:
        out.append(f"AF {fq[2]}")
        if fq[1]:
            out.append(f"AG {fq[1]}")
    out += _oa_activation(p.get("creneaux"))
    out += [f"AL {p.get('plancher')}", f"AH {p.get('plafond')}", *p.get("openair", []), ""]
    return out


def openair_france(snap):
    m = snap["meta"]
    order = {c: i for i, c in enumerate(CATS)}
    out = [f"* Genere par le releve horaire Secteur VFR - releve SOFIA du {m['genere']}",
           f"* Perimetre : tout le releve (France et bande autour), sans secteur ni filtre d'affichage, plancher < FL{PLAFOND_FL}",
           f"* Fenetre du releve : {m['fenetre'][0]} -> {m['fenetre'][1]} ; horaires de chaque zone en lignes AA (UTC)",
           "* Toutes categories, y compris zones de SUP AIP inactives et NOTAM d'information (voir la categorie en commentaire)",
           "* Fichier refait a chaque releve (toutes les heures) : " + URL_SITE + FICHIER_FRANCE,
           "* OUTIL D'AIDE - verifier le briefing officiel avant le vol", ""]
    ps = sorted((f["properties"] for f in snap["features"]),
                key=lambda p: (order.get(p.get("categorie"), 9), _sans_accent(str(p.get("nom"))).casefold()))
    for p in ps:
        out += _oa_bloc(p)
    return "\n".join(out)


# ---------- Depot XCSoar (« User repositories », XCSoar 7.44+) ----------
# Meme format que https://download.xcsoar.org/repository. Le gestionnaire de fichiers de XCSoar signale une mise a
# jour quand la date du fichier sur l'appareil est anterieure a `update` (une date, sans heure) ; l'option
# « Auto update » (XCSoar 7.47) retelecharge au demarrage. Pas de sha256 : non verifie par XCSoar, et un cache de
# GitHub Pages decale entre les deux fichiers ferait echouer la verification.
FICHIER_DEPOT = "xcsoar_repository"
URL_SITE = "https://fredododo.github.io/secteur-vfr/"


def depot_xcsoar(snap):
    g = snap["meta"]["genere"]
    return "\n".join([
        "name=FR-ASP-SecteurVFR.txt",
        f"uri={URL_SITE}{FICHIER_FRANCE}",
        "type=airspace",
        "area=fr",
        f"description=Zones actives NOTAM, SUP AIP et RTBA (Secteur VFR), releve du {g[8:10]}/{g[5:7]} {g[11:16]}Z",
        f"update={g[:10]}",
        ""])


def page_html(snap, preset=None, sites=None):
    """Page interactive (carte_template.html) avec le releve integre et, en option, un secteur pre-regle et la
    liste des sites FFVL (page autonome)."""
    with open(os.path.join(HERE, "carte_template.html"), encoding="utf-8") as f:
        tpl = f.read()
    js = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")  # noqa
    page = tpl.replace("/*__RELEVE__*/null", js(snap))
    if preset:
        page = page.replace("/*__PRESET__*/null", js(preset))
    if sites:
        page = page.replace("/*__SITES__*/null", js(sites))
    return page


AIDE_CSS = """
:root{--paper:#f4f5f2;--panel:#fff;--ink:#14233a;--muted:#5b6778;--line:#d9dde3;--navy:#0b4f8a;--magenta:#b0186a;
  --warn:#a85a00;--f-ui:"IBM Plex Sans Condensed","Arial Narrow",Arial,sans-serif;
  --f-data:"IBM Plex Mono",Consolas,"Courier New",monospace;color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--paper:#0f1520;--panel:#161e2b;--ink:#e3e8ef;
  --muted:#9aa6b6;--line:#2a3546;--navy:#6fb0ee;--magenta:#ee5aa8;--warn:#f0a83a;color-scheme:dark}}
:root[data-theme="dark"]{--paper:#0f1520;--panel:#161e2b;--ink:#e3e8ef;--muted:#9aa6b6;--line:#2a3546;
  --navy:#6fb0ee;--magenta:#ee5aa8;--warn:#f0a83a;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 var(--f-ui);
  padding:24px max(16px,env(safe-area-inset-right,0px)) 48px max(16px,env(safe-area-inset-left,0px))}
main{max-width:760px;margin:0 auto;background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:8px 28px 28px}
.retour{display:inline-block;margin:0 auto 14px;max-width:760px;width:100%;font-weight:600;color:var(--navy);text-decoration:none}
.retour:hover{text-decoration:underline}
h1{font-size:28px;line-height:1.2;margin:18px 0 8px;text-wrap:balance}
h2{font-size:20px;margin:30px 0 8px;padding-top:12px;border-top:1px solid var(--line);color:var(--navy)}
p,li{max-width:68ch} ul{padding-left:22px} li{margin:3px 0}
a{color:var(--navy)} strong{font-weight:600}
code{font-family:var(--f-data);font-size:.9em;background:var(--paper);border:1px solid var(--line);border-radius:3px;padding:0 4px}
blockquote{margin:16px 0;padding:10px 14px;border-left:4px solid var(--warn);background:var(--paper);color:var(--ink)}
blockquote p{margin:4px 0}
table{border-collapse:collapse;font-size:15px} td,th{border:1px solid var(--line);padding:4px 8px}
@media (max-width:600px){main{padding:4px 16px 20px} h1{font-size:24px}}
"""


def mode_emploi_html():
    """Page HTML du mode d'emploi (MODE_EMPLOI.md mis en forme, meme apparence que la carte), ou None."""
    path = os.path.join(HERE, "MODE_EMPLOI.md")
    if not os.path.exists(path):
        return None
    import markdown
    with open(path, encoding="utf-8") as f:
        texte = f.read()
    # adresses web nues -> liens
    texte = re.sub(r"(?<![(<\"])(https?://[^\s)>*]+)", r"<\1>", texte)
    # listes imbriquees ecrites avec 2 espaces : le convertisseur en attend 4
    texte = re.sub(r"(?m)^( +)", lambda m: m.group(1) * 2, texte)
    corps = markdown.markdown(texte, extensions=["tables", "sane_lists"])
    return ("<!doctype html>\n<html lang=\"fr\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
            "<title>Secteur VFR - mode d'emploi</title>\n"
            "<link rel=\"stylesheet\" href=\"https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&"
            "family=IBM+Plex+Sans+Condensed:wght@400;500;600;700&display=swap\">\n"
            f"<style>{AIDE_CSS}</style>\n</head>\n<body>\n"
            "<div style=\"max-width:760px;margin:0 auto\"><a class=\"retour\" href=\"./\">&larr; Retour à la carte</a></div>\n"
            f"<main>\n{corps}\n</main>\n</body>\n</html>\n")


def ecrire_pages(snap, dossier, sites=None):
    """Page interactive : carte.html (releve et sites integres, autonome, a partager), index.html (lit latest.json
    et sites.json, pour l'hebergement en ligne), mode_emploi.html, sites.json (sites FFVL `sites`) et
    zones_france.txt (OpenAir de tout le releve, a adresse fixe) et xcsoar_repository (depot XCSoar)."""
    with open(os.path.join(HERE, "carte_template.html"), encoding="utf-8") as f:
        tpl = f.read()
    pages = [("carte.html", page_html(snap, sites=sites)), ("index.html", tpl), (FICHIER_FRANCE, openair_france(snap)),
             (FICHIER_DEPOT, depot_xcsoar(snap))]
    aide = mode_emploi_html()
    if aide:
        pages.append(("mode_emploi.html", aide))
    if sites:
        pages.append(("sites.json", json.dumps(sites, ensure_ascii=False, separators=(",", ":"))))
    for name, content in pages:
        tmp = os.path.join(dossier, name + ".tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            f.write(content)
        os.replace(tmp, os.path.join(dossier, name))
