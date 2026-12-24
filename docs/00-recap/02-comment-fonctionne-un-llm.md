# Récap – Comment fonctionne un LLM

!!! success "L'essentiel en 5 phrases"
    1. Un **LLM** est un modèle de Deep Learning qui prédit la suite d'un texte, morceau par morceau.
    2. Il est construit sur une architecture, presque toujours le **Transformer**, puis **entraîné** sur une énorme quantité de textes.
    3. Grâce à l'**attention**, il tient compte du contexte pour comprendre chaque mot.
    4. Il répond ce qui est **plausible**, pas forcément ce qui est **vrai**.
    5. **ChatGPT** est l'application ; **GPT** est le modèle qui tourne derrière.

## Où se place le LLM ?

![Schéma : le LLM est dans le Deep Learning, lui-même dans le Machine Learning, lui-même dans l'IA ; le Transformer est son plan de construction et ChatGPT une application qui fait tourner un modèle GPT](../schemas/place-llm.drawio.svg)

Un LLM est donc à la fois du Deep Learning, du Machine Learning et de l'IA, comme un chat est à la fois un félin et un animal.

## Architecture, modèle, application

| Mot | Ce que c'est | Exemple |
|---|---|---|
| **Architecture** | Le plan : quelles couches, dans quel ordre, avec quels calculs | Transformer |
| **Modèle** | Le résultat de l'entraînement | GPT, Claude, Gemini |
| **Application** | L'outil que j'utilise | ChatGPT |

!!! example "Comme une école"
    1. **L'architecture** est le plan du bâtiment.
    2. **La construction** donne une école vide : les paramètres sont réglés au hasard, le modèle écrit n'importe quoi.
    3. **L'entraînement** fait venir les élèves, qui apprennent : le modèle lit des textes et ajuste ses paramètres.

    **Modèle = architecture + paramètres appris**

**Le Transformer n'est pas la seule architecture :**

| Architecture | Surtout utilisée pour | Son idée |
|---|---|---|
| **CNN** | Les images | Parcourt l'image petit carré par petit carré |
| **RNN** (réseau récurrent) | Le texte et la voix, surtout avant 2017 | Lit mot après mot, avec une petite mémoire |
| **Transformer** | Le texte, et de plus en plus le reste | Regarde tout en même temps grâce à l'attention |
| **Mamba** (plus récent) | Les textes très longs | Lit dans l'ordre avec une mémoire améliorée, pour consommer moins |

## De ma question à la réponse

![Schéma : le texte est découpé en tokens, transformé en nombres, ajusté par l'attention, puis le modèle calcule des probabilités et choisit un mot ; il l'ajoute au texte et recommence](../schemas/question-reponse.drawio.svg)

*Les probabilités sont inventées pour l'exemple.*

Le mot choisi n'est pas toujours le plus probable. C'est pourquoi la même question peut donner des réponses différentes.

## Comment il apprend

1. **Pré-entraînement** : il devine le mot suivant dans un très grand nombre de textes. Il apprend à compléter du texte.
2. **RLHF** : des humains évaluent ses réponses, et il s'ajuste. Il apprend à être un bon assistant.

## Les termes à connaître

| Terme | Définition |
|---|---|
| **LLM** | *Large Language Model*, grand modèle de langage. Il prédit la suite d'un texte. |
| **Token** (jeton) | Mot ou morceau de mot. C'est l'unité que le modèle lit et écrit. |
| **Paramètre** | Réglage interne du modèle, sous forme de nombre, ajusté pendant l'entraînement. Les grands modèles en ont des centaines de milliards. |
| **Vecteur** | Longue liste de nombres qui représente le sens d'un mot. |
| **Attention** | Mécanisme qui permet au modèle de repérer quels autres mots comptent pour comprendre un mot. |
| **Fenêtre de contexte** | Quantité de texte que le modèle peut prendre en compte en une fois. |
| **Modèle de fondation** | Modèle entraîné sur une tâche générique, puis adapté à beaucoup d'usages. |
| **Hallucination** | Réponse fausse présentée avec assurance. |
| **Biais** | Préjugé présent dans les données, que le modèle peut reproduire. |

## À retenir pour la banque

!!! warning "Points de vigilance"
    - **Vérifier** : plausible ne veut pas dire vrai.
    - **Penser à la date** : le modèle ne connaît pas ce qui s'est passé après son entraînement, sauf si on lui donne l'information.
    - **Surveiller les biais**, surtout si une décision concerne un client.
    - **« Boîte noire »** : il est très difficile d'expliquer pourquoi le modèle donne une réponse précise.

## Pour revoir les détails

- [Vidéo Science Étonnante](../Formation-IA-2026/Jour-2/01-video-science-etonnante.md)
- [Bonus 3Blue1Brown](../Formation-IA-2026/Jour-2/02-bonus-3blue1brown.md)
- [Cours de Google sur les LLM](../Formation-IA-2026/Jour-2/03-google-llm.md)
- [Récap du Jour 1](01-bases-ia-machine-learning.md)
