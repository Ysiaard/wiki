# Agents IA

!!! success "L'essentiel en 5 phrases"
    1. Un **agent IA** reçoit un objectif, choisit les étapes et **agit** avec des outils.
    2. **Agent = modèle + harness** : le modèle décide, le harness exécute et contrôle.
    3. Le **MCP** est la prise standard qui relie l'agent à ses outils.
    4. Plus un agent est autonome, plus il faut de **contrôles**.
    5. L'agent agit, mais c'est toujours un **humain qui est responsable**.

## Comment ça marche ?

![Schéma d'un agent IA : un humain donne un objectif ; dans le harness, le LLM observe, raisonne, agit avec des outils reliés par le MCP, puis vérifie et recommence jusqu'au résultat ; des garde-fous, des consignes, un bac à sable, une mémoire et un journal l'encadrent](../schemas/RECAP_AGENTS_IA.drawio.svg)

1. **Observer** : l'agent lit la demande et la situation.
2. **Raisonner** : le LLM choisit la prochaine étape.
3. **Agir** : le harness lance l'outil choisi.
4. **Vérifier** : si l'objectif n'est pas atteint, la boucle recommence.

!!! example "Organiser une réunion"
    **Un LLM seul** rédige l'invitation. **Un agent** regarde les agendas, réserve la salle, envoie l'invitation et propose une autre date si quelqu'un refuse.

## Bot, assistant ou agent ?

| | Bot | Assistant | Agent |
|---|---|---|---|
| **En bref** | Suit un script | M'aide quand je demande | Travaille vers un objectif |
| **Qui décide ?** | Des règles fixes | Moi | Lui, dans les limites fixées |
| **Autonomie** | Faible | Moyenne | Élevée |

## RAG, MCP, harness : ne plus confondre

| | Ce que c'est | Comme |
|---|---|---|
| **LLM** | Le modèle qui comprend et décide | Le cerveau |
| **RAG** | Une méthode pour trouver des informations | La bibliothèque |
| **MCP** | Un standard pour brancher des outils | La prise |
| **Harness** | Tout ce qui entoure le modèle | Le bureau, avec ses règles |
| **Agent** | L'ensemble, qui agit pour atteindre un objectif | Le collègue au travail |

## Que contient un harness ?

| Élément | À quoi il sert |
|---|---|
| **Prompt système** | Les consignes permanentes : rôle, objectif, règles |
| **Outils** | Chercher et agir. Le modèle choisit l'outil, le harness le lance |
| **Mémoire** | Garder les informations utiles |
| **Bac à sable** | Travailler sans toucher au vrai système |
| **Vérification** | Tester, relire et corriger avant de continuer |
| **Garde-fous** | Limiter les droits, et demander une validation humaine |
| **Journal** (observabilité) | Voir ce que l'agent a fait, et pourquoi |

## Le MCP en un exemple

Je veux relier **3 IA** à **5 outils** (agenda, messagerie, base de données…) :

| | Travail à faire |
|---|---|
| **Sans MCP** | 3 × 5 = **15** connecteurs différents |
| **Avec MCP** | 3 + 5 = **8** : chaque IA et chaque outil s'adapte une seule fois |

C'est comme l'USB-C : une seule forme de prise pour tout. Mais **une prise n'est pas une sécurité** : il faut choisir quels outils on branche, et avec quels droits.

## Bien travailler avec l'IA : les 4D

| | La question à se poser |
|---|---|
| **Délégation** | Qu'est-ce que je lui confie ? |
| **Description** | Est-ce que j'explique bien ce que je veux ? |
| **Discernement** | Est-ce que le résultat est bon ? |
| **Démarche responsable** | Est-ce que je peux l'assumer ? |

## Attentes et réalité

| On entend | Les experts d'IBM nuancent (2025) |
|---|---|
| **« C'est l'année des agents »** | Beaucoup d'entreprises explorent encore |
| **« Ils gèrent seuls des tâches très complexes »** | Ça marche pour des cas simples, pas encore pour les cas complexes |
| **« Un orchestrateur dirigera les autres agents »** | Utile parfois, pas nécessaire partout |
| **« Ils vont aider les employés »** | Oui, s'ils assistent sans remplacer : l'humain garde la décision finale |

## Points de vigilance

!!! warning "Un agent qui se trompe agit"
    Un LLM qui se trompe donne une mauvaise réponse. Un agent qui se trompe peut faire une mauvaise **action**.

    **Pour éviter ça, avant de lancer un agent :**

    - **Partir d'un vrai besoin**, et commencer par une tâche simple.
    - **Limiter ses droits** au strict nécessaire.
    - **Tester** dans un bac à sable.
    - **Faire valider** par un humain les actions importantes.
    - **Tout tracer**, et pouvoir revenir en arrière.
    - **Nommer un responsable**.

## Pour revoir les détails

- [Les agents IA](../Formation-IA-2026/04-agent-ia/01-agents-ia.md)
- [Harness selon le Blog du Modérateur](../Formation-IA-2026/04-agent-ia/02-harness-blog-moderateur.md)
- [Cours « AI Fluency »](../Formation-IA-2026/04-agent-ia/04-ai-fluency.md)
- [Récap – RAG](03-rag.md)
