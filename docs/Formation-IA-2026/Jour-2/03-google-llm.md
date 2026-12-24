# « LLM : qu'est-ce qu'un grand modèle de langage ? »

!!! abstract "Programme"
    **Google**, cours d'initiation au Machine Learning, en français. Les transformers et le mécanisme d'attention, expliqués pas à pas.

    - [Ouvrir le cours](https://developers.google.com/machine-learning/crash-course/llm/transformers?hl=fr)

!!! info "Glossaire"
    Un mot technique à vérifier ? [Glossaire du Machine Learning de Google](https://developers.google.com/machine-learning/glossary?hl=fr)

!!! success "À retenir"
    - **LLM** : grand modèle de langage. Il prédit le prochain **jeton** (*token*), encore et encore.
    - **Transformer** : l'architecture la plus utilisée pour créer des LLM.
    - **Auto-attention** : pour comprendre un mot, le modèle regarde quels autres mots de la phrase comptent le plus.
    - **Paramètres** : les réglages internes du modèle, ajustés pendant l'entraînement.
    - **Limites** : hallucinations, biais, forte consommation de calcul et d'électricité.

## Qu'est-ce qu'un LLM ?

Un **LLM** (*Large Language Model*, grand modèle de langage) prédit un **jeton** ou une suite de jetons. Un jeton est un mot ou un morceau de mot.

Il fait de meilleures prédictions que les techniques plus anciennes (N-grammes, réseaux de neurones récurrents), pour deux raisons :

- il a **beaucoup plus de paramètres** ;
- il prend en compte **beaucoup plus de contexte**.

??? question "C'est quoi un N-gramme ?"
    C'est une suite de **N mots** qui se suivent. Avec N = 3 : « je mange une ».

    Un modèle N-gramme compte quels mots viennent le plus souvent après cette suite, puis propose le plus fréquent, un peu comme les anciennes suggestions de clavier de téléphone. **Sa limite** : il ne voit que les derniers mots et oublie tout le début de la phrase.

    Un **réseau de neurones récurrent** lit le texte mot après mot en gardant une petite mémoire. Il fait mieux, mais il oublie aussi quand le texte est long.

??? question "C'est quoi un paramètre ?"
    C'est un **réglage interne** du modèle, sous forme de nombre. Imagine une table de mixage avec des milliards de boutons : pendant l'entraînement, le modèle tourne chaque bouton petit à petit, jusqu'à faire de bonnes prédictions.

    Personne ne règle ces boutons à la main. Une fois l'entraînement fini, ils ne bougent plus.

## Le Transformer

Le **Transformer** est l'architecture de référence pour de nombreuses applications de langage, comme la traduction.

![Une phrase en anglais entre dans le traducteur basé sur un Transformer et ressort en français](../../images/Transformer_LANG.jpg)

Un Transformer complet a deux parties, qui sont chacune un énorme réseau de neurones :

| Partie | Rôle | Exemple de la traduction |
|---|---|---|
| **Encodeur** | Convertit le texte d'entrée en une **représentation intermédiaire** (des nombres qui résument le sens) | Lit la phrase en anglais |
| **Décodeur** | Convertit cette représentation en texte utile | Écrit la phrase en français |

![L'encodeur transforme le texte en représentation intermédiaire, puis le décodeur produit la traduction](../../images/LLM_LANGENCODDECO.jpg)

!!! note "Et ChatGPT ?"
    Tous les modèles n'utilisent pas les deux parties. Les modèles GPT n'ont qu'un **décodeur**, car leur travail est de générer du texte.

## L'auto-attention

Pour chaque jeton, le modèle se demande : **à quel point chacun des autres jetons aide-t-il à comprendre celui-ci ?**

« Auto » veut dire que le modèle compare les jetons d'un **même texte** entre eux.

![Auto-attention : le pronom it est surtout relié au mot animal](../../images/LLM_Auto-attention.jpg)

| Phrase | « it » désigne… |
|---|---|
| The animal didn't cross the street because it was too **tired** (fatigué) | **animal** |
| The animal didn't cross the street because it was too **wide** (large) | **street** (la rue) |

Un seul mot change, et le modèle relie « it » à un autre mot.

### Dans un sens ou dans les deux

| | Bidirectionnelle | Unidirectionnelle |
|---|---|---|
| **Ce qu'elle regarde** | Les mots avant **et** après | Seulement les mots d'un côté (avant) |
| **Utile pour** | Comprendre un texte entier | Générer un texte jeton par jeton |
| **Utilisée par** | L'encodeur | Le décodeur |

C'est logique : quand on écrit une phrase, la suite n'existe pas encore, donc on ne peut pas la regarder.

### Plusieurs têtes, plusieurs couches

- **Multi-tête** : dans une même couche, plusieurs « têtes » analysent la phrase en même temps. Comme elles partent de réglages aléatoires différents, chacune peut apprendre autre chose : l'une à quoi renvoie « il », une autre la grammaire.
- **Multicouche** : les couches sont empilées, et le résultat de l'une devient l'entrée de la suivante. Les premières captent plutôt la syntaxe, les plus profondes des notions plus fines, comme le sentiment ou le thème.

??? question "Comment les têtes sont-elles réunies ?"
    Imagine plusieurs collègues qui relisent la même phrase. L'un regarde la grammaire, un autre les pronoms, un troisième le ton. Chacun rend son avis, puis on **combine** tous les avis en un seul, en donnant plus de poids aux plus utiles.

    C'est ce que veut dire « opération mathématique sur la sortie des têtes » : un calcul (par exemple une **moyenne pondérée**) qui réunit les résultats en un seul. Ce résultat passe ensuite à la couche suivante.

## L'entraînement d'un LLM

1. **Rassembler** une quantité énorme de textes, généralement filtrés.
2. **Masquer** certains jetons : « Les oranges sont traditionnellement ___ à la main. »
3. **Deviner** : le modèle propose un mot, par exemple « cueillies » ou « récoltées ».
4. **Corriger** : on mesure l'erreur (la **perte**), et le modèle ajuste ses paramètres pour la réduire. Ce mécanisme s'appelle la **rétropropagation**.
5. **Recommencer** un très grand nombre de fois. Le modèle finit par repérer les structures de la langue.

C'est une forme d'apprentissage **non supervisé** : la réponse est déjà dans le texte.

**Étape facultative, l'*instruction tuning*** : un entraînement supplémentaire qui apprend au modèle à mieux suivre des consignes.

!!! note "Masquer n'importe quel mot ou le prochain ?"
    Google montre des mots masqués au milieu de la phrase. Les modèles GPT s'entraînent plutôt à deviner **le mot suivant**. Le principe est le même.

## Comment un LLM génère du texte

Un LLM est une sorte de **saisie automatique** très puissante, capable de compléter des milliers de jetons. Pour chaque jeton, il calcule une probabilité pour chaque suite possible, puis en choisit une.

## La taille des modèles

Les plus grands modèles ont des centaines de milliards, voire des milliers de milliards de paramètres. Un modèle plus petit consomme moins de ressources pour répondre.

## Avantages et problèmes

**Avantages**

- Il génère un texte clair et facile à comprendre.
- Il fait des prédictions sur les tâches pour lesquelles il a été entraîné. Pour les autres tâches, les chercheurs ne sont pas tous d'accord.

**Problèmes**

| À l'entraînement | À l'utilisation |
|---|---|
| Rassembler un énorme ensemble de textes | **Hallucinations** : des réponses fausses présentées avec assurance |
| Des mois de travail, beaucoup de calcul et d'électricité | Beaucoup de calcul et d'électricité aussi |
| Résoudre des problèmes de **parallélisme** | **Biais** : le modèle peut reproduire les préjugés présents dans ses données |

??? question "C'est quoi le parallélisme ?"
    C'est **répartir un travail entre plusieurs machines qui travaillent en même temps**. Un LLM est trop gros pour un seul ordinateur : on utilise des milliers de processeurs.

    La difficulté est de bien les coordonner. C'est comme une grande cuisine : dix cuisiniers vont plus vite qu'un seul, à condition de se partager les tâches et de ne pas s'attendre.

Source : [cours d'initiation au Machine Learning de Google](https://developers.google.com/machine-learning/crash-course/llm/transformers?hl=fr). Les images en sont tirées.
