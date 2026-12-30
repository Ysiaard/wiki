---
hide:
  - toc
  - navigation
---

# Exercice pratique

<div class="cartes objectifs" markdown>

- 🎯 **Objectif**

    Construire un assistant qui répond à partir d'un manuel, puis le tester pour voir quand il a raison et quand il se trompe.

</div>

<div class="raccourcis" markdown>

[📓 SAV – NotebookLM](https://notebook.google.com/notebook/efd10b9f-6e3c-4c33-8f7c-750c03cffca5)
[⚙️ SAV – n8n Workflow](https://ysiaard.app.n8n.cloud/workflow/TT4TfmTDhCmcCiA8)

</div>

## Mon workflow dans n8n, bloc par bloc

<div class="image-tableaux" markdown>

<div class="image-tableaux__image" markdown>

[![Mon workflow n8n avec des numéros : en haut, la partie A prépare le manuel (blocs 1 à 5) ; en bas, la partie B répond à ma question (blocs 6 à 10)](../../schemas/EXERCICE_CAPTURE_N8N.drawio.svg)](../../schemas/EXERCICE_CAPTURE_N8N.drawio.svg)

</div>

<div class="image-tableaux__textes" markdown>

<div class="partie-a" markdown>

| A. Préparer le manuel |
|---|
| <span class="numero numero--a">1</span> **⚡ On form submission**<br>Le déclencheur : un formulaire où j'envoie mon manuel.<br><span class="reglage">Mon réglage : un champ « manuel », de type fichier.</span> |
| <span class="numero numero--a">2</span> **Default Data Loader**<br>Il ouvre le fichier et lit le texte.<br><span class="reglage">Mon réglage : « Binary », pour dire que c'est un fichier.</span> |
| <span class="numero numero--a">3</span> **Recursive Character Text Splitter**<br>Les ciseaux : il coupe le texte en morceaux.<br><span class="reglage">Mon réglage : 300 caractères au maximum, et jusqu'à 50 en commun, pour ne pas couper une idée.</span> |
| <span class="numero numero--a">4</span> **Embeddings OpenAI**<br>Il transforme chaque morceau en liste de nombres, qui représente son sens.<br><span class="reglage">Mon réglage : le modèle « text-embedding-3-small ».</span> |
| <span class="numero numero--a">5</span> **Simple Vector Store**<br>La base vectorielle : elle range les morceaux avec leurs nombres.<br><span class="reglage">Mon réglage : « Insert Documents » pour ranger, et « Clear Store » pour vider la base à chaque envoi.</span> |

</div>

<div class="partie-b" markdown>

| B. Répondre à ma question |
|---|
| <span class="numero numero--b">6</span> **⚡ When chat message received**<br>Le déclencheur : le chat où j'écris ma question. |
| <span class="numero numero--b">7</span> **AI Agent**<br>Le chef d'orchestre : il reçoit ma question, fait chercher la réponse, puis me répond.<br><span class="reglage">Mon réglage : une consigne, qui dit de chercher dans « manuels » et de ne rien inventer.</span> |
| <span class="numero numero--b">8</span> **OpenAI Chat Model**<br>Le cerveau (le LLM) : il choisit les mots à chercher, puis rédige la réponse.<br><span class="reglage">Mon réglage : le modèle proposé par n8n.</span> |
| <span class="numero numero--b">9</span> **manuels**<br>L'outil de l'agent : il cherche dans la base les morceaux les plus proches de ma question.<br><span class="reglage">Mon réglage : une description, pour que l'agent sache quand l'utiliser, et « Limit », le nombre de morceaux reçus.</span> |
| <span class="numero numero--b">10</span> **Embeddings OpenAI**<br>Il transforme aussi la recherche en nombres, pour la comparer aux morceaux.<br><span class="reglage">Mon réglage : le même modèle que le n° 4, sinon les nombres ne sont pas comparables.</span> |

</div>

**Memory** est vide : l'agent ne se souvient pas de mes questions d'avant.

</div>

</div>

## Ce que j'ai vu en vrai

Voici le chemin complet d'une question, dans les « Logs » de n8n (le journal de ce que fait le workflow).

[![Capture de n8n avec des numéros de 1 à 7 : ma question, les étapes de l'agent, les morceaux trouvés dans le manuel et la réponse](../../schemas/EXERCICE_CAPTURE_TEST.drawio.svg)](../../schemas/EXERCICE_CAPTURE_TEST.drawio.svg)

<div class="partie-c" markdown>

| Étape | Ce qui se passe | Dans mon exemple |
|---|---|---|
| <span class="numero numero--c">1</span> **Ma question** | J'écris dans le chat, avec mes mots | « Ma Brumelle fait un bruit bizarre, je fais quoi ? » |
| <span class="numero numero--c">2</span> **OpenAI Chat Model** | Le LLM lit ma question et décide de chercher dans le manuel | Il choisit lui-même les mots à chercher |
| <span class="numero numero--c">3</span> **manuels** | L'outil reçoit la recherche (Input) | « Brumelle bruit bizarre anormal que faire dépannage » |
| <span class="numero numero--c">4</span> **Embeddings OpenAI** | La recherche est transformée en nombres, puis comparée aux morceaux du manuel | Le mot « bruit » n'est pas dans le manuel, mais « vibrations sonores » a un sens proche |
| <span class="numero numero--c">5</span> **Les morceaux trouvés** | La base renvoie les plus proches (Output) | Le chapitre 6 « Dépannage » en premier, puis le chapitre 7 « Garantie », qui ne sert pas ici |
| <span class="numero numero--c">6</span> **OpenAI Chat Model** | Le LLM revient une 2e fois : il lit les morceaux et rédige | Il garde le dépannage et laisse la garantie de côté |
| <span class="numero numero--c">7</span> **La réponse** | Elle s'affiche dans le chat | « Posez la Brumelle bien à plat et vérifiez que l'hélice est bien fixée » |

</div>

<span class="numero numero--a" aria-hidden="true">i</span> En tout : environ 4 secondes et 668 tokens.

## Mes tests

| Test | Résultat | Ce que j'en retiens |
|---|---|---|
| Question sans manuel chargé | « Je ne trouve pas » | C'est bien : sans document, il le dit, au lieu de donner une réponse peut-être fausse et sans source |
| « Bruit bizarre », mot absent du manuel | Le bon chapitre arrive en premier | La recherche compare le sens, pas les mots : grâce aux embeddings, « bruit bizarre » est proche de « vibrations sonores » |
| Compatible avec Alexa ? Pas dans le manuel | « Je ne trouve pas » | La base renvoie toujours les morceaux les plus proches, même s'ils ne répondent pas. C'est ma consigne « n'invente rien » qui évite une réponse inventée |
| Autonomie, avec 2 morceaux reçus | Bonne réponse, tirée du 2e morceau | Le morceau le plus proche n'est pas toujours celui qui contient la réponse. Il vaut mieux en recevoir plusieurs |
| Même question, avec 1 seul morceau | « Je ne trouve pas » | L'information existait : c'est le réglage qui l'a cachée |
