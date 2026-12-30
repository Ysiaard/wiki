# RAG

!!! success "L'essentiel en 5 phrases"
    1. Le **RAG** cherche les bons passages dans des documents, puis les donne au LLM pour qu'il réponde à partir d'eux.
    2. Le LLM **n'est pas réentraîné** : pour mettre à jour les connaissances, on change les documents.
    3. Un **embedding** est une liste de nombres qui représente le sens d'un texte.
    4. La **base vectorielle** compare ces nombres pour trouver les textes au sens le plus proche.
    5. Le RAG **réduit** les erreurs, il ne les supprime pas.

## Comment ça marche ?

![Schéma du RAG : à l'avance, les documents sont découpés, transformés en nombres et stockés ; à chaque question, on cherche les extraits les plus proches, on les ajoute au prompt et le LLM rédige la réponse](../schemas/RECAP_RAG.drawio.svg)

**En bleu, à l'avance** : on découpe les documents, on transforme chaque morceau en embedding et on stocke le tout.

**En orange, à chaque question** :

1. La question est transformée en embedding.
2. On cherche les morceaux les plus proches par le sens.
3. On récupère le **texte** de ces morceaux.
4. Le prompt augmenté (question + extraits + consigne) est envoyé au LLM.
5. Le LLM rédige la réponse, idéalement avec ses sources.

!!! example "Comme un examen à livre ouvert"
    Sans RAG, le LLM répond de mémoire. Avec le RAG, il a la bonne page sous les yeux. Mais si on lui donne la mauvaise page, sa réponse sera mauvaise.

## Chercher par mots-clés ou par le sens ?

| | Par mots-clés | Par le sens (base vectorielle) |
|---|---|---|
| **Compare** | Les mots | Le sens |
| **Je cherche « fruits »** | Trouve les textes qui contiennent « fruits » | Trouve aussi « pommes » et « oranges » |
| **Point fort** | Un nom, un code, une référence exacte | Une question posée avec d'autres mots |
| **Point faible** | Rate l'information si le mot est différent | Peut ramener un passage proche mais inutile |

La **recherche hybride** combine les deux.

## Pourquoi l'utiliser ?

| Limite du LLM seul | Ce que le RAG apporte |
|---|---|
| Il ne connaît pas ce qui s'est passé après son entraînement | Des informations à jour |
| Il ne connaît pas nos documents internes | Des réponses basées sur nos documents |
| Il peut inventer | Moins d'hallucinations |
| On ne sait pas d'où vient la réponse | Des sources à vérifier |

## Quelques cas d'usage

| Usage | Exemple |
|---|---|
| **Support client** | Un chatbot cherche la réponse dans la FAQ |
| **Documents internes** | Je pose une question normale, il cherche dans les documents de l'entreprise |
| **Juridique** | Un outil retrouve et résume des lois et des décisions de justice |
| **Finance** | Un outil croise des données de marché et des avis d'experts dans un rapport |
| **Résumé** | Un assistant prépare des notes de réunion |

## Prompt, RAG ou fine-tuning ?

| | Simple prompt | RAG | Fine-tuning |
|---|---|---|---|
| **En bref** | Je donne une bonne consigne | Je donne accès à des documents | Je réentraîne le modèle |
| **Quand ?** | Tâche ponctuelle, peu de texte | Beaucoup de documents, qui changent | Style, format ou tâche très répétitive |
| **Effort** | Faible | Moyen | Élevé |

**La règle** : commencer par le plus simple, et n'aller plus loin que si ça ne suffit pas.

## Et avec un agent ?

Le RAG **trouve** des informations, l'agent **agit**. Les deux se complètent : un agent peut utiliser le RAG comme un outil, pour chercher dans les documents avant de faire quelque chose.

## Points de vigilance

!!! warning ""
    - **Soigner les documents** : s'ils sont faux ou périmés, la réponse le sera aussi.
    - **Vérifier les sources** citées avant d'utiliser une réponse.
    - **Respecter les droits d'accès** : chacun ne doit retrouver que ce qu'il a le droit de voir.
    - **Protéger la base vectorielle** comme les documents : on peut parfois retrouver des informations à partir des embeddings.

## Pour revoir les détails

- [RAG selon Google Cloud](../Formation-IA-2026/03-rag/01-rag-google-cloud.md)
- [RAG selon Microsoft Azure](../Formation-IA-2026/03-rag/02-rag-microsoft-azure.md)
- [Bases de données vectorielles (IBM)](../Formation-IA-2026/03-rag/03-bases-vectorielles-ibm.md)
- [Exercice pratique avec NotebookLM](https://notebooklm.google.com)
- [Récap – LLM](02-comment-fonctionne-un-llm.md)
- [Récap – Agents IA](04-agents-ia.md)
- [Mon exercice pratique](../Formation-IA-2026/06-exercice-pratique/index.md)
