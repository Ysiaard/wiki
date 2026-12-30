# LLM

!!! success "L'essentiel en 5 phrases"
    1. Un **LLM** est un modèle de Deep Learning qui prédit la suite d'un texte, morceau par morceau.
    2. Il est construit sur une architecture, presque toujours le **Transformer**, puis **entraîné** sur une énorme quantité de textes.
    3. Grâce à l'**attention**, il tient compte du contexte pour comprendre chaque mot.
    4. Il répond ce qui est **plausible**, pas forcément ce qui est **vrai**.
    5. **ChatGPT** est l'application ; **GPT** est le modèle qui tourne derrière.

## Où se place le LLM ?

![Schéma : le LLM est dans le Deep Learning, lui-même dans le Machine Learning, lui-même dans l'IA ; le Transformer sert à le construire, et il est utilisé par des applications comme ChatGPT, Claude ou Gemini](../schemas/RECAP_LLM.drawio.svg)
## Architecture, modèle, application

| Mot | Ce que c'est | Exemple |
|---|---|---|
| **Architecture** | Le plan : quelles couches, dans quel ordre, avec quels calculs | Transformer |
| **Modèle** | Le résultat de l'entraînement | GPT, Claude, Gemini |
| **Application** | L'outil que j'utilise | ChatGPT |

!!! example "Comme un enfant qui apprend à parler"
    1. **L'architecture** est le cerveau du bébé : il peut apprendre, mais il ne sait encore rien. Il babille, comme le modèle qui écrit n'importe quoi au début.
    2. **L'entraînement**, ce sont toutes les phrases qu'il entend. Il essaie, se trompe et s'améliore : le modèle, lui, ajuste ses paramètres.
    3. **Le modèle** est l'enfant qui sait parler.
    4. **L'application** est le téléphone que j'utilise pour discuter avec lui.

    **Modèle = architecture + paramètres appris**

    *La limite de l'image : l'enfant comprend le monde, le modèle prédit seulement la suite d'un texte.*

**Le Transformer n'est pas la seule architecture :**

| Architecture | Surtout utilisée pour | Son idée |
|---|---|---|
| **CNN** | Les images | Parcourt l'image petit carré par petit carré |
| **RNN** (réseau récurrent) | Le texte et la voix, surtout avant 2017 | Lit mot après mot, avec une petite mémoire |
| **Transformer** | Le texte, et de plus en plus le reste | Regarde tout en même temps grâce à l'attention |
| **Mamba** (plus récent) | Les textes très longs | Lit dans l'ordre avec une mémoire améliorée, pour consommer moins |

## De ma question à la réponse

![Schéma : ma question est découpée en tokens, transformée en nombres, ajustée par l'attention, puis le modèle calcule des probabilités et choisit un mot ; il l'ajoute au texte et recommence, jusqu'à la réponse complète](../schemas/RECAP_LLM_QR.drawio.svg)

*Les probabilités sont inventées pour l'exemple.*

Le mot choisi n'est pas toujours le plus probable. C'est pourquoi la même question peut donner des réponses différentes.

!!! example "L'attention, avec le mot « avocat »"
    Dans « l'avocat plaide au tribunal » et « l'avocat est bien mûr », le mot est le même. Grâce à l'attention, le modèle regarde les mots voisins et comprend : d'un côté le métier, de l'autre le fruit.

## La fenêtre de contexte

C'est la quantité de texte que le modèle peut prendre en compte en une fois : ma question, les documents que je lui donne et le début de notre conversation.

- **Ce qui dépasse n'est pas pris en compte** : dans une très longue conversation, il peut « oublier » le début.
- **Le bon réflexe** : donner seulement les informations utiles, et ouvrir une nouvelle conversation quand je change de sujet.

## Comment il apprend

1. **Pré-entraînement** : il devine le mot suivant dans un très grand nombre de textes. Il apprend à compléter du texte.
2. **RLHF** : des humains évaluent ses réponses, et il s'ajuste. Il apprend à être un bon assistant.

## 6 techniques pour un bon prompt

| Technique | Exemple |
|---|---|
| **1. Donner du contexte** | « Je prépare une formation pour des collègues débutants. » |
| **2. Montrer un exemple** | « Voici un texte dont j'aime le style. » |
| **3. Fixer des contraintes** | « 10 lignes maximum, sous forme de tableau. » |
| **4. Découper en étapes** | « Liste d'abord les risques, puis classe-les. » |
| **5. Laisser réfléchir** | « Réfléchis avant de répondre. » |
| **6. Donner un rôle ou un ton** | « Réponds comme une formatrice patiente. » |

## Points de vigilance

!!! warning ""
    - **Hallucination** : le modèle peut donner une réponse fausse avec assurance. Plausible ne veut pas dire vrai, il faut donc vérifier.
    - **Penser à la date** : le modèle ne connaît pas ce qui s'est passé après son entraînement, sauf si on lui donne l'information.
    - **Surveiller les biais**, surtout si une décision concerne un client.
    - **« Boîte noire »** : il est très difficile d'expliquer pourquoi le modèle donne une réponse précise.

## Pour revoir les détails

- [Vidéo Science Étonnante](../Formation-IA-2026/02-llm/01-video-science-etonnante.md)
- [Bonus 3Blue1Brown](../Formation-IA-2026/02-llm/02-bonus-3blue1brown.md)
- [Cours de Google sur les LLM](../Formation-IA-2026/02-llm/03-google-llm.md)
- [Cours « AI Fluency »](../Formation-IA-2026/04-agent-ia/04-ai-fluency.md), pour les prompts
- [Récap – Base de l'IA et du Machine Learning](01-bases-ia-machine-learning.md)
