# Bases de données vectorielles (IBM)

!!! abstract "Programme"
    **« Que sont les bases de données vectorielles RAG ? »** (IBM, en français). Les embeddings et la recherche vectorielle : comment l'IA retrouve le bon passage d'un document.

    - [Lire l'article](https://www.ibm.com/fr-fr/think/topics/rag-vector-database)
    - [Pour approfondir : « Qu'est-ce qu'un plongement vectoriel ? »](https://www.ibm.com/fr-fr/think/topics/vector-embedding)

!!! success "À retenir"
    - Une **base vectorielle** range les textes selon leur **sens** et retrouve ceux qui ressemblent le plus à la question.
    - **Plongement vectoriel = embedding** : une liste de nombres qui représente le sens.
    - Le **RAG** change ce que le modèle peut **consulter**. Le **fine-tuning** change le **modèle** lui-même.
    - La qualité dépend surtout des documents, du découpage et de la recherche.
    - **Sécurité** : une base vectorielle se protège comme les documents d'origine.

## C'est quoi une base de données vectorielle ?

C'est une base qui stocke des embeddings et cherche **par le sens**, pas seulement par mots exacts.

| | Recherche par mots-clés | Recherche vectorielle |
|---|---|---|
| **Compare** | Les mots | Le sens |
| **Question : « fruits »** | Trouve les textes qui contiennent « fruits » | Trouve aussi « pommes » et « oranges » |
| **Point fort** | Un nom, un code, une référence exacte | Une question posée avec d'autres mots |

La **recherche hybride** combine les deux. Un RAG peut d'ailleurs fonctionner sans base vectorielle, mais la plupart en utilisent une.

??? question "Les points clés sur les plongements vectoriels (embeddings)"
    **L'idée** : un modèle ne sait calculer qu'avec des nombres. On transforme donc un mot, une phrase, une image ou un son en liste de nombres, en gardant son sens.

    - **Proche = ressemblant** : deux contenus au sens proche ont des vecteurs proches.
    - **Dimensions** : ce sont les nombres de la liste. Il y en a souvent des centaines ou des milliers.
    - **Qui les crée ?** Un **modèle d'embedding**, souvent déjà entraîné (par exemple Word2Vec ou des modèles de la famille BERT). Ce n'est généralement pas le même modèle que celui qui rédige la réponse.
    - **On peut calculer avec le sens** : roi − homme + femme donne un vecteur proche de « reine ».

    **Comment comparer deux vecteurs ?**

    | Mesure | Ce qu'elle regarde |
    |---|---|
    | **Similarité cosinus** | L'angle entre les vecteurs : 1 = même direction, 0 = sans lien, −1 = opposés. Très utilisée pour le texte. |
    | **Distance euclidienne** | La distance en ligne droite : 0 = identiques. |
    | **Produit scalaire** | Comme le cosinus, mais tient aussi compte de la longueur des vecteurs. |

    **À quoi ça sert ?** Recherche par le sens, RAG, recommandations, traduction, recherche d'images, reconnaissance de sons.

## Pourquoi c'est important ?

| Domaine | Ce que ça change |
|---|---|
| **Connaissances** | Le modèle est limité à ses données d'entraînement. Le RAG lui ajoute une mémoire externe, consultée au moment de la question. |
| **Récupération** | On passe d'une recherche par mots à une recherche par le sens. |
| **Ancrage** | Un LLM produit des réponses plausibles, pas des faits vérifiés. S'appuyer sur des documents réduit les hallucinations. |
| **Opérations** | On met à jour les documents, sans réentraîner le modèle. |

!!! info "Mémoire paramétrique ou non paramétrique ?"
    - **Paramétrique** : ce que le modèle a appris, enregistré dans ses paramètres.
    - **Non paramétrique** : les connaissances externes, qu'il va consulter.

## Comment ça marche ?

**Avant**, on prépare la base : les documents sont découpés en morceaux (*chunks*), transformés en embeddings, puis stockés.

**Ensuite**, à chaque question :

1. **L'utilisateur pose sa question.** Elle est découpée en tokens.
2. **La question devient un embedding.** Un token est comme un nom de lieu, un embedding comme ses coordonnées GPS : « New York » et « NYC » s'écrivent différemment, mais sont au même endroit.
3. **La base cherche les vecteurs les plus proches**, par exemple avec la similarité cosinus.
4. **Les résultats sont classés**, du plus utile au moins utile.
5. **Le prompt est augmenté** : on ajoute les morceaux trouvés à la question.
6. **Le modèle rédige la réponse.**

![Schéma du RAG : la question arrive à l'application, qui interroge les documents et la base de données, puis envoie la question enrichie au modèle et reçoit sa réponse](../../images/RAG_DBVectorielle.jpg)

*Source : IBM. Les numéros du schéma ne sont pas ceux de la liste : 1 = la question, 2 = la recherche, 3 = les résultats, 4 = le prompt augmenté envoyé au modèle, 5 = la réponse.*

### RAG ou fine-tuning ?

| | RAG | Fine-tuning (réglage fin) |
|---|---|---|
| **Le modèle** | Ne change pas | Ses paramètres changent |
| **Les connaissances** | Dans des documents externes | Intégrées au modèle |
| **Mise à jour** | On change les documents | On réentraîne |
| **Image** | Un examen à livre ouvert | Un cours appris avant l'examen |

## Les 6 composants

| Composant | Son rôle | Dans une bibliothèque |
|---|---|---|
| **Base de connaissances** | Les documents : PDF, tickets, dossiers… | Les livres |
| **Modèle d'embedding** | Transforme le texte en vecteurs | La personne qui classe les livres par sujet |
| **Base vectorielle** | Stocke les vecteurs et cherche vite | Les rayons et leur index |
| **Récupérateur** (*retriever*) | Transforme la question en vecteur, lance la recherche et rapporte les résultats | Le bibliothécaire |
| **Couche d'intégration** | Fait circuler les données et construit le prompt | La personne qui prépare le dossier |
| **Générateur** | Le LLM, qui rédige sans chercher lui-même | Le rédacteur |

??? note "Détails techniques"
    - **ANN** (*Approximate Nearest Neighbors*, plus proches voisins approximatifs) : au lieu de comparer la question à tous les vecteurs, on accepte un résultat « presque parfait » mais beaucoup plus rapide.
    - **Métadonnées** : des informations sur le document (date, catégorie, source), pour filtrer les résultats.
    - **Exemples de bases vectorielles** : Pinecone, Milvus.

## Les points d'attention

| Point | Risque | Solutions |
|---|---|---|
| **Qualité de la recherche** | Mauvais extraits = mauvaise réponse | Reclassement, recherche hybride, modèle d'embedding adapté au métier |
| **Découpage** | Trop grand : imprécis. Trop petit : on perd le contexte. | Trouver l'équilibre et tester |
| **Fenêtre de contexte** | Le modèle ne peut lire qu'une quantité limitée de texte | Résumer, garder seulement l'essentiel |
| **Lenteur** (*latence*) | Chaque étape ajoute du temps | ANN, mise en cache, traitements en parallèle |
| **Sécurité et gouvernance** | Fuite de données confidentielles | Chiffrement, droits d'accès, traçabilité |

!!! warning "Les embeddings ne sont pas anonymes"
    Un vecteur n'est qu'une liste de nombres, mais on peut parfois **retrouver des informations du texte d'origine** à partir de lui. Avec des données confidentielles, il faut donc protéger la base vectorielle autant que les documents, et chacun ne doit retrouver que ce qu'il a le droit de voir.

## Les cas d'usage

- **Chatbots et assistants internes** : interroger les documents de l'entreprise avec une question normale.
- **Recherche et analyse** : croiser plusieurs sources en finance, santé ou juridique.
- **Recommandations** : proposer des contenus proches des goûts de l'utilisateur, et expliquer pourquoi.

## Et demain ?

- **RAG agentique** : l'IA décide elle-même quoi chercher, quand et comment, et peut chercher plusieurs fois.
- **Recherche hybride et GraphRAG** : ajouter les mots-clés et les relations entre les informations.
- **Temps réel** : des données mises à jour en continu.
- **RAG multimodal** : texte, images, sons et données structurées.
