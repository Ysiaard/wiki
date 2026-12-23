"""Réglages du menu : noms des dossiers numérotés et ordre des pages."""

NOMS = {"00 recap": "Récap"}


def rang(e):
    """Dans une section : page d'accueil, puis Jour 1, Jour 2…, puis le reste."""
    if e.is_page:
        return 0 if e.is_index else 2
    return 1 if e.title.startswith("Jour") else 2


def on_nav(nav, config, files):
    for item in nav.items:
        if item.is_section:
            item.title = NOMS.get(item.title.lower(), item.title)
            item.children.sort(key=rang)
    return nav
