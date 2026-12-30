---
hide:
  - toc
  - navigation
---

# Projets IA

## Un assistant pour trouver la bonne procédure

**Le besoin** : poser une question dans un chat et recevoir une réponse tirée des procédures et des manuels internes, avec sa source.

[![Architecture du projet, entièrement dans la zone de la banque : les documents sont lus par API, passent par le chunking et un modèle d'embedding local, puis vont dans une base vectorielle ; le LLM local reçoit le prompt, appelle un outil de recherche, reçoit les chunks les plus proches et génère une réponse avec sa source](../../schemas/PROJET_ASSISTANT_PROCEDURES.drawio.svg)](../../schemas/PROJET_ASSISTANT_PROCEDURES.drawio.svg)

## Mes choix

| Choix | Pourquoi |
|---|---|
| **RAG** | Il y a beaucoup de documents, et ils changent |
| **LLM et embedding locaux** | Les données ne sortent pas de la banque. En échange, il faut les installer et les maintenir. |
| **API** | Un programme lit les documents, toujours de la même façon : pas besoin d'IA à cette étape |
| **Agent en lecture seule** | Il choisit où chercher, mais il ne modifie rien |
| **Prompt système** | Il doit répondre seulement avec les documents, et dire quand il ne trouve pas |
| **Source affichée** | Le collaborateur peut vérifier la réponse |
| **Mise à jour de la base** | Une procédure change : on remplace ses morceaux, sans réentraîner le modèle |
