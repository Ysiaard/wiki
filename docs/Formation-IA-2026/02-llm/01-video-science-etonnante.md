# Vidéo « Ce qui se cache derrière le fonctionnement de ChatGPT »

!!! abstract "Programme"
    **Science Étonnante**, David Louapre, 27 min. Une explication claire, en français, de la prédiction du mot suivant, de l'entraînement et des transformers.

    - [Rechercher la vidéo sur YouTube](https://www.youtube.com/results?search_query=Science+%C3%89tonnante+Ce+qui+se+cache+derri%C3%A8re+le+fonctionnement+de+ChatGPT)

!!! success "À retenir"
    - **ChatGPT complète du texte** : il calcule, morceau par morceau, la suite la plus plausible.
    - **Plausible ne veut pas dire vrai** : le modèle ne sait pas ce qu'est la vérité.
    - **Token** : un mot ou une portion de mot.
    - **Entraînement** : on cache un mot du texte, et le modèle apprend à le deviner.
    - **Fenêtre de contexte** : la quantité de texte qu'il prend en compte pour trouver la suite.

## Un modèle de fondation

Un **modèle de fondation** est entraîné sur une tâche générique, puis peut être adapté à beaucoup d'usages différents. Exemple : **GPT**, le modèle derrière ChatGPT.

## Compléter une phrase

Le modèle complète un texte mot après mot. Il y a souvent plusieurs suites possibles : il ne donne donc pas une réponse unique, mais une **liste de mots envisageables, chacun avec une probabilité**.

!!! example "« Le chat dort sur le… »"
    | Suite possible | Probabilité (chiffres inventés) |
    |---|---|
    | canapé | 45 % |
    | lit | 30 % |
    | tapis | 15 % |
    | autres mots | 10 % |

    Un mot est choisi dans la liste, ajouté à la phrase, et le calcul recommence. C'est pourquoi la même question peut donner des réponses différentes.

!!! warning "Plausible ne veut pas dire vrai"
    Une phrase **plausible** ressemble à ce qu'on trouverait dans les textes d'entraînement. Le modèle ne cherche pas à dire la vérité : il fabrique une phrase crédible, qui peut être fausse.

## Les tokens

Un **token** est un mot ou une portion de mot. GPT-3 utilise environ **50 000 tokens**. En les assemblant, il peut former des mots dans toutes les langues.

## L'entraînement

1. On prend une très grande quantité de textes.
2. On cache un mot : le modèle doit deviner la suite.
3. On compare avec le vrai mot, et le modèle ajuste ses paramètres.
4. On recommence un très grand nombre de fois.

**Pourquoi c'est pratique** : en apprentissage supervisé, il faut une grande base de données avec les réponses attendues, préparée par des humains. Ici, la réponse est déjà dans le texte : c'est le mot caché. On parle d'apprentissage **non supervisé**, ou plus précisément **auto-supervisé**.

**Une date limite** : l'entraînement s'arrête à une date donnée. Le modèle ne connaît pas ce qui s'est passé après, sauf si on lui donne l'information ou un accès au web.

## La fenêtre de contexte

La **fenêtre de contexte** est la quantité de texte que le modèle prend en compte pour estimer le prochain mot. Ce qui dépasse n'est pas pris en compte.

## GPT-3 en chiffres

| | GPT-3 |
|---|---|
| **Sortie** | 2020 |
| **Paramètres** (les réglages internes ajustés pendant l'entraînement) | 175 milliards |
| **Tokens différents** | Environ 50 000 |
| **Fenêtre de contexte** | 2 048 tokens, soit quelques pages |
| **Langue des textes d'entraînement** | Anglais à 93 % |

Source : [article scientifique de GPT-3](https://arxiv.org/abs/2005.14165) (en anglais).

**Et depuis ?** GPT-4 est sorti en mars 2023, et d'autres versions ont suivi. En décembre 2026, la plus récente est [GPT-6.3 Astra](https://www.cnbc.com/2026/12/11/openai-announces-gpt-6point3-astra-its-latest-ai-model.html). Le principe de base reste le même.
