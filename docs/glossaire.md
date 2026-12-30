---
hide:
  - navigation
  - toc
---

# Glossaire

!!! info "Informations"
    Tous les termes à retenir, rangés par thème. Chaque terme n'apparaît qu'une fois, dans le thème où il est le plus utile.

## Base IA et ML

| Terme | Définition | Pour m'en souvenir |
|---|---|---|
| **Intelligence artificielle (IA)** | Programme informatique qui résout des problèmes qu'on croyait réservés à l'humain, en simulant des capacités comme percevoir et raisonner. | Elle simule, elle n'a ni émotions ni volonté |
| **Algorithme** | Suite d'instructions, exécutées étape par étape, pour résoudre un problème. | Une recette de cuisine |
| **Machine Learning** (apprentissage automatique) | Branche de l'IA où le programme apprend à partir de données, au lieu de suivre des règles écrites à la main. | Le filtre anti-spam |
| **Modèle** | Représentation mathématique d'un problème. On le construit à partir d'exemples (**apprentissage**), puis on l'utilise sur de nouveaux cas (**prédiction**). | L'agent immobilier qui, avec l'expérience, sait estimer un bien |
| **Apprentissage supervisé** | Le programme apprend avec des exemples qui contiennent la bonne réponse. | « Ceux-ci sont des chiens, ceux-là des chats » |
| **Étiquette** | La bonne réponse attachée à un exemple, en apprentissage supervisé. C'est ce que le modèle doit apprendre à prédire. | Le prix, pour une maison |
| **Apprentissage non supervisé** | Le programme apprend avec des exemples sans réponse : il regroupe ce qui se ressemble. | « Fais deux groupes », puis je les nomme |
| **Apprentissage par renforcement** (essai/erreur) | Le programme essaie, voit le résultat et s'améliore jusqu'à trouver la meilleure solution. | Un chien qui apprend un tour : s'il réussit, il a une friandise |
| **Deep Learning** (apprentissage profond) | Branche du Machine Learning qui utilise des réseaux de neurones artificiels à nombreuses couches. | Reconnaître une voix ou une image |
| **Réseau de neurones** | Couches de petits calculs reliées entre elles. Chaque couche transmet son résultat à la suivante. | Entrée → couches intermédiaires → sortie |
| **CNN** (réseau de neurones convolutifs) | Réseau de neurones surtout utilisé pour les images, qu'il parcourt petit carré par petit carré. | Une loupe qui avance pas à pas |
| **Big Data** | Quantités de données si grandes qu'il faut des outils spéciaux pour les stocker et les analyser. | 188 millions d'e-mails par minute |
| **Data Science** | Discipline qui analyse les données pour comprendre le passé et anticiper la suite. | Prévoir les ventes d'un magasin |
| **IA générative** | IA qui crée du contenu nouveau (texte, image, son, vidéo) à partir d'une demande. | L'IA classique classe, elle crée |
| **IA étroite** | IA très performante sur une tâche précise, mais incapable d'en faire d'autres. | Le champion d'échecs qui ne sait rien faire d'autre |
| **IA générale (AGI)** | IA qui ferait de nombreuses tâches aussi bien qu'un humain, voire mieux. | Les experts ne sont pas d'accord sur sa possibilité |

## Grand modèle de langage (LLM)

