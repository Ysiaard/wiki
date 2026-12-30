# Harness selon le Blog du Modérateur

!!! abstract "Programme"
    **« Qu'est-ce qu'un harnais d'agent IA ? »** (Blog du Modérateur, en français, environ 5 min). L'essentiel, sans code.

    - [Lire l'article](https://www.blogdumoderateur.com/harnais-agent-ia/)
    - [Définition du MCP](https://www.blogdumoderateur.com/definitions/mcp-model-context-protocol/)

!!! success "À retenir"
    - **Agent = modèle + harness** (« harnais » en français).
    - Le **modèle décide**, le **harness exécute** et contrôle.
    - Le **MCP** est la prise standard qui relie l'agent à ses outils.
    - Un bon harness peut compter **autant que le modèle**.

## Pourquoi un modèle ne suffit pas ?

Un modèle de langage produit du texte, et rien d'autre. Seul, il n'agit pas, ne garde rien d'une session à l'autre et ne vérifie pas son travail. Le harness est la **couche logicielle autour du modèle** qui s'occupe de tout cela.

1. Le modèle lit son contexte et **décide** de l'action suivante.
2. Le harness l'**exécute**, par exemple en lançant un outil.
3. Il renvoie le **résultat** au modèle, qui l'ajoute à son contexte.
4. La boucle recommence jusqu'à ce que la tâche soit terminée.

!!! example "Comme un nouveau collègue"
    Le **modèle** est une personne très douée, mais enfermée dans une pièce vide. Le **harness** lui donne un bureau, un cahier de notes, des logiciels, des règles à suivre et un responsable qui valide les décisions importantes.

## Que contient un harness ?

Chaque élément compense une limite du modèle.

| Élément | À quoi il sert |
|---|---|
| **Prompt système** | Les consignes permanentes : rôle, objectif, règles |
| **Outils** | Le modèle choisit l'outil, le harness le lance. La connexion passe souvent par le [MCP](#mcp). |
| **Bac à sable** | Un espace isolé pour travailler sans toucher au vrai système |
| **Mémoire et contexte** | Garder l'utile et résumer le reste (*compactage*) |
| **Boucles de vérification** | Tester, relire et corriger avant de continuer |
| **Garde-fous** | Autorisations, et validation humaine avant une action irréversible |
| **Observabilité** | Le journal : ce que l'agent a fait, et pourquoi |

!!! tip "Pour une banque"
    Les **garde-fous** et l'**observabilité** sont les plus importants. L'article rappelle que cette trace est souvent exigée dans les secteurs réglementés.

## Le MCP, en clair { #mcp }

Le **MCP** (*Model Context Protocol*) est un **standard pour brancher une IA à des outils et à des données**. Il est ouvert et a été lancé par Anthropic en novembre 2024. OpenAI, Google et Microsoft l'ont aussi adopté.

**Le problème** : avant, il fallait fabriquer un connecteur pour chaque IA et chaque outil.

| Pour relier 3 IA à 5 outils | Travail à faire |
|---|---|
| **Sans MCP** | 3 × 5 = **15** connecteurs différents |
| **Avec MCP** | 3 + 5 = **8** : chaque IA et chaque outil s'adapte une seule fois au standard |

C'est comme l'USB-C : une seule forme de prise, au lieu d'un câble différent pour chaque appareil.

**Les 3 parties :**

| Partie | Son rôle | Dans l'exemple |
|---|---|---|
| **Hôte** | L'application où tourne l'IA | Mon assistant IA |
| **Client MCP** | Dans l'hôte, il traduit la demande dans le langage du MCP | Le traducteur |
| **Serveur MCP** | Côté outil, il reçoit la demande et y répond | Celui de la base de données, celui de la messagerie |

!!! example "« Envoie le dernier rapport de ventes à Paul »"
    1. L'IA voit deux outils disponibles : la base de données et la messagerie.
    2. Elle demande le rapport à la base de données.
    3. Elle demande à la messagerie de l'envoyer.

    L'IA parle aux deux outils de la même façon : c'est ça, le MCP.

**À ne pas confondre :**

| | Ce que c'est |
|---|---|
| **RAG** | Une méthode pour **trouver des informations** et enrichir la réponse |
| **MCP** | Une **prise standard** pour accéder à des données **et agir** |
| **Harness** | **Tout ce qui entoure** le modèle. Il peut utiliser le MCP et le RAG. |

!!! warning "Une prise n'est pas une sécurité"
    Brancher un outil, c'est donner un accès. Il faut choisir quels outils on connecte, avec quels droits, et ce qui demande une validation.

## Harness d'agent ou d'évaluation ?

Le mot vient du test de logiciels, d'où la confusion.

| | Harness d'agent | Harness d'évaluation |
|---|---|---|
| **Sert à** | Faire travailler le modèle | Mesurer ses performances |
| **Quand ?** | Pendant la tâche | Après coup |

## Ce que ça change

Trois métiers qui s'emboîtent, du plus petit au plus grand :

| | On travaille sur | Question |
|---|---|---|
| **Prompt engineering** | La consigne | Comment bien demander ? |
| **Context engineering** | Les informations que le modèle voit | De quoi a-t-il besoin pour répondre ? |
| **Harness engineering** | Tout l'environnement du modèle | Comment le faire travailler de façon fiable ? |

- **Choisir son harness et choisir son modèle** sont deux décisions différentes.
- Un bon harness avec un modèle moyen **peut** faire mieux qu'un mauvais harness avec un modèle puissant.
- En production, la plupart des problèmes viendraient du harness, par exemple d'un garde-fou manquant.
- Le terme est récent (début 2026), et la frontière bouge : une partie de ce travail pourrait passer dans les modèles.
