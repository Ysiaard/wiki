"""Réglages du menu : noms des dossiers numérotés et ordre des pages."""

import re
from pathlib import Path

import material

# Icône des pages Récap (document terminé)
ICONE_RECAP = "material/file-document-check"
# Icône de la page principale Formation IA 2026 et de ses thèmes (marque-page)
ICONE_FORMATION = "material/bookmark-check"
# Icône de la page Exercice pratique (crayon)
ICONE_EXERCICE = "material/pencil"
# Icône de la page Projets IA (ampoule allumée)
ICONE_PROJETS = "material/lightbulb-on"
# Icône du glossaire (livre ouvert)
ICONE_GLOSSAIRE = "material/book-open-variant"
# Thèmes qui ont leur propre icône : dossier -> (icône, classe pour la couleur)
ICONES_THEMES = {
    "06-exercice-pratique": (ICONE_EXERCICE, "icone-exercice"),
    "07-projets-ia": (ICONE_PROJETS, "icone-projets"),
}
ICONES = Path(material.__file__).parent / "templates" / ".icons"

# Nom du dossier (sans tirets) -> titre affiché dans le menu
NOMS = {
    "00 recap": "Récap",
    "01 base ia ml": "Base IA et ML",
    "02 llm": "Grand modèle de langage (LLM)",
    "03 rag": "RAG",
    "04 agent ia": "Agent IA",
    "05 cadre legal risques": "Cadre légal et risques",
    "06 exercice pratique": "Exercice pratique",
    "07 projets ia": "Projets IA",
}


def rang(e):
    """Dans une section : page d'accueil, puis les sous-dossiers, puis les pages."""
    if e.is_page:
        return 0 if e.is_index else 2
    return 1


def regler(items):
    for item in items:
        if item.is_section:
            item.title = NOMS.get(item.title.lower(), item.title)
            item.children.sort(key=rang)
            regler(item.children)


def on_nav(nav, config, files):
    regler(nav.items)
    return nav


def est_recap(page):
    return page.file.src_uri.startswith("00-recap/")


def est_theme(page):
    """Page principale d'un thème : Formation-IA-2026/03-rag/index.md, par exemple."""
    return re.fullmatch(r"Formation-IA-2026/[^/]+/index\.md", page.file.src_uri) is not None


def icone_theme(page):
    """Icône d'un thème et classe pour sa couleur (marque-page par défaut)."""
    dossier = page.file.src_uri.split("/")[1]
    return ICONES_THEMES.get(dossier, (ICONE_FORMATION, "icone-formation"))


def on_page_markdown(markdown, page, config, files):
    """Icône dans le menu (récaps et thèmes) ; récaps : pas de table des matières."""
    if est_theme(page):
        page.meta.setdefault("icon", icone_theme(page)[0])
    if est_recap(page):
        page.meta["hide"] = [*page.meta.get("hide", []), "toc"]
        if not page.is_index:
            page.meta.setdefault("icon", ICONE_RECAP)
    return markdown


def icone(nom, classe=""):
    svg = (ICONES / f"{nom}.svg").read_text(encoding="utf-8")
    return f'<span class="twemoji {classe}">{svg}</span>'


def icone_apres_titre(html, balise):
    return re.sub(
        r'(<h1[^>]*>.*?)(<a class="headerlink"|</h1>)',
        lambda m: f"{m[1]} {balise}{m[2]}",
        html,
        count=1,
        flags=re.S,
    )


def icone_avant_titre(html, balise):
    return re.sub(r"(<h1[^>]*>)", lambda m: f"{m[1]}{balise} ", html, count=1)


def on_page_content(html, page, config, files):
    """Icône devant le titre des récaps et des thèmes, et après le titre des pages principales."""
    if page.file.src_uri == "Formation-IA-2026/index.md":
        return icone_apres_titre(html, icone(ICONE_FORMATION, "icone-formation"))
    if page.file.src_uri == "glossaire.md":
        return icone_apres_titre(html, icone(ICONE_GLOSSAIRE, "icone-glossaire"))
    if est_theme(page):
        return icone_avant_titre(html, icone(page.meta["icon"], icone_theme(page)[1]))
    if est_recap(page):
        if page.is_index:
            return icone_apres_titre(html, icone(ICONE_RECAP))
        return icone_avant_titre(html, icone(page.meta["icon"]))
    return html


def on_post_page(output, page, config):
    """Pages Récap : une classe pour placer la liste des récaps à droite (voir extra.css)."""
    if est_recap(page):
        output = output.replace("<body ", '<body class="page-recap" ', 1)
    return output