| Terme | Définition | Pour m'en souvenir |
|---|---|---|
| **LLM** (grand modèle de langage) | Modèle de Deep Learning, entraîné sur énormément de textes, qui prédit la suite d'un texte morceau par morceau. | Une saisie automatique très puissante |
| **Modèle de fondation** | Grand modèle entraîné sur une tâche générique, puis adapté à beaucoup d'usages. | GPT est le modèle, ChatGPT l'application |
| **Prompt** | La demande que j'écris à l'IA : consigne, contexte, exemples. | Mieux je décris, meilleur est le résultat |
| **Token** (jeton) | Mot ou morceau de mot. C'est l'unité que le modèle lit et écrit. | Les pièces d'un puzzle |
| **Fenêtre de contexte** | Quantité maximale de texte que le modèle peut prendre en compte en une fois, mesurée en tokens. | Ce qui dépasse n'est pas lu |
| **Paramètre** | Réglage interne du modèle, sous forme de nombre, ajusté pendant l'entraînement. | Une table de mixage avec des milliards de boutons |
| **Transformer** | Architecture de la plupart des LLM. Il traite tout le texte en même temps, grâce à l'attention. | Le « T » de GPT |
| **Attention** | Mécanisme qui repère quels autres mots comptent pour comprendre un mot. | « Avocat » : le métier ou le fruit ? |
| **Pré-entraînement** | Première phase d'apprentissage : le modèle devine le mot suivant dans une énorme quantité de textes. | Il apprend à compléter du texte |
| **RLHF** (renforcement par retours humains) | Phase suivante : des humains évaluent les réponses, et le modèle s'ajuste. | Il apprend à être un bon assistant |
| **Hallucination** | Réponse fausse présentée avec assurance. | Plausible ne veut pas dire vrai |
| **Biais** | Préjugé ou déséquilibre dans les données, que le modèle apprend et reproduit. | Le tri de CV qui écartait les femmes |
| **Boîte noire** | Modèle dont on ne peut pas vraiment expliquer comment il arrive à sa réponse. | Difficile de justifier un refus de crédit |
| **Multimodal** | Qui traite plusieurs types de contenu : texte, image, voix… | J'envoie la photo d'une facture et je demande le total |
| **Encodeur** | Partie d'un Transformer qui lit le texte et le convertit en nombres qui résument son sens. | Il lit la phrase en anglais |
| **Décodeur** | Partie d'un Transformer qui écrit le texte, un token après l'autre. Les modèles GPT n'ont que cette partie. | Il écrit la phrase en français |
| **BART** | Modèle de langage de Facebook (Meta), publié en 2019, avec un encodeur et un décodeur. Il est doué pour résumer. | BERT lit, GPT écrit, BART fait les deux |
| **N-gramme** | Suite de N mots qui se suivent. Les anciens modèles s'en servaient pour deviner le mot suivant, sans voir le début de la phrase. | « Je mange une » : N = 3 |

## RAG

| Terme | Définition | Pour m'en souvenir |
|---|---|---|
| **RAG** (génération augmentée de récupération) | Méthode qui cherche les bons passages dans des documents, puis les donne au LLM pour qu'il réponde à partir d'eux. | Un examen à livre ouvert |
| **Chunk** | Morceau de document, découpé pour la recherche. Il doit garder une idée complète. | Trop grand : imprécis. Trop petit : sans contexte |
| **Embedding** (plongement vectoriel) | Liste de nombres (un vecteur) qui représente le sens d'un texte. Deux textes au sens proche ont des nombres proches. | Des coordonnées GPS sur une carte du sens |
| **Base vectorielle** | Base de données qui stocke les embeddings et retrouve les plus proches de la question. | Une bibliothèque rangée par sens |
| **Métadonnées** | Informations sur un document ou un chunk : titre, date, lien, catégorie. Elles servent à filtrer les résultats et à afficher la source. | L'étiquette collée sur un dossier |
| **Recherche par similarité** | Comparer l'embedding de la question à ceux de la base, pour trouver les textes au sens le plus proche. C'est la technique derrière la recherche sémantique. | Trouver les voisins les plus proches sur la carte |
| **Top-k** | Nombre de chunks gardés après la recherche, puis donnés au LLM. | k = 4 : les 4 plus proches |
| **Recherche sémantique** | Recherche par le sens, pas par les mots exacts. | « Fruits » trouve aussi « pommes » |
| **Recherche hybride** | Recherche qui combine le sens et les mots-clés. | Utile quand il y a un code ou une référence exacte |
| **Reclassement** (*reranking*) | Deuxième tri des résultats, du plus utile au moins utile, avant de les donner au LLM. | Mettre la bonne page sur le dessus |
| **Prompt augmenté** | Ce que reçoit le LLM dans un RAG : ma question + les extraits trouvés + la consigne. | Question + extraits + consigne |
| **Ancrage** (*grounding*) | Rattacher la réponse à des sources vérifiables. | L'ancre d'un bateau : le LLM ne dérive pas |
| **Fine-tuning** (affinage) | Entraînement supplémentaire d'un modèle existant, pour l'adapter à un style ou à une tâche. | Le RAG change les documents, le fine-tuning change le modèle |
| **ANN** (plus proches voisins approximatifs) | Raccourci pour chercher vite dans une base vectorielle : on regarde seulement les textes qui ont le plus de chances de ressembler à la question, pas tous. | Chercher un livre dans le bon rayon, pas dans toute la bibliothèque |

## Agent IA

