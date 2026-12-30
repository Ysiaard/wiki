# Objectif IA – Chapitre 3

!!! abstract "Programme"
    **Chapitre 3 : Entrez au cœur d'un projet d'intelligence artificielle**

    - [Ouvrir le cours](https://openclassrooms.com/fr/courses/6417031-objectif-ia-initiez-vous-a-lintelligence-artificielle)
    - [Tous les chapitres](01-objectif-ia.md)
    - [Chapitre précédent](01b-objectif-ia-chapitre-2.md)

!!! success "À retenir"
    - **Projet d'IA** : il réunit des spécialistes de l'IA et des non-spécialistes, et suit des étapes précises, de l'analyse à la maintenance.
    - **Modèle** : représentation mathématique d'un problème. On le construit (**apprentissage**), puis on l'utilise (**prédiction**).
    - **Trois façons d'apprendre** : supervisée, non supervisée, par essai/erreur.
    - **Deep Learning** : sous-domaine du Machine Learning, basé sur des réseaux de neurones artificiels.
    - **IA à usage général** : capable de nombreuses tâches, contrairement à l'IA étroite, spécialisée dans une seule.
    - **ChatGPT** prédit le prochain mot probable. Il ne détient pas la vérité.

## Les étapes d'un projet d'IA

![Les étapes d'un projet d'IA : analyse, récupération, nettoyage, exploration, modélisation, évaluation et interprétation, mise en production, maintenance](../../images/EtapesProjetIA.jpg)

### Constituer l'équipe

| Profil | Qui ? |
|---|---|
| **Experts métier** | Des spécialistes du secteur concerné |
| **Profils numériques** | Architecte logiciel, développeurs |
| **Spécialistes de l'IA** | Expert IA, Data Scientists |
| **Gouvernance** | Délégué à la protection des données (DPO), service juridique |

### Cadrer le projet (analyse)

| Sujet | Questions à se poser |
|---|---|
| **Business** | Quoi, pour qui, pourquoi ? Quel budget, quel retour sur investissement (ROI) ? |
| **Objectifs** | Quelles normes, quels objectifs de responsabilité sociétale (RSE), quel modèle économique ? |
| **Impact** | Quels effets éthiques et sociaux, quels risques pour la sécurité des personnes ? |
| **Gouvernance des données** | Quelles données, accessibles par qui, avec quels droits d'utilisation ? |
| **Design de la solution** | Quelle architecture, quel niveau de sécurité ? |
| **Industrialisation** | Comment suivre les résultats, gérer les utilisateurs, communiquer et accompagner le changement ? |

### Travailler les données, puis déployer

1. **Récupérer** le plus de données possible.
2. **Nettoyer** : traiter les données manquantes (par exemple les remplacer par une estimation statistique, l'*imputation*) et repérer les données aberrantes, très différentes des autres.
3. **Explorer** (*Data Mining*) : comprendre les données en leur posant des questions, souvent à l'aide de graphiques (*Data Visualisation*).
4. **Modéliser** : construire un modèle avec le Machine Learning.
5. **Évaluer et interpréter** : tester le modèle pour vérifier qu'il est fiable et pertinent.
6. **Mettre en production et maintenir** : s'assurer que le système tourne et le reste dans la durée.

## Les fondamentaux du Machine Learning

![Le Machine Learning est une sous-discipline de l'IA](../../images/MachineLearning.jpg){ width="350" }

### Qu'est-ce qu'un modèle ?

Un **modèle** est une représentation mathématique d'un problème donné.

!!! example "L'agent immobilier"
    Pour estimer un bien, un agent regarde ses caractéristiques (emplacement, surface, état), puis s'appuie sur les données du marché et son expérience. Avec le temps, il construit son propre modèle d'évaluation.

| | Programme classique | Machine Learning |
|---|---|---|
| **Principe** | L'humain écrit toutes les règles | Le programme apprend à partir des données et construit son modèle |
| **Limite ou force** | Vite limité : l'agent ne connaît que son quartier | Peut couvrir une ville ou un pays entier |

### Les deux phases

1. **Apprentissage** (ou entraînement) : l'algorithme analyse de nombreux exemples et les transforme en modèle.
2. **Prédiction** : le modèle est prêt, on l'utilise sur de nouveaux cas.

### Les trois façons d'apprendre

| | Supervisé | Non supervisé | Essai/erreur (par renforcement) |
|---|---|---|---|
| **Données** | Exemples **avec** étiquette (la bonne réponse) | Exemples **sans** étiquette | Viennent directement de l'environnement |
| **Ce que fait l'algorithme** | Apprend à retrouver l'étiquette | Forme des groupes qui se ressemblent | Tâtonne jusqu'à trouver la meilleure solution |
| **Rôle de l'humain** | Étiqueter les exemples | Donner un nom aux groupes | Fixer les objectifs et les contraintes |
| **Chiens et chats** | « Ceux-ci sont des chiens, ceux-là des chats » | « Fais deux groupes », puis je les nomme | – |
| **Exemple du cours** | Estimer le prix d'une maison | Regrouper des maisons en 3 zones : résidentielle, étudiante, commerciale | Jouer au Go, dessiner le plan d'un immeuble |
| **Une fois entraîné** | Estime le prix d'une nouvelle maison | Rattache une nouvelle zone à celle qui lui ressemble | Ne prédit pas : il réessaye |

**Vocabulaire**

- **Caractéristiques** : les informations de départ (surface, nombre de chambres, balcon…).
- **Étiquette** : la réponse à prédire (le prix).
- **Agent** : dans l'apprentissage par essai/erreur, l'algorithme qui interagit avec son **environnement**. Il est *auto-adaptatif* : il apprend en permanence, parfois avec des millions d'essais.

!!! note "Un expert reste indispensable"
    Il choisit l'algorithme, fournit des données de qualité, règle les paramètres et surveille les dérives.

## Le Deep Learning

![Le Deep Learning est une sous-discipline du Machine Learning, lui-même inclus dans l'IA](../../images/DeepLearning.jpg){ width="350" }

Le **Deep Learning** (apprentissage profond) utilise des **réseaux de neurones artificiels**. Leur architecture s'inspire du cerveau, où les neurones communiquent par des synapses.

**Où le trouve-t-on ?** Voitures autonomes, reconnaissance d'images et de la voix, analyse de texte (comme les avis clients), réseaux sociaux.

### Comment fonctionne un réseau de neurones ?

Exemple : trier des photos en trouvant le prénom de la personne.

![Réseau de neurones simplifié : couche d'entrée, couches intermédiaires, couche de sortie](../../images/Neuronnes.jpg)

| Couche | Rôle |
|---|---|
| **Entrée** | Reçoit la photo : chaque pixel alimente un neurone, soit des millions de neurones |
| **Intermédiaires** | De quelques dizaines à des centaines. Chaque neurone fait un petit calcul, puis une **fonction d'activation** décide s'il s'active (1) ou non (0) |
| **Sortie** | Donne le résultat : le prénom de la personne |

### Comment apprend-il ?

1. On lui montre des photos déjà étiquetées avec le bon prénom. C'est donc ici un apprentissage **supervisé**, mais le Deep Learning peut aussi être non supervisé.
2. Au début, il répond au hasard.
3. À chaque erreur, il ajuste la façon dont ses neurones se transmettent l'information.
4. Photo après photo, il se trompe de moins en moins.

### La convolution

**Le problème** : ce réseau ne reconnaît bien que les portraits parfaitement centrés. Il échoue sur une photo de groupe.

**La solution** : un **réseau de neurones convolutifs** (*CNN*). Au lieu de traiter l'image en un bloc, il la parcourt petit carré par petit carré avec une **fenêtre de filtre**. Chaque déplacement s'appelle un **pas**.

![Principe de convolution : la fenêtre de filtre se déplace pas à pas sur toute l'image](../../images/Convolution.jpg)

### Force et limites

- **Force** : plus il a de données, plus il s'améliore. Certains systèmes s'entraînent sur des dizaines de millions de photos.
- **Limites** : il demande des systèmes très robustes, beaucoup de ressources informatiques et beaucoup d'électricité.

## Les modèles d'IA « à usage général »

Ce sont des IA capables de réaliser un très grand nombre de tâches différentes. On les appelle aussi **modèles fondationnels**, car d'autres acteurs peuvent les réutiliser et les adapter à un domaine précis. Ils sont complexes et coûteux à développer.

### IA étroite ou IA générale ?

| | IA étroite (ANI) | IA générale (AGI) |
|---|---|---|
| **Capacité** | Très performante sur une tâche précise | Ferait de nombreuses tâches aussi bien qu'un humain, voire mieux |
| **Exemple** | L'IA qui a battu le champion du monde d'échecs en 1997 ne savait jouer à rien d'autre | Dialoguer, planifier, programmer, manipuler des objets… |

Les IA deviennent de plus en plus générales. Les experts ne sont pas d'accord sur la possibilité d'égaler l'humain dans tous les domaines, mais il faut anticiper les bouleversements et les dangers possibles.

### L'IA générative

Une **IA générative** est une IA qui **crée du contenu**. ChatGPT en est un exemple : on lui écrit un message, et il répond en rédigeant un texte.

| Type | Ce qu'elle crée | Exemples |
|---|---|---|
| **Texte** (modèles de langage) | Rédige, dialogue, corrige, écrit du code | ChatGPT, Llama (Meta), Gemini (Google, ex-Bard), Ernie (Baidu) |
| **Image** | Photos réalistes ou images artistiques à partir d'une description | DALL-E, Midjourney, Stable Diffusion |
| **Audio** | Voix à partir d'un texte (*text-to-speech*), musique | ElevenLabs |
| **Vidéo** | Vidéos à partir d'une simple instruction | Runway, Synthesia, D-ID |

- **Multimodale** : une IA qui génère plusieurs types de contenu (texte, image, son…).
- **Open source** : le modèle est accessible à tous et peut être copié.
- **Par API** : on utilise le modèle à distance, sans y avoir accès directement.

### Que veut dire GPT ?

| Lettre | Signification |
|---|---|
| **G** – *Generative* | Elle génère du contenu |
| **P** – *Pre-trained* | Elle a été entraînée au préalable sur des millions de livres et de sites web. Ses connaissances s'arrêtent à la date de son dernier entraînement |
| **T** – *Transformer* | L'algorithme de base, inventé par des chercheurs de Google ([« Attention is all you need »](https://arxiv.org/abs/1706.03762)). Il se concentre sur les informations les plus pertinentes et traite beaucoup de calculs en parallèle |

**Comment il répond** : il calcule sans cesse quel est le prochain mot le plus probable. Il est **non déterministe** : la même question peut donner des réponses différentes.

!!! warning "Probable ne veut pas dire vrai"
    ChatGPT peut se tromper avec assurance. Il faut toujours vérifier les informations importantes.

### Le rendre plus sûr

Après l'entraînement, des humains indiquent quelles réponses ils préfèrent, et le modèle s'ajuste. C'est l'**apprentissage par renforcement à partir de retours humains** (*RLHF*).

## Pour aller plus loin

- [Initiez-vous au Machine Learning](https://openclassrooms.com/fr/courses/4011851-initiez-vous-au-machine-learning) (OpenClassrooms)
- [Initiez-vous au Deep Learning](https://openclassrooms.com/fr/courses/5801891-initiez-vous-au-deep-learning) (OpenClassrooms)
