# Guide d'édition

## Voir le wiki sur mon Mac

Double-clique sur **`apercu.command`** dans le dossier du wiki.
Le site s'ouvre sur <http://127.0.0.1:8000> et se met à jour à chaque enregistrement.
(Ferme la fenêtre Terminal pour arrêter.)

## Ajouter une page

Crée simplement un fichier `.md` dans `docs/` ou un de ses dossiers (dans Obsidian : clic droit › *New note*).
**Le menu du site se construit tout seul.**

- **Nom affiché dans le menu** : c'est le premier titre de la page (`# Mon titre`).
- **Ordre** : alphabétique selon le nom du fichier. Numérote-les pour choisir l'ordre :
  `01-introduction.md`, `02-outils.md`, `03-exercices.md`…
- **Nouvelle section** : crée un dossier (ex. `docs/ressources/`). Son nom devient le titre de la section.
  Un fichier `index.md` dans le dossier sert de page d'accueil de la section.

## Ajouter une image

Mets l'image dans `docs/images/`, puis dans la page :

```markdown
![Description](../images/mon-image.png)
```

## Ajouter un schéma draw.io

1. Dans draw.io : **Fichier › Enregistrer sous…**, format **SVG modifiable (.drawio.svg)**, dans `docs/schemas/`.
2. Dans la page :
   ```markdown
   ![Mon schéma](../schemas/mon-schema.drawio.svg)
   ```
3. Pour le modifier plus tard : ouvre simplement le fichier `.drawio.svg` avec draw.io.

## Publier en ligne

Dans **GitHub Desktop** : écris un petit résumé, clique sur **Commit to main**, puis sur **Push origin**.
Le site en ligne se met à jour en 1 à 2 minutes.

## Aide-mémoire Markdown

| Je veux…   | J'écris…                                              |
| ---------- | ----------------------------------------------------- |
| Un titre   | `## Titre`                                            |
| Du gras    | `**gras**`                                            |
| Un lien    | `[texte](https://...)`                                |
| Une liste  | `- élément`                                           |
| Un encadré | `!!! note "Titre"` puis le texte indenté de 4 espaces |
