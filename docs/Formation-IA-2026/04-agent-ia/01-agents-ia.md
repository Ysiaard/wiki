# Les agents IA

!!! abstract "Programme"
    Des IA qui ne se contentent plus de répondre, mais qui agissent dans des outils.

    - [« Qu'est-ce qu'un agent d'IA ? » (Google Cloud)](https://cloud.google.com/discover/what-are-ai-agents?hl=fr)
    - [« Agents IA en 2025 : attentes et réalité » (IBM)](https://www.ibm.com/fr-fr/think/insights/ai-agents-2025-expectations-vs-reality)

!!! success "À retenir"
    - Un **agent IA** reçoit un **objectif**, choisit les étapes et **agit** avec des outils.
    - Il a 3 composants : un **modèle** (le cerveau), des **outils** (les mains) et une **orchestration** (le chef d'orchestre).
    - Du moins au plus autonome : **bot**, **assistant**, **agent**.
    - Plus il est autonome, plus il faut de **contrôles** : droits limités, validation humaine, journal des actions.
    - L'agent agit, mais c'est toujours un **humain qui est responsable**.

## Qu'est-ce qu'un agent IA ?

C'est un logiciel qui utilise l'IA pour **atteindre un objectif et effectuer des tâches à la place de l'utilisateur**. Il peut raisonner, planifier, garder des informations en mémoire et prendre certaines décisions.

!!! example "Organiser une réunion"
    - **Un LLM seul** rédige l'invitation.
    - **Un agent** regarde les agendas, trouve un créneau, réserve la salle, envoie l'invitation et propose une autre date si quelqu'un refuse.

??? question "C'est quoi multimodal ?"
    Une IA **multimodale** peut traiter plusieurs types de contenu : texte, image, voix, vidéo, code… Une **modalité** est un type de contenu.

    Exemple : tu lui envoies la photo d'une facture et tu lui demandes par écrit le montant total. Elle comprend l'image **et** le texte.

    Pour un agent, c'est comme avoir des yeux et des oreilles : il peut lire un document, regarder une capture d'écran ou écouter une demande.

## Agent, assistant ou bot ?

| | Bot | Assistant IA | Agent IA |
|---|---|---|---|
| **En bref** | Suit un script | M'aide quand je demande | Travaille vers un objectif |
| **Autonomie** | Faible | Moyenne | Élevée |
| **Qui décide ?** | Des règles écrites à l'avance | Moi : il propose, je choisis | Lui, dans les limites qu'on lui fixe |
| **Démarre quand ?** | Un mot ou une commande le déclenche | Je lui pose une question | On lui donne un objectif, ou un événement le déclenche |
| **Tâches** | Simples et répétitives | Simples, une demande à la fois | Complexes, en plusieurs étapes |
| **Apprentissage** | Très limité ou absent | Possible | Souvent, grâce à sa mémoire et aux retours |
| **Exemple à la banque** | « Tapez 1 pour bloquer votre carte » | Résumer un document à ma demande | Traiter une demande : lire, vérifier, créer le ticket, relancer |

La limite n'est pas nette : Google considère qu'un assistant est un agent conçu pour travailler avec l'utilisateur, sous sa supervision.

## De quoi est fait un agent ?

| Composant | Son rôle | Comme |
|---|---|---|
| **Modèle** | Un LLM qui comprend, raisonne et décide de la prochaine étape | Le cerveau |
| **Outils** | Recherche web, e-mail, base de données, logiciels… | Les mains |
| **Orchestration** | Enchaîne les étapes et fait circuler les informations | Le chef d'orchestre |

On lui donne aussi :

- **Un persona** : son rôle, son style et ses consignes, pour qu'il reste cohérent.
- **Une mémoire** :

| Mémoire | Ce qu'elle garde |
|---|---|
| **Court terme** | L'échange en cours |
| **Long terme** | Les données et les conversations passées |
| **Épisodique** | Des expériences précises : ce qui a été fait et le résultat |
| **Consensuelle** | Les informations partagées entre plusieurs agents |

## Comment travaille-t-il ?

Il répète une boucle jusqu'à atteindre l'objectif :

1. **Observer** : récupérer les informations utiles.
2. **Raisonner et planifier** : choisir la prochaine étape.
3. **Agir** : utiliser un outil.
4. **Vérifier** le résultat, puis recommencer si besoin.

Il peut aussi **collaborer** avec des humains ou d'autres agents, et **s'améliorer** grâce aux retours.

!!! info "Que veut dire « apprendre » ici ?"
    En général, le LLM **n'est pas réentraîné** pendant que l'agent travaille. L'agent s'améliore surtout grâce à ce qu'il garde en **mémoire** et aux consignes qu'on ajuste.

## Les types d'agents

**Selon l'interaction**

| | Agent de surface | Agent d'arrière-plan |
|---|---|---|
| **Principe** | Discute avec l'utilisateur | Travaille seul, sans conversation |
| **Déclenché par** | Une question | Un événement, par exemple l'arrivée d'un e-mail |
| **Exemples** | Service client, enseignement | Tâches courantes, analyse de données, workflows |

**Selon le nombre**

| | Agent unique | Multi-agent |
|---|---|---|
| **Principe** | Un seul agent fait tout | Plusieurs agents spécialisés collaborent, ou se confrontent |
| **Adapté à** | Une tâche bien définie | Une tâche complexe, avec plusieurs rôles |
| **Modèle** | Un seul | Chaque agent peut avoir le sien |

## Les avantages

- **Productivité** : les tâches répétitives sont automatisées, et plusieurs agents peuvent travailler en même temps.
- **Adaptation** : l'agent change son plan si la situation change.
- **Problèmes complexes** : plusieurs agents spécialisés peuvent combiner leurs forces et se relire.
- **Action** : grâce aux outils, l'IA ne fait pas que répondre.
- **Simulation** : des agents peuvent imiter des comportements humains, par exemple pour tester un scénario.

## Les limites

| Limite | Pourquoi |
|---|---|
| **Empathie et relations humaines** | L'agent comprend mal les émotions et les signaux non verbaux. |
| **Enjeux éthiques élevés** | Il n'a pas de jugement moral : justice, santé… |
| **Environnement physique imprévisible** | Chirurgie, chantier, secours : il faut s'adapter en temps réel. |
| **Coût** | Un agent avancé demande beaucoup de calcul. |

!!! warning "Un agent qui se trompe agit"
    Un LLM qui se trompe donne une mauvaise **réponse**. Un agent qui se trompe peut faire une mauvaise **action** : envoyer un e-mail, modifier une donnée. Et une erreur au début peut se répéter dans les étapes suivantes.

## Les cas d'utilisation

| Agent | Ce qu'il fait |
|---|---|
| **Client** | Répond, résout un problème, recommande un produit |
| **Collaborateur** | Répond aux employés, traduit, gère les tâches répétitives |
| **Créatif** | Aide à créer des textes, des images et des campagnes |
| **Données** | Analyse des données et en tire des informations utiles |
| **Code** | Aide à écrire et à comprendre du code |
| **Sécurité** | Aide à prévenir, détecter et traiter les attaques |

## Attentes et réalité (IBM)

IBM a interrogé 4 de ses experts sur les promesses faites autour des agents. L'article date de 2025, et ils ne sont pas tous d'accord.

| On entend | Les experts nuancent |
|---|---|
| **1. « C'est l'année des agents »** | Beaucoup d'entreprises **explorent**. Souvent, un « agent » est un LLM à qui on a ajouté un peu de planification et des outils. |
| **2. « Ils gèrent seuls des tâches très complexes »** | Ça marche pour des cas simples. Pour les cas complexes, la technologie n'est pas encore mûre. |
| **3. « Un orchestrateur dirigera les autres agents »** | Un grand modèle coordonne des agents spécialisés : utile parfois, mais pas nécessaire partout. |
| **4. « Ils vont aider les employés »** | Oui, s'ils **assistent** sans remplacer. L'humain garde la décision finale. |

### Les filets de sécurité

Pour un secteur à haut risque, il faut prévoir :

- **Des tests dans un bac à sable** : un environnement isolé, où une erreur n'a pas de conséquence.
- **Un retour en arrière** : pouvoir annuler ce que l'agent a fait.
- **Un journal d'audit** : savoir exactement ce qu'il a fait, et quand.

!!! warning "Qui est responsable ?"
    **Une personne de l'entreprise, jamais l'IA.** Un agent agit en notre nom : il pourrait par exemple supprimer des dossiers sensibles. Et il va si vite qu'on peut ne pas remarquer l'erreur tout de suite.

### L'entreprise est-elle prête ?

Pour un des experts, le frein n'est pas la performance des modèles, mais la **préparation de l'entreprise** :

- **Partir du problème**, pas de la technologie. L'erreur classique est de choisir l'outil, puis de chercher à quoi il peut servir.
- **Organiser ses documents**, pour que les agents puissent y chercher. C'est le lien avec le [RAG](../03-rag/01-rag-google-cloud.md).
- **Ouvrir ses systèmes** aux agents, grâce aux API.
- **Choisir son fournisseur avec prudence** : certains récupèrent les données qu'on leur envoie.

!!! info "C'est quoi une API ?"
    Une **API** est une porte d'entrée qui permet à deux logiciels de se parler. L'agent passe par elle pour lire une information ou lancer une action dans un autre logiciel.

## Résumé des deux articles

| | Google Cloud | IBM |
|---|---|---|
| **Question** | C'est quoi un agent, et comment ça marche ? | Les promesses sont-elles réalistes ? |
| **Ton** | Plutôt enthousiaste | Plus prudent |
| **Autonomie** | L'agent décide et agit seul pour atteindre son objectif | Pas encore pour les tâches complexes |
| **Plusieurs agents** | Ils combinent leurs forces | Utile parfois, pas partout |
| **Place de l'humain** | Libéré des tâches répétitives | Garde la décision finale et la responsabilité |
| **Limites citées** | Empathie, éthique, monde physique, coût | Maturité, contrôle, préparation de l'entreprise |

**Ils sont d'accord sur l'essentiel** : un agent s'appuie sur un LLM, planifie, utilise des outils et agit pour atteindre un objectif.

**En une phrase** : Google explique ce qu'un agent **peut** faire, IBM rappelle ce qu'il faut **prévoir** avant de le laisser faire.

!!! tip "Points de vigilance"
    1. **Partir d'un vrai besoin**, et commencer par une tâche simple.
    2. **Préparer** les documents et les accès aux systèmes.
    3. **Limiter les droits** de l'agent.
    4. **Tester** dans un bac à sable.
    5. **Faire valider** par un humain les actions importantes.
    6. **Tout tracer**, et pouvoir revenir en arrière.
    7. **Nommer un responsable**.
