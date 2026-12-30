# IA en banque : cadre légal et risques

!!! abstract "Programme"
    Le cadre réglementaire applicable à une banque. Pour la protection des données (nLPD) : faire le point avec le service juridique ou le délégué à la protection des données sur les règles internes de la banque.

    - [Communication FINMA 08/2024 « Gouvernance et gestion des risques en lien avec l'utilisation de l'intelligence artificielle »](https://www.finma.ch/fr/news/2024/12/20241218-mm-finma-am-08-24/)
    - [Dossier FINMA sur l'intelligence artificielle](https://www.finma.ch/fr/documentation/dossier/dossier-fintech/kuenstliche-intelligenz/)
    - [Règlement européen sur l'IA (AI Act) : point d'information de la Commission européenne](https://ai-act-service-desk.ec.europa.eu/fr)

!!! success "À retenir"
    - Fin 2026, la Suisse n'a **pas encore de loi générale sur l'IA** ([OFCOM](https://www.bakom.admin.ch/fr/intelligence-artificielle)). Mais les règles existantes s'appliquent : FINMA, protection des données, secret bancaire.
    - Même avec un fournisseur, **la banque reste responsable** ([FINMA 2018/3, Cm 23](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2018-03-01012021_de.pdf?sc_lang=fr) et [FINMA, décembre 2026](https://report.finma.ch/fr/monitorage-des-risques/2026/thematique-speciale-nouvelle-generation-de-systemes-dia)).
    - Le risque dépend de l'usage : importance de l'IA, autonomie, effet sur les clients ([FINMA 08/2024, notes 2, 5 et 7](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/4dokumentation/finma-aufsichtsmitteilungen/20241218-finma-aufsichtsmitteilung-08-2024.pdf?sc_lang=fr)).
    - Pour un projet concret : [Projet IA : risques, questions et architecture](02-projet-ia-risques-questions.md).

## Qui dit quoi ?

| Texte | C'est quoi ? | En bref |
|---|---|---|
| [**FINMA 08/2024**](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/4dokumentation/finma-aufsichtsmitteilungen/20241218-finma-aufsichtsmitteilung-08-2024.pdf?sc_lang=fr) (IA) | Communication | Ce que la FINMA a observé et contrôlé : connaître ses IA, classer leurs risques, les tester et les surveiller |
| [**FINMA, monitorage 2026**](https://report.finma.ch/fr/monitorage-des-risques/2026/thematique-speciale-nouvelle-generation-de-systemes-dia) (agents IA) | Rapport | Risques des agents IA et attentes de la FINMA |
| [**FINMA 2018/3**](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2018-03-01012021_de.pdf?sc_lang=fr) (*outsourcing*) | Circulaire | Encadrer les fournisseurs qui remplissent une fonction essentielle |
| [**FINMA 2023/1**](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2023-01-20221207.pdf?sc_lang=fr) (risques opérationnels) | Circulaire | Protéger les données critiques et limiter les accès (Cm 71 à 82) |
| [**nLPD**](https://www.fedlex.admin.ch/eli/cc/2022/491/fr) | Loi suisse | Protéger les données personnelles |
| [**Secret bancaire**, art. 47 LB](https://www.fedlex.admin.ch/eli/cc/51/117_121_129/fr) | Loi suisse | Ne pas révéler les données des clients. Une violation est punie, même par négligence. |
| [**AI Act**](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=OJ:L_202401689) | Loi européenne | Règles selon le niveau de risque de l'IA |

*« Cm » veut dire « chiffre marginal » : c'est le numéro du paragraphe dans la circulaire.*

## FINMA : les risques

| Risque | Ce qui peut arriver |
|---|---|
| **Modèle** | Réponse fausse, instable, biaisée ou impossible à expliquer |
| **Données** | Données fausses, incomplètes, périmées, mal protégées ou indisponibles |
| **Informatique et cyber** | Panne, attaque, fuite |
| **Fournisseurs** | Dépendance à quelques grandes entreprises |
| **Juridique et réputation** | Règle non respectée, perte de confiance, responsable introuvable |

La FINMA a constaté que les établissements pensent d'abord à la protection des données, et **moins aux risques du modèle** lui-même ([08/2024, ch. 2.1](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/4dokumentation/finma-aufsichtsmitteilungen/20241218-finma-aufsichtsmitteilung-08-2024.pdf?sc_lang=fr)).

## FINMA : le point sur les agents IA (décembre 2026)

La FINMA y consacre un chapitre de son [monitorage des risques 2026](https://report.finma.ch/fr/monitorage-des-risques/2026/thematique-speciale-nouvelle-generation-de-systemes-dia) :

- **Plus de risques** : un agent est plus autonome et accède directement à des données et à des outils. Une panne ou un abus peut donc avoir plus de conséquences.
- **Avant et pendant** : évaluer les risques avant la mise en service, puis surveiller pendant toute la durée d'utilisation.
- **Savoir arrêter** : pouvoir isoler l'IA rapidement ou la mettre hors service en cas d'incident.
- **Fournisseurs** : fixer des exigences de sécurité et prévoir une stratégie de sortie.
- **Consignes cachées** (*prompt injection*) : une page web ou un e-mail lu par l'IA peut contenir un ordre caché.
- **Responsabilité** : elle reste toujours à l'établissement.

## FINMA 08/2024 : le résumé

Le document de 2024 décrit 7 points que la FINMA a examinés. Ce n'est pas une loi, mais ils font une bonne liste de contrôle.

| Point | En clair |
|---|---|
| **1. Gouvernance** | Qui est responsable de quoi ? |
| **2. Inventaire et classement** | Avoir la liste de toutes les IA, avec leur niveau de risque |
| **3. Qualité des données** | Des données justes, complètes et à jour. C'est souvent plus important que le choix du modèle. |
| **4. Tests et surveillance** | Fixer les critères de réussite avant, puis contrôler régulièrement |
| **5. Documentation** | But, données, modèle, tests, limites, solution de repli |
| **6. Explicabilité** | Pouvoir expliquer un résultat au client, à l'audit ou à la FINMA |
| **7. Vérification indépendante** | Ceux qui contrôlent ne sont pas ceux qui ont développé |

!!! info "L'IA n'est pas toujours à haut risque"
    Tout dépend de l'usage. Résumer un texte public et décider d'un crédit ne demandent pas les mêmes contrôles.

## Dossier FINMA : les 4 attentes

Ces 4 domaines viennent du [schéma de la FINMA](https://www.finma.ch/fr/documentation/dossier/dossier-fintech/kuenstliche-intelligenz/). Les questions sont mes mots.

| Attente | Question à se poser |
|---|---|
| **Gouvernance et responsabilité** | Qui répond des résultats de l'IA ? |
| **Robustesse et fiabilité** | Les résultats sont-ils justes et stables ? |
| **Transparence et explicabilité** | Peut-on comprendre et expliquer le résultat ? |
| **Égalité de traitement** | L'IA désavantage-t-elle certaines personnes sans raison ? |

Au centre de son schéma, la FINMA relie **données ↔ modèle ↔ utilisateur**. La gouvernance entoure le tout, avec la communication. Il faut donc contrôler toute la chaîne, pas seulement le modèle.

## AI Act : j'en retiens quoi ?

C'est la loi **européenne** sur l'IA. Elle classe les IA par niveau de risque ([Commission européenne](https://digital-strategy.ec.europa.eu/fr/policies/regulatory-framework-ai)) :

| Niveau | Exemple | Conséquence |
|---|---|---|
| **Interdit** | Manipuler les gens de façon dangereuse | Interdit |
| **Haut risque** | Évaluer la solvabilité d'une personne pour un crédit | Obligations fortes : gestion des risques, documentation, contrôle humain |
| **Transparence** | Chatbot, certains contenus créés par IA | Dire que c'est une IA |
| **Risque faible** | Filtre anti-spam | Pas de règle propre à ce niveau |

**Est-ce que ça concerne une banque suisse ?** Pas automatiquement. Mais ça peut, par exemple si le résultat de l'IA est **utilisé dans l'UE** ([art. 2](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=OJ:L_202401689)). C'est au service juridique de le dire.

**Les dates** : la loi s'applique par étapes. Les règles de transparence sont en place depuis août 2026. Celles du haut risque, comme la solvabilité d'une personne, ont été repoussées au **2 décembre 2027** ([règlement 2026/1744](https://eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=OJ:L_202601744)).

**Et en Suisse ?** Une loi fédérale est en préparation. La consultation est prévue pour le **printemps 2027** ([OFCOM, octobre 2026](https://www.bakom.admin.ch/fr/intelligence-artificielle)).

## nLPD : l'essentiel pour l'IA

Les articles sont dans la [loi sur la protection des données](https://www.fedlex.admin.ch/eli/cc/2022/491/fr).

| Règle | En clair |
|---|---|
| **Informer** (art. 19) | Dire aux personnes quelles données on collecte et pourquoi |
| **Décision automatisée** (art. 21) | Si une machine décide seule d'une chose importante, la personne doit en être informée. Elle peut demander qu'un humain revoie la décision. Il existe des exceptions. |
| **Analyse d'impact** (art. 22) | À faire **avant** le traitement si le risque peut être élevé pour les personnes. Il existe des exceptions. |
| **Sous-traitance** (art. 9) | Un contrat, un fournisseur capable de garantir la sécurité, et notre accord avant qu'il sous-traite. Interdit si une obligation de secret l'empêche. |
| **Étranger** (art. 16) | Vérifier que le pays protège assez les données, ou ajouter des garanties |

## Sources

- [Communication FINMA 08/2024 (PDF)](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/4dokumentation/finma-aufsichtsmitteilungen/20241218-finma-aufsichtsmitteilung-08-2024.pdf?sc_lang=fr)
- [Loi sur la protection des données (Fedlex)](https://www.fedlex.admin.ch/eli/cc/2022/491/fr)
- [Report des dates de l'AI Act : règlement (UE) 2026/1744](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ%3AL_202601744)

*Notes personnelles de formation, vérifiées dans les textes officiels le 30 décembre 2026. Ce n'est pas un avis juridique.*
