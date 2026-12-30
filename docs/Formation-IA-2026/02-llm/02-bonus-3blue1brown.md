# Bonus : « Large Language Models explained briefly »

!!! abstract "Programme"
    **3Blue1Brown**, 8 min. Une des meilleures explications visuelles des LLM.

    - [Voir la leçon](https://www.3blue1brown.com/lessons/mini-llm)

Cette leçon ressemble beaucoup au [cours de Google](03-google-llm.md). Cette page ne garde que ce qu'elle apporte **en plus**.

!!! success "À retenir"
    - **Un chatbot** complète un dialogue entre un utilisateur et un assistant.
    - **Une part de hasard** dans le choix des mots rend le texte plus naturel.
    - **Deux entraînements** : d'abord compléter du texte, puis devenir un bon assistant (RLHF).
    - **Les mots deviennent des nombres**, et ces nombres changent selon le contexte.
    - **Même les experts** ont du mal à expliquer pourquoi le modèle donne une réponse précise.

## Comment un LLM devient un chatbot

Un LLM ne sait faire qu'une chose : prédire la suite d'un texte. Pour en faire un chatbot, on lui donne une sorte de **scénario** à compléter :

1. un texte présente un dialogue entre un utilisateur et un assistant IA ;
2. on y ajoute la question de l'utilisateur ;
3. le modèle prédit, mot après mot, ce que l'assistant répondrait.

## Pourquoi la réponse change à chaque fois

Le modèle lui-même est **déterministe** : avec le même texte, il calcule toujours les mêmes probabilités. C'est le **choix du mot** qui contient du hasard : on ne prend pas toujours le plus probable, car le texte paraît alors plus naturel.

## Les deux entraînements

| | 1. Pré-entraînement | 2. RLHF |
|---|---|---|
| **But** | Savoir compléter n'importe quel texte | Être un bon assistant |
| **Comment** | Le modèle devine le dernier mot d'un très grand nombre de textes | Des humains signalent les réponses inutiles ou problématiques, et le modèle s'ajuste |

Au départ, les paramètres sont réglés **au hasard** : le modèle écrit n'importe quoi. Il s'améliore exemple après exemple, jusqu'à bien réagir à des textes qu'il n'a jamais vus.

!!! example "Des quantités difficiles à imaginer"
    - **Lire** les textes d'entraînement de GPT-3 prendrait plus de **2 600 ans** à un humain, jour et nuit.
    - **Calculer** l'entraînement des plus grands modèles, à un milliard d'opérations par seconde, prendrait plus de **100 millions d'années**.

## Pourquoi le Transformer a tout changé

- **Avant 2017**, la plupart des modèles lisaient le texte un mot à la fois.
- **Le Transformer** lit tout le texte **en même temps**, en parallèle.
- Il profite ainsi des **GPU**, des puces conçues pour faire beaucoup de calculs à la fois. C'est ce qui rend possible l'entraînement de très grands modèles.

## Ce qui se passe à l'intérieur

1. **Transformer les mots en nombres** : chaque mot devient une longue liste de nombres (un **vecteur**) qui représente son sens.
2. **Attention** : ces listes « communiquent » entre elles et s'ajustent selon le contexte.
3. **Réseau de neurones classique** (*feed-forward*) : il donne au modèle plus de place pour retenir ce qu'il a appris sur la langue.
4. Les étapes 2 et 3 **se répètent** de nombreuses fois.
5. **Prédiction** : le modèle donne une probabilité à chaque mot suivant possible.

!!! example "Le mot « avocat »"
    Dans « l'avocat plaide au tribunal » et « l'avocat est bien mûr », le mot est le même. Grâce à l'attention, ses nombres changent selon les mots voisins : d'un côté le métier, de l'autre le fruit.

## Une « boîte noire »

Les chercheurs conçoivent l'architecture, mais le comportement du modèle vient de ses milliards de paramètres, réglés pendant l'entraînement. Il est donc **très difficile d'expliquer pourquoi** il donne une réponse précise.

!!! warning "Pourquoi c'est important en banque"
    Une banque doit pouvoir justifier certaines décisions, comme un refus de crédit. Ce manque d'explication est donc un vrai point de vigilance. À relier à la page [IA en banque : cadre légal et risques](../05-cadre-legal-risques/01-cadre-legal-risques.md).

Source : [3Blue1Brown, « Large Language Models explained briefly »](https://www.3blue1brown.com/lessons/mini-llm) (en anglais). L'exemple de l'avocat et la remarque sur la banque sont des ajouts.
