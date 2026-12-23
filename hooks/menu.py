"""Réglages du menu : noms des dossiers numérotés et ordre des pages."""

NOMS = {"00 recap": "Récap"}


def on_nav(nav, config, files):
    for item in nav.items:
        if item.is_section:
            item.title = NOMS.get(item.title.lower(), item.title)
            # Dans une section : page d'accueil, puis dossiers (Jour 1…), puis pages seules
            item.children.sort(key=lambda e: 0 if e.is_page and e.is_index else 1 if e.is_section else 2)
    return nav
