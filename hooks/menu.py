"""Noms affichés dans le menu pour les dossiers numérotés (le numéro sert à l'ordre)."""

NOMS = {"00 recap": "Récap"}


def on_nav(nav, config, files):
    for item in nav.items:
        if item.is_section:
            item.title = NOMS.get(item.title.lower(), item.title)
    return nav
