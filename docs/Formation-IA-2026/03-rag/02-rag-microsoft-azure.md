# RAG selon Microsoft Azure

!!! abstract "Programme"
    **« Qu'est-ce que la génération augmentée par récupération (RAG) ? »** (Microsoft Azure, en français). Un deuxième point de vue, avec les cas d'usage.

    - [Lire l'article](https://azure.microsoft.com/fr-fr/resources/cloud-computing-dictionary/what-is-retrieval-augmented-generation-rag)

!!! success "À retenir"
    - **Même principe que chez Google** : on récupère des informations, puis le LLM rédige à partir d'elles.
    - **3 parties** : un module qui cherche, un module qui rédige, et la fusion entre les deux.
    - **Avantages** : des réponses plus précises, avec des sources, sans réentraîner le modèle.
    - **Usages** : support client, juridique, résumés, recommandations, finance, recherche, traduction.
    - **Limites** : la qualité de la recherche et les biais.

Le principe et les étapes sont expliqués dans [RAG selon Google Cloud](01-rag-google-cloud.md). Ici, je garde surtout ce que Microsoft apporte en plus.

## L'architecture : 3 parties

| Partie | Son rôle |
|---|---|
| **1. Module de récupération** | Cherche les informations les plus utiles pour la question (documents, bases de données, web). |
| **2. Mécanisme de fusion** | Combine les informations trouvées avec la question, pour que le LLM s'en serve. |
| **3. Module générateur** | Rédige une réponse cohérente à partir de ce contexte. C'est un modèle de langage déjà entraîné, comme GPT ou BART. |

!!! example "Comme au restaurant"
    Le module de récupération va chercher les bons ingrédients, la fusion les prépare sur le plan de travail, et le générateur cuisine le plat. Avec de mauvais ingrédients, même un bon cuisinier rate son plat.

??? question "C'est quoi BART ?"
    **BART** (*Bidirectional and Auto-Regressive Transformers*) est un modèle de langage publié par Facebook (aujourd'hui Meta) en 2019. C'est un **Transformer complet**, avec ses deux moitiés :

    - un **encodeur bidirectionnel** : il lit tout le texte d'un coup, dans les deux sens, pour le comprendre ;
    - un **décodeur auto-régressif** : il écrit la réponse mot après mot, de gauche à droite.

    Pour l'entraîner, on abîme un texte (mots cachés, phrases mélangées) et il doit retrouver l'original. Il est doué pour résumer.

    | Modèle | Encodeur (lit) | Décodeur (écrit) |
    |---|---|---|
    | **BERT** | Oui | Non |
    | **GPT** | Non | Oui |
    | **BART** | Oui | Oui |

    **Pourquoi on en parle ici ?** L'article de recherche qui a donné son nom au RAG, en 2020, utilisait BART pour rédiger les réponses. Aujourd'hui, on utilise plutôt de grands LLM de type GPT.

    Sources : [article BART](https://arxiv.org/abs/1910.13461), [article RAG](https://arxiv.org/abs/2005.11401).

## Les avantages

| Avantage | Explication |
|---|---|
| **Précision** | La réponse s'appuie sur des informations récupérées, donc moins d'hallucinations. |
| **Pertinence** | Les informations sont choisies en fonction de la question. |
| **Coût** | Mettre à jour les documents coûte moins cher que réentraîner le LLM à chaque nouveauté. |
| **Transparence** | On peut afficher les sources, donc vérifier la réponse. |
| **Grand volume** | Le système peut chercher dans de très grandes bases de connaissances. |
| **Spécialisation** | On l'adapte à un métier en lui donnant les documents de ce métier. |
| **Multimodal** | Il peut aussi utiliser des images ou des données structurées, pas seulement du texte. |

!!! warning "À nuancer"
    - Le RAG **améliore** la précision, il ne la **garantit** pas. Une mauvaise recherche donne une mauvaise réponse.
    - L'article dit que le RAG peut « apprendre » des utilisateurs. Ce n'est pas automatique : il faut le prévoir, par exemple en collectant leurs avis pour améliorer la recherche. Le LLM, lui, n'est pas modifié.

## Les cas d'usage

| Usage | Exemple |
|---|---|
| **Questions-réponses** | Un chatbot du support client cherche dans la FAQ et la base de connaissances. |
| **Domaine spécialisé** | Un outil juridique retrouve et résume des lois et des décisions de justice. |
| **Résumé de contenu** | Un journaliste résume des articles récents, un assistant prépare des notes de réunion. |
| **Recommandations** | Un site de vente propose des produits selon l'historique du client et explique pourquoi. |
| **Analyse complexe** | Un outil financier croise données de marché, historique et avis d'experts dans un rapport. |
| **Recherche** | Un outil universitaire résume les conclusions de plusieurs études. |
| **Multilingue** | Un outil de traduction tient compte du contexte culturel. |

## Et demain ?

- **À améliorer** : la précision de la recherche et la réduction des biais.
- **Attendu** : des systèmes plus interactifs, qui s'adaptent mieux à l'utilisateur.
- **Nouveaux domaines** : l'éducation personnalisée et les outils de recherche avancés.
- **RAG multimodal** : texte, images et autres données réunis, grâce à la vision par ordinateur.
