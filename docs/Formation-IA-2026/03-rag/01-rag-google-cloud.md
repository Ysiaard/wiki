# RAG selon Google Cloud

!!! abstract "Programme"
    **« Qu'est-ce que la génération augmentée de récupération (RAG) ? »** (Google Cloud, en français). Le principe et le fonctionnement.

    - [Lire l'article](https://cloud.google.com/use-cases/retrieval-augmented-generation?hl=fr)
    - [Vidéo « Comprendre le RAG » (Grafikart)](https://www.youtube.com/watch?v=qUHEUXwr_J8&t=715s)

!!! success "À retenir"
    - **RAG** : on cherche les bons passages dans des documents, puis on les donne au LLM pour qu'il réponde à partir d'eux.
    - **Pourquoi** : des réponses à jour, basées sur nos propres documents, avec moins d'hallucinations.
    - **Embedding** : une liste de nombres qui représente le sens d'un texte.
    - **4 étapes** : découper, transformer en vecteurs, stocker, puis construire le prompt final.
    - **Moins d'erreurs, pas zéro erreur** : il faut toujours vérifier les sources.

## Qu'est-ce que le RAG ?

Le **RAG** (*Retrieval-Augmented Generation*, génération augmentée de récupération) combine deux choses :

- la **recherche d'informations** (moteur de recherche, base de données) ;
- la capacité d'un **LLM** à rédiger une réponse.

!!! example "Comme un examen à livre ouvert"
    Sans RAG, le LLM répond de mémoire. Avec le RAG, il a le bon extrait du livre sous les yeux au moment de répondre.

## Pourquoi l'utiliser ?

| Raison | Explication |
|---|---|
| **Informations à jour** | Le LLM ne connaît pas ce qui s'est passé après son entraînement. Le RAG lui apporte des données récentes. |
| **Nos propres données** | Il peut répondre à partir de documents internes qu'il n'a jamais vus. |
| **Moins d'hallucinations** | Il s'appuie sur des faits fournis, au lieu de répondre seulement de mémoire. |
| **Coût des tokens** | On ne lui donne que les extraits utiles, pas tous les documents. |

## Comment ça marche ?

Les étapes 1 à 3 se préparent **à l'avance**. L'étape 4 se passe **à chaque question**.

### 1. Découper (*chunking*)

On découpe les documents en petits morceaux, les **chunks**. Chaque morceau doit garder une idée complète, par exemple un paragraphe ou une section.

### 2. Transformer en vecteurs (*embedding*)

Chaque morceau est transformé en une liste de nombres qui décrit son sens.

??? question "C'est quoi un embedding ?"
    C'est une **liste de nombres (un vecteur) qui représente le sens d'un texte**. Imagine une carte : chaque texte y a une position, et les textes qui parlent de la même chose sont proches.

    « Congé maladie » et « absence pour raison de santé » n'ont aucun mot important en commun, mais ils sont voisins sur la carte. Une recherche par mots-clés les raterait, une recherche par le sens les trouve.

    Une vraie carte a 2 dimensions. Un embedding en a souvent des centaines ou des milliers : c'est ce que veut dire « espace de grande dimension ».

### 3. Stocker et indexer

Les vecteurs sont rangés dans une **base de données vectorielle**, avec le texte d'origine. Exemple : PostgreSQL avec une extension pour les vecteurs (*pgvector*).

### 4. Répondre à la question

1. La question est elle aussi transformée en vecteur.
2. On cherche les morceaux les plus proches : c'est la **recherche sémantique**, par le sens.
3. Un outil de **reclassement** (*reranking*) peut remettre les résultats dans l'ordre, du plus utile au moins utile.
4. On construit le **prompt final** : la question + les extraits trouvés + la consigne de répondre à partir de ces sources.
5. Le LLM rédige la réponse, idéalement en citant ses sources.

## L'ancrage

??? question "C'est quoi l'ancrage ?"
    L'**ancrage** (*grounding*), avec un « a » comme l'ancre d'un bateau, consiste à **rattacher la réponse à des sources vérifiables**, pour que le LLM ne « dérive » pas.

    L'ancrage est le **but**, le RAG est un **moyen** d'y arriver.

Un LLM est entraîné sur d'énormes quantités de textes, qui contiennent des erreurs et des biais. Lui fournir des faits réduit les hallucinations.

!!! warning "Ce n'est pas une garantie"
    La réponse peut encore être fausse si la recherche ramène le mauvais extrait, si le document est faux ou périmé, ou si le LLM comprend mal l'extrait. **La qualité de la recherche est essentielle.**

## RAG, agents et chatbots

Le RAG peut être intégré à toute application ou tout agent qui a besoin de données récentes, privées ou spécialisées.

Tout le monde peut utiliser les mêmes LLM. Ce qui fait la différence, ce sont **nos données et notre cas d'usage**.

??? question "Et MCP, c'est quoi ?"
    **MCP** (*Model Context Protocol*) est un standard ouvert, lancé par Anthropic fin 2024, pour **brancher une IA à des outils et à des données** : agenda, fichiers, base de données… On le compare souvent à une prise USB-C : une seule prise pour tout connecter.

    | | RAG | MCP |
    |---|---|---|
    | **C'est** | Une méthode | Un standard de connexion |
    | **Sert à** | Trouver les bons extraits et répondre à partir d'eux | Relier l'IA à des outils, pour lire des données ou agir |

    Les deux peuvent aller ensemble : une IA peut accéder à un système RAG par MCP. Explication complète : [Le MCP, en clair](../04-agent-ia/02-harness-blog-moderateur.md#mcp).

## Plusieurs types de RAG

| Type | Principe |
|---|---|
| **Branched RAG** (à branches) | Lance plusieurs recherches à la fois, par exemple en découpant une question complexe. La définition varie selon les sources. |
| **Adaptive RAG** (adaptatif) | Un aiguillage (*routing*) choisit la stratégie selon la question : pas de recherche, une recherche simple ou plusieurs. |
| **RAG multimodal** | Gère plusieurs types de données : texte, images, tableaux… |
