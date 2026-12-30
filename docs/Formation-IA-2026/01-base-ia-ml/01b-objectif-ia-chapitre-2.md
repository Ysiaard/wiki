# Objectif IA – Chapitre 2

!!! abstract "Programme"
    **Chapitre 2 : Identifiez les opportunités et les défis de l'intelligence artificielle**

    - [Ouvrir le cours](https://openclassrooms.com/fr/courses/6417031-objectif-ia-initiez-vous-a-lintelligence-artificielle)
    - [Tous les chapitres](01-objectif-ia.md)
    - [Chapitre précédent](01a-objectif-ia-chapitre-1.md) · [Chapitre suivant](01c-objectif-ia-chapitre-3.md)

!!! success "À retenir"
    - **Opportunités** : l'IA aide déjà dans la santé, l'éducation, l'humanitaire et l'écologie.
    - **Usages malveillants** : deepfakes, phishing automatisé, usurpation de voix, cyberattaques. Le bon réflexe est de vérifier et de croiser les sources.
    - **Sûreté** : trois grands problèmes, à savoir la robustesse, l'explicabilité et le choix des bons objectifs.
    - **Responsabilité** : attention aux données personnelles, aux biais et à l'impact écologique. La recherche ne suffit pas, il faut aussi une gouvernance.
    - **Travail** : l'IA automatise surtout des tâches. Des métiers disparaissent, d'autres se créent.

## Les opportunités

### Santé

| Objectif | Exemple | Ce qui fait la force du projet |
|---|---|---|
| **Détecter plus tôt** | Un algorithme repère un risque de cancer du sein jusqu'à 4 ans à l'avance | Entraînement sur 90 000 images de 60 000 patientes |
| **Aider à décider** | Le projet européen DESIREE conseille le médecin, qui garde la décision | Des milliers de cas observés, enrichis en permanence pour personnaliser le traitement |
| **Faciliter l'accès aux soins** | Banlieues Santé : idée d'une application qui traduit en temps réel les échanges entre patients et soignants | Traduit les langues et dialectes, et comprend les concepts médicaux |

### Éducation

- **Écriture – Kaligo** : l'élève écrit au stylet sur une tablette. L'IA analyse le sens, la forme, l'ordre et la vitesse du tracé, et le corrige en temps réel.
- **Lecture – Lalilo** : l'IA repère les difficultés de chaque élève et lui propose des exercices adaptés.

### Humanitaire et écologie

- **Prévenir les famines – Famine Action Mechanism** : premier mécanisme mondial destiné à anticiper les famines pour réagir plus vite. Il croise images satellites, conflits en cours, météo, prix des denrées et production agricole.
- **Réduire les émissions des bâtiments** : −18 % dans les bureaux et −14 % dans les commerces, selon le cours.

## Les usages malveillants

| Menace | Comment l'IA est utilisée |
|---|---|
| **Fausses informations** | Les *deepfakes*, basés sur le Deep Learning, permettent une désinformation massive |
| **Attaques en ligne** | Détection de vulnérabilités, phishing automatisé |
| **Usurpation d'identité** | *Deep voice* : imiter la voix d'une personne à partir de quelques échantillons |
| **Cyberattaque de bout en bout** | L'IA intervient à chaque étape : repérer la cible, s'introduire, obtenir plus de droits, voler des données discrètement |

## La sûreté de l'IA

Les modèles de Machine Learning sont très performants, mais de plus en plus autonomes et difficiles à prévoir. Trois grands problèmes se posent.

### 1. Le manque de robustesse

Un système **robuste** reste fiable même dans une situation qu'il n'a jamais rencontrée à l'entraînement.

Or l'IA s'appuie sur des **corrélations statistiques**, pas sur une compréhension de la réalité. Si la réalité change, elle peut mal réagir.

!!! example "L'attaque contradictoire (*adversarial attack*)"
    Quelqu'un modifie légèrement les données d'entrée pour tromper l'IA. Avec quelques autocollants sur un stop, une voiture autonome peut lire « cédez le passage ».

### 2. Le manque d'explicabilité

Un système **explicable** permet à un humain de comprendre comment il arrive à son résultat. La plupart des IA actuelles sont des **boîtes noires** : on ne sait pas vraiment ni comment ni pourquoi elles décident.

!!! example "La règle graduée"
    Une IA devait reconnaître les tumeurs malignes. Sur les images d'entraînement, celles-ci étaient plus souvent photographiées avec une règle pour les mesurer. L'IA a donc appris à repérer… la règle.

    **Leçon** : une corrélation n'est pas une cause.

### 3. Des objectifs mal définis

Une machine applique la consigne **à la lettre**, sans en saisir l'intention. Il est très difficile de traduire toutes les nuances d'un objectif humain en langage informatique.

| Consigne donnée | Ce que l'IA a fait |
|---|---|
| Ne pas perdre à Tetris | Mettre le jeu en pause juste avant de perdre |
| Proposer des vidéos que l'utilisateur regardera en entier | Favoriser les vidéos courtes, sensationnelles ou qui confirment ses opinions, pas forcément celles qu'il a envie de voir |

## Une IA responsable et digne de confiance

### Les données personnelles

- **Voir ce que Google a sur moi** : [Google Takeout](https://takeout.google.com/settings/takeout) permet de télécharger ses données.
- **Alternatives plus respectueuses de la vie privée**, citées dans le cours : Qwant, Firefox, Framasoft.

### Les biais

Un algorithme n'est **jamais neutre** : il peut reproduire les biais de ses données d'apprentissage. Il y a deux causes principales :

- **Les données représentent mal le monde**, par exemple une reconnaissance visuelle entraînée surtout sur des personnes blanches.
- **Les données reflètent un monde injuste** : si elles contiennent des discriminations, l'algorithme les apprend.

!!! example "Le recrutement chez Amazon (2015)"
    Un logiciel de tri des CV écartait plus souvent les femmes. Il avait appris sur les données d'une entreprise composée à 85 % d'hommes. Amazon a abandonné l'outil.

### L'impact écologique

| | Chiffre du cours | Chiffres plus récents |
|---|---|---|
| **Numérique** (part des émissions mondiales) | 3,5 % en 2015 | Entre 1,4 et 3,9 % selon les études, sur des données de 2019 à 2023 [(1)](https://projetcelsius.com/ia/analyses/quelle-part-des-emissions-mondiales-vient-de-l-ia/) |
| **Dont IA** | – | Environ 0,2 % en 2025, peut-être 1,1 % en 2030 [(1)](https://projetcelsius.com/ia/analyses/quelle-part-des-emissions-mondiales-vient-de-l-ia/) |
| **Transport aérien** | 2 % | 2,5 % du CO₂ en 2019 [(2)](https://ourworldindata.org/global-aviation-emissions) |

**Côté électricité** : en 2025, les centres de données ont consommé environ 1,5 % de l'électricité mondiale, dont un tiers pour l'IA. Leur part pourrait atteindre 3 % en 2030 [(3)](https://ourworldindata.org/how-much-energy-do-data-centers-and-artificial-intelligence-use).

!!! warning "Chiffres à comparer avec prudence"
    Les études ne comptent pas toutes la même chose (par exemple avec ou sans les téléviseurs). Aucun total pour 2026 n'a été trouvé en décembre 2026.

    Sources : (1) Projet Celsius, 2026 · (2) Our World in Data, 2024 · (3) Our World in Data, d'après l'Agence internationale de l'énergie, 2026.

### La gouvernance

**Gouvernance de l'IA** : réfléchir à la manière de développer, financer, encadrer et réguler l'IA dans l'intérêt général. Elle encourage, voire oblige, les entreprises à développer une IA sûre.

## L'impact sur le travail

L'IA n'automatise pas seulement des gestes, mais aussi des **capacités cognitives**, comme la perception ou la prise de décision. Son effet exact sur l'emploi reste très difficile à estimer.

- **Des tâches automatisées** : l'IA prend en charge certaines tâches, notamment pénibles, et libère du temps pour les plus importantes.
- **Des métiers qui changent** : elle nous aide à être plus efficaces, plus précis ou plus rapides.
- **Des métiers qui se créent** : Data Scientist, programmation, design, recherche.
- **Un besoin d'adaptation** : la formation tout au long de la vie devient essentielle.
