# Récap – Base de l'IA et du Machine Learning

## Les termes à connaître

| Terme | Définition |
|---|---|
| **Intelligence artificielle (IA)** | Toute technologie informatique algorithmique qui permet de résoudre des problèmes complexes qu'on aurait crus réservés à l'intelligence humaine, en simulant des capacités comme la perception et le raisonnement. |
| **Algorithme** | Suite d'instructions, exécutées étape par étape, qui permet de résoudre un problème et d'aboutir à un résultat. |
| **Modèle** | Représentation mathématique d'un problème donné. C'est le résultat de l'apprentissage. |
| **Big Data** | Ensemble des données massives que nous produisons chaque jour avec nos ordinateurs et nos smartphones (e-mails, photos, vidéos regardées et à quelle heure…). |
| **Data Science** | Discipline scientifique et transversale qui analyse les données collectées, notamment celles du Big Data. |
| **Machine Learning** (apprentissage automatique) | Branche de l'IA où le programme **apprend à partir de données**, au lieu de suivre des règles écrites à la main. Il construit ainsi un modèle, qu'il utilise ensuite sur de nouveaux cas. |
| **Apprentissage supervisé** | On donne des exemples **avec** la bonne réponse. L'algorithme apprend à la retrouver. |
| **Apprentissage non supervisé** | On donne des exemples **sans** la réponse. L'algorithme forme des groupes qui se ressemblent, puis l'humain les nomme. |
| **Apprentissage par essai/erreur** (par renforcement) | L'algorithme tâtonne et s'améliore selon ses résultats, jusqu'à trouver la meilleure solution. |
| **Deep Learning** (apprentissage profond) | Branche du Machine Learning qui utilise des **réseaux de neurones artificiels** : de nombreuses couches de petits calculs reliées entre elles. Leur architecture s'inspire du cerveau. |
| **Réseau de neurones convolutifs (CNN)** | Réseau de neurones surtout utilisé pour les images. Il ne traite pas l'image en un bloc : il la parcourt petit carré par petit carré avec une fenêtre de filtre. Chaque déplacement s'appelle un pas. |
| **IA étroite** | IA très performante sur une tâche précise, mais incapable d'en faire d'autres. |
| **IA générative** | IA qui **crée du contenu nouveau** (texte, image, son, vidéo) à partir d'une demande. Exemple : ChatGPT rédige une réponse à un message. |
| **RLHF** (apprentissage par renforcement à partir de retours humains) | Après l'entraînement, des humains indiquent quelles réponses ils préfèrent, et le modèle s'ajuste. |

## Le schéma d'ensemble

![Schéma : le Deep Learning est dans le Machine Learning, lui-même dans l'IA ; la Data Science les recoupe ; le Machine Learning a trois façons d'apprendre, dont l'essai/erreur, utilisé par le RLHF](../schemas/bases-ia.drawio.svg)

## Quelques algorithmes de Machine Learning

Il existe de nombreux types d'algorithmes, et on peut toujours en inventer de nouveaux. Voici les plus courants, hors Deep Learning :

| Algorithme | En une phrase | Façon d'apprendre |
|---|---|---|
| **Régression linéaire** | Trace la droite qui suit le mieux les données, par exemple le prix selon la surface | Supervisé |
| **Arbre de décision** | Pose une suite de questions pour arriver à une réponse | Supervisé |
| **Forêt aléatoire** | Fait voter beaucoup d'arbres de décision | Supervisé |
| **K-means** (K-moyennes) | Regroupe les données qui se ressemblent | Non supervisé |
| **Q-learning** | Apprend par essais quelle action rapporte le plus | Essai/erreur |
