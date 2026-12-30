# Base de l'IA et du Machine Learning

!!! success "L'essentiel en 5 phrases"
    1. L'**IA** simule des capacités humaines, comme percevoir et raisonner, mais elle n'a ni émotions ni volonté.
    2. Le **Machine Learning** est une branche de l'IA : le programme apprend à partir de données.
    3. Le **Deep Learning** est une branche du Machine Learning, basée sur des réseaux de neurones artificiels.
    4. Un **modèle** se construit avec des exemples (apprentissage), puis s'utilise sur de nouveaux cas (prédiction).
    5. L'IA repère des **corrélations**, elle ne comprend pas la réalité : la qualité des données est essentielle.

## Le schéma d'ensemble

![Schéma : le Deep Learning est dans le Machine Learning, lui-même dans l'IA ; la Data Science les recoupe ; le Machine Learning a trois façons d'apprendre : supervisé, non supervisé et essai/erreur, avec un exemple pour chacune](../schemas/RECAP_BASE_IA.drawio.svg)

## Programme classique ou Machine Learning ?

| | Programme classique | Machine Learning |
|---|---|---|
| **Qui trouve les règles ?** | L'humain les écrit toutes | Le programme les apprend à partir des données |
| **Exemple : estimer une maison** | « Ajouter un montant fixe par chambre » | Il regarde des milliers de ventes et trouve ce qui fait le prix |
| **Limite** | Vite dépassé si le problème est complexe | Dépend de la qualité des données |

## Les 3 façons d'apprendre

| | Supervisé | Non supervisé | Essai/erreur (renforcement) |
|---|---|---|---|
| **Ce qu'on lui donne** | Des exemples **avec** la bonne réponse | Des exemples **sans** réponse | Un objectif et des contraintes |
| **Ce qu'il fait** | Apprend à retrouver la réponse | Regroupe ce qui se ressemble | Essaie jusqu'à trouver la meilleure solution |
| **Rôle de l'humain** | Étiqueter les exemples | Donner un nom aux groupes | Fixer l'objectif |
| **Exemple** | Estimer le prix d'une maison | Regrouper des maisons en 3 zones | Dessiner le plan d'un immeuble |

## Quelques algorithmes de Machine Learning

Il existe de nombreux types d'algorithmes, et on peut toujours en inventer de nouveaux. Voici les plus courants, hors Deep Learning :

| Algorithme | En une phrase | Façon d'apprendre |
|---|---|---|
| **Régression linéaire** | Trace la droite qui suit le mieux les données, par exemple le prix selon la surface | Supervisé |
| **Arbre de décision** | Pose une suite de questions pour arriver à une réponse | Supervisé |
| **Forêt aléatoire** | Fait voter beaucoup d'arbres de décision | Supervisé |
| **K-means** (K-moyennes) | Regroupe les données qui se ressemblent | Non supervisé |
| **Q-learning** | Apprend par essais quelle action rapporte le plus | Essai/erreur |

## Les étapes d'un projet d'IA

| Étape | Ce qu'on fait |
|---|---|
| **1. Analyser** | Cadrer le besoin : quoi, pour qui, pourquoi, quel budget, quels risques ? |
| **2. Récupérer** | Rassembler les données |
| **3. Nettoyer** | Traiter les données manquantes ou aberrantes |
| **4. Explorer** | Comprendre les données, souvent avec des graphiques |
| **5. Modéliser** | Construire le modèle avec le Machine Learning |
| **6. Évaluer** | Vérifier qu'il est fiable et pertinent |
| **7. Mettre en production** | Le rendre disponible pour les utilisateurs |
| **8. Maintenir** | Surveiller qu'il reste bon dans la durée |

**Qui participe ?** Les experts métier, l'informatique, les spécialistes de l'IA, le juridique et la protection des données.

## Points de vigilance

!!! warning ""
    - **Biais** : si les données contiennent des discriminations, le modèle les apprend. Un outil de tri de CV écartait ainsi plus souvent les femmes.
    - **Boîte noire** : on ne sait pas toujours expliquer un résultat, par exemple un refus de crédit.
    - **Objectif mal défini** : la machine applique la consigne à la lettre. Une IA qui ne devait pas perdre à Tetris a mis le jeu en pause.
    - **Situation nouvelle** : si la réalité change, le modèle peut se tromper. Il faut le surveiller.

## Pour revoir les détails

- [Chapitre 1 : ce qu'est l'intelligence artificielle](../Formation-IA-2026/01-base-ia-ml/01a-objectif-ia-chapitre-1.md)
- [Chapitre 2 : les opportunités et les défis](../Formation-IA-2026/01-base-ia-ml/01b-objectif-ia-chapitre-2.md)
- [Chapitre 3 : au cœur d'un projet d'IA](../Formation-IA-2026/01-base-ia-ml/01c-objectif-ia-chapitre-3.md)
- [Récap – LLM](02-comment-fonctionne-un-llm.md)
- [Glossaire](../glossaire.md)
