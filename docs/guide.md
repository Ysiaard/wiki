# Guide d'édition

## Voir le wiki sur mon Mac

Double-clique sur **`apercu.command`** dans le dossier du wiki.
Le site s'ouvre sur <http://127.0.0.1:8000> et se met à jour à chaque enregistrement.
(Ferme la fenêtre Terminal pour arrêter.)

## Ajouter une page

1. Crée un fichier `.md` dans `docs/` (par exemple `docs/modules/module-2.md`).
2. Ajoute-le dans la section `nav:` du fichier `mkdocs.yml` :
   ```yaml
   - "Module 2 – Mon sujet": modules/module-2.md
   ```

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

| Je veux… | J'écris… |
|---|---|
| Un titre | `## Titre` |
| Du gras | `**gras**` |
| Un lien | `[texte](https://...)` |
| Une liste | `- élément` |
| Un encadré | `!!! note "Titre"` puis le texte indenté de 4 espaces |