| Terme | Définition | Pour m'en souvenir |
|---|---|---|
| **Agent IA** | Système qui reçoit un objectif, choisit les étapes et agit avec des outils. | Agent = modèle + harness |
| **Assistant IA** | IA qui m'aide quand je le demande. Elle propose, je décide. | Résumer un document à ma demande |
| **Bot** | Programme qui suit des règles écrites à l'avance. | « Tapez 1 pour bloquer votre carte » |
| **Harness** (harnais) | Tout ce qui entoure le modèle pour qu'il travaille : outils, mémoire, règles, contrôles. | Le modèle décide, le harness exécute |
| **Outil** | Ce qu'on branche à l'agent pour qu'il puisse chercher ou agir. | Les mains de l'agent |
| **Mémoire** (de l'agent) | Ce que l'agent garde pour s'en resservir : l'échange en cours (court terme) ou les données et conversations passées (long terme). | Son cahier de notes |
| **API** | Porte d'entrée qui permet à deux logiciels de se parler. | Le guichet d'un logiciel |
| **MCP** (*Model Context Protocol*) | Standard ouvert pour brancher une IA à des outils et à des données. | La prise USB-C de l'IA |
| **Prompt système** | Consignes permanentes données à l'IA avant toute question : rôle, objectif, règles. | « N'invente rien » |
| **Context engineering** | Choisir les informations que le modèle voit, pour qu'il ait ce qu'il faut pour bien répondre. | De quoi a-t-il besoin pour répondre ? |
| **Orchestration** | Enchaîner les étapes et faire circuler les informations entre le modèle, les outils et les agents. | Le chef d'orchestre |
| **Multi-agent** | Plusieurs agents spécialisés qui travaillent ensemble. | Une équipe, chacun son rôle |
| **Garde-fous** (*guardrails*) | Limites fixées à l'IA : droits réduits, actions interdites, validation humaine. | Il prépare l'e-mail, un humain l'envoie |
| **Bac à sable** (*sandbox*) | Espace isolé pour tester sans risque pour le vrai système. | Une erreur n'y a pas de conséquence |
| **Observabilité** | Pouvoir voir ce que l'agent a fait, quand et pourquoi. | Le journal de l'agent |
| **Les 4D** | Quatre compétences pour bien travailler avec l'IA : délégation, description, discernement et démarche responsable. | Je confie, j'explique, je vérifie, j'assume |

## Cadre légal et risques

| Terme | Définition | Pour m'en souvenir |
|---|---|---|
| **FINMA** | Autorité suisse qui surveille les banques, les assurances et les marchés financiers. | Même avec un fournisseur, la banque reste responsable |
| **nLPD** | Loi suisse sur la protection des données personnelles, révisée et en vigueur depuis septembre 2023. | Informer, protéger, permettre un avis humain |
| **Secret bancaire** | Obligation de ne pas révéler les données des clients d'une banque (art. 47 de la loi sur les banques). | Pas de données de clients dans un outil non autorisé |
| **AI Act** | Loi européenne sur l'IA. Plus l'usage est risqué, plus les règles sont strictes. | Peut concerner une banque suisse si le résultat sert dans l'UE |
| **Outsourcing** (externalisation) | Confier à un fournisseur une fonction de l'entreprise. | On délègue le travail, pas la responsabilité |
| **Gouvernance de l'IA** | Règles et rôles qui encadrent l'IA : qui décide, qui contrôle, qui est responsable. | Qui répond de quoi ? |
| **Explicabilité** | Capacité à faire comprendre à un humain comment l'IA arrive à son résultat. | Le contraire de la boîte noire |
| **Robustesse** | Capacité à rester fiable, même dans une situation nouvelle. | Le stop avec des autocollants, lu « cédez le passage » |
| **Analyse d'impact** | Étude des risques pour les personnes, à faire avant un traitement de données à risque élevé. | Avant le projet, pas après |
| **Décision automatisée** | Décision importante prise par une machine seule, sans humain. Selon la nLPD, la personne doit en être informée et peut demander qu'un humain la revoie, sauf exceptions. | Un crédit refusé par un programme |
| **Prompt injection** | Attaque qui cache une consigne dans un texte lu par l'IA, pour détourner son comportement. | L'e-mail piégé |
| **Deepfake** | Faux contenu très réaliste (image, vidéo ou voix) créé avec l'IA, qui peut servir à tromper ou à usurper une identité. | La fausse voix d'un proche au téléphone |
| **Minimiser** | N'utiliser et n'envoyer que les données vraiment nécessaires. | Le premier réflexe |
| **Anonymiser** | Modifier les données pour qu'on ne puisse plus retrouver la personne. | Pas de retour possible |
| **Pseudonymiser** | Remplacer le nom par un code. On peut retrouver la personne avec la table de correspondance. | La table reste à la banque |
| **Chiffrer** | Rendre des données illisibles pour ceux qui n'ont pas la clé. | Un coffre : sans la clé, on ne lit rien |
