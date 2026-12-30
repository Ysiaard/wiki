# Projet IA : risques, questions et architecture

!!! abstract "À quoi sert cette page ?"
    À préparer un projet d'**agent IA avec un fournisseur** : quels risques noter, quelles questions poser, et où passent les données. Les règles sont expliquées dans [IA en banque : cadre légal et risques](01-cadre-legal-risques.md).

!!! success "Les 5 réflexes"
    1. **Le besoin d'abord** : quel problème veut-on résoudre ?
    2. **Les données** : lesquelles, et où vont-elles ?
    3. **Les droits** : que peut faire l'agent, et que ne peut-il pas faire ?
    4. **L'humain** : qui valide, et qui est responsable ?
    5. **La sortie** : que fait-on si ça ne marche plus ?

!!! info "Règle officielle ou conseil ?"
    Quand une règle officielle existe, le lien est indiqué. Le reste (exemples, étapes, conseils) est une **aide personnelle**.

## Au quotidien, je fais attention à quoi ?

- Utiliser **seulement les outils autorisés** par la banque.
- **Ne jamais mettre** de données de clients ou d'informations internes dans un outil non autorisé.
- **Vérifier** chaque réponse avant de l'utiliser.
- En cas de doute, **demander avant** : sécurité, juridique ou protection des données.

## Les risques à mettre dans mon projet

| Risque | Exemple | Ce que je prévois |
|---|---|---|
| **Fuite de données** | Des données de clients partent chez le fournisseur | Envoyer le minimum, masquer, chiffrer |
| **Réponse fausse** | L'agent invente une règle | Sources affichées, tests, relecture humaine |
| **Mauvaise action** | Il modifie le mauvais dossier | Droits limités, validation, retour en arrière |
| **Trop de droits** | Il montre un document que l'utilisateur ne doit pas voir | Mêmes droits que l'utilisateur, pas plus |
| **Attaque** | Un e-mail piégé contient une consigne cachée (*prompt injection*) | Traiter ces textes comme non fiables, limiter les actions |
| **Biais** | Certains clients sont désavantagés | Tester sur des profils variés |
| **Décision inexplicable** | On ne sait pas justifier un refus | L'humain décide, on garde la trace |
| **Dépendance** | Le fournisseur augmente ses prix ou s'arrête | Plan de sortie, données récupérables |
| **Changement de modèle** | Une mise à jour change les réponses | Être prévenu, refaire les tests |
| **Coût** | La facture augmente avec l'usage | Limites et suivi |
| **Mauvaise utilisation** | On fait confiance sans vérifier | Formation, consignes claires |

## Les questions à me poser

### En interne, avant de commencer

- [ ] Quel est le problème ? A-t-on **vraiment besoin** d'un agent, ou une solution plus simple suffit-elle ?
- [ ] Quelles **données** sont utilisées : publiques, internes, personnelles, données de clients ?
- [ ] L'agent peut-il seulement **lire**, ou aussi **modifier** ?
- [ ] Que se passe-t-il s'il **se trompe** ? Qui est touché ?
- [ ] Qui est **responsable** dans le métier ? Qui valide ?
- [ ] Comment saura-t-on que ça marche ? Quels **critères**, fixés avant les tests ?
- [ ] Comment travaille-t-on si l'IA est **en panne** ?
- [ ] L'IA est-elle inscrite dans l'**inventaire** de la banque ?
- [ ] Faut-il une **analyse d'impact** sur la protection des données ?

### Au fournisseur

| Sujet | Questions |
|---|---|
| **Données** | Où sont-elles stockées **et traitées** ? Depuis quel pays peut-on y accéder ? |
| **Entraînement** | Nos données servent-elles à entraîner vos modèles ? Est-ce écrit dans le contrat ? |
| **Conservation** | Combien de temps gardez-vous les questions et les réponses ? Comment sont-elles effacées ? |
| **Accès** | Qui peut lire nos données chez vous ? Qui contrôle les clés de chiffrement ? |
| **Sous-traitants** | Quel modèle utilisez-vous ? Qui sont vos sous-traitants ? Serons-nous prévenus d'un changement ? |
| **Autorités étrangères** | Que faites-vous si un autre pays demande nos données ? |
| **Sécurité** | Avez-vous des rapports d'audit indépendants (ISAE 3000, SOC 2) ? Sous quel délai signalez-vous un incident ? |
| **Contrôle** | La banque, son auditeur et la FINMA peuvent-ils vérifier ? |
| **Qualité** | Quels tests avez-vous faits ? Quelles sont les limites connues ? |
| **Réponses** | Comment testez-vous que le bon passage est retrouvé, et pas seulement que la réponse est bien écrite ? Que répond l'outil quand l'information n'existe pas ? Chaque réponse cite-t-elle sa source ? |
| **Agent** | Est-ce qu'un humain valide avant que l'agent agisse ? Peut-on limiter ses actions, voir le journal et l'arrêter tout de suite ? |
| **Fin du contrat** | Comment récupère-t-on nos données ? Dans quel format ? |

**D'où viennent ces questions ?**

| Sujet | Texte officiel |
|---|---|
| **Accès aux données critiques** | [FINMA 2023/1](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2023-01-20221207.pdf?sc_lang=fr), Cm 78 et 80 : seulement les personnes qui en ont besoin |
| **Données à l'étranger** | [FINMA 2023/1](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2023-01-20221207.pdf?sc_lang=fr), Cm 79, et [nLPD](https://www.fedlex.admin.ch/eli/cc/2022/491/fr), art. 16 |
| **Incident** | [FINMA 2023/1](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2023-01-20221207.pdf?sc_lang=fr), Cm 81 : un incident important sur des données critiques s'annonce immédiatement à la FINMA |
| **Sous-traitants** | [FINMA 2018/3](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2018-03-01012021_de.pdf?sc_lang=fr), Cm 33, et [nLPD](https://www.fedlex.admin.ch/eli/cc/2022/491/fr), art. 9 |
| **Contrôle** | [FINMA 2018/3](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2018-03-01012021_de.pdf?sc_lang=fr), Cm 26 : droit de contrôle pour la banque, son auditeur et la FINMA |
| **Fin du contrat** | [FINMA 2018/3](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2018-03-01012021_de.pdf?sc_lang=fr), Cm 18.1 : pouvoir reprendre la fonction ou changer de fournisseur, avec des exceptions |
| **Qualité et tests** | [FINMA 08/2024](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/4dokumentation/finma-aufsichtsmitteilungen/20241218-finma-aufsichtsmitteilung-08-2024.pdf?sc_lang=fr), ch. 2.4 |
| **Arrêter l'agent** | [FINMA, monitorage 2026](https://report.finma.ch/fr/monitorage-des-risques/2026/thematique-speciale-nouvelle-generation-de-systemes-dia) |

La circulaire 2018/3 vise les fonctions **essentielles** confiées à un fournisseur. Les autres questions sont des conseils de bon sens.

!!! warning "Si la réponse est floue"
    « C'est sécurisé » ou « c'est hébergé en Suisse » ne suffit pas. Un fournisseur peut stocker en Suisse et avoir un support ou une maison mère à l'étranger. Demander une réponse **écrite**.

## Quelle architecture pour les données ?

La FINMA dit être **neutre à l'égard de la technologie** ([08/2024, ch. 3](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/4dokumentation/finma-aufsichtsmitteilungen/20241218-finma-aufsichtsmitteilung-08-2024.pdf?sc_lang=fr)), et je n'ai pas trouvé de règle qui impose une architecture précise. Le schéma est donc un **exemple personnel** : la banque **garde le contrôle** des données, des droits et des traces, même si le modèle est chez un fournisseur.

![Schéma d'architecture : dans la zone de la banque, l'agent IA passe par les droits d'accès pour lire les documents autorisés et les systèmes métier, et par une passerelle qui filtre et masque les données avant d'envoyer le strict minimum au modèle du fournisseur, puis vérifie la réponse ; un journal enregistre tout et un humain valide les actions importantes](../../schemas/RECAP_CADRE_LEGAL.drawio.svg)

| Élément | Pourquoi |
|---|---|
| **Droits d'accès** | L'agent ne voit que ce que l'utilisateur a le droit de voir |
| **Passerelle IA** | Un seul point de passage : elle filtre, masque et contrôle |
| **Documents autorisés** | Une base RAG propre, avec des documents à jour et triés |
| **Systèmes métier** | Accès en lecture d'abord, par des API contrôlées |
| **Journal** | Prouver qui a fait quoi, et repérer un problème |
| **Validation** | Un humain approuve les actions importantes |
| **Zone de test séparée** | Tester sans toucher au vrai système, avec des données fictives |

### Où placer le modèle ?

| | Dans la banque | Cloud avec des garanties | Service en ligne grand public |
|---|---|---|---|
| **Contrôle** | Le plus fort | Bon, si le contrat est solide | Faible |
| **Coût et effort** | Élevés | Moyens | Faibles |
| **Pour quoi ?** | Données très sensibles | Beaucoup de cas en entreprise | Rien de confidentiel |

### Protéger les données

| Technique | En clair | Attention |
|---|---|---|
| **Minimiser** | N'envoyer que le nécessaire | Le premier réflexe |
| **Anonymiser** | On ne peut plus retrouver la personne | Difficile à faire vraiment |
| **Pseudonymiser** | Remplacer le nom par un code | La table de correspondance reste à la banque |
| **Chiffrer** | Rendre illisible sans la clé | La banque doit contrôler l'accès à la clé |

!!! info "Le chiffrement ne suffit pas"
    En général, un LLM doit lire le texte **en clair** pour répondre, même si les données sont chiffrées pendant le transport et le stockage. C'est pour ça qu'il faut aussi minimiser, masquer et avoir un bon contrat.

### Données de clients dans le cloud : possible ?

**Oui, sous conditions**, selon le [guide « Cloud » de l'Association suisse des banquiers](https://cdbf.ch/wp-content/uploads/2025/11/2025-asb-guide-cloud-3e-edition.pdf) (chapitre III, point 10). Attention, ce guide est une recommandation : il n'est **pas contraignant**.

| Point | Ce que dit le guide |
|---|---|
| **Mesures** | Prévoir des mesures techniques, organisationnelles et contractuelles pour éviter que les données arrivent à des personnes non autorisées |
| **Accord du client** | Vérifier **avant** s'il faut que le client délie la banque du secret bancaire. Selon le guide, ce n'est pas nécessaire si les mesures sont suffisantes. |
| **Clé de chiffrement** | L'accès à la clé reste sous le contrôle de la banque |
| **Étranger** | Le risque est plus élevé si les données y sont lues en clair : il faut en tenir compte dans les mesures |

Le guide parle du cloud en général, pas spécialement de l'IA. Mon conseil : faire décider le juridique, la sécurité et la protection des données, **pas le projet seul**.

## Les étapes du projet

Ces étapes sont une aide personnelle, pas une règle officielle.

| Étape | À faire |
|---|---|
| **1. Cadrer** | Besoin, données, niveau de risque, responsable |
| **2. Consulter tôt** | Sécurité, juridique, protection des données, risques, achats |
| **3. Choisir** | Questions au fournisseur, contrat, plan de sortie |
| **4. Tester** | Bac à sable, données fictives, cas pièges, critères fixés avant |
| **5. Lancer petit** | Peu d'utilisateurs, lecture seule, validation humaine |
| **6. Surveiller** | Erreurs, corrections des utilisateurs, coûts, changements de modèle |

## Exemple : un agent qui aide à répondre aux e-mails

| | Ma réponse |
|---|---|
| **Besoin** | Gagner du temps sur les demandes simples |
| **Données** | E-mails de clients, donc données sensibles pour la banque |
| **Droits** | Il lit l'e-mail et prépare un brouillon. Il **n'envoie pas**. |
| **Risques principaux** | Fuite, réponse fausse, e-mail piégé |
| **Contrôle** | Un collaborateur relit et envoie |
| **Critère de réussite** | Par exemple : 9 brouillons sur 10 utilisables après une petite correction |

## Sources

- [Communication FINMA 08/2024 sur l'IA (PDF)](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/4dokumentation/finma-aufsichtsmitteilungen/20241218-finma-aufsichtsmitteilung-08-2024.pdf?sc_lang=fr)
- [FINMA, monitorage des risques 2026 : nouvelle génération de systèmes d'IA](https://report.finma.ch/fr/monitorage-des-risques/2026/thematique-speciale-nouvelle-generation-de-systemes-dia)
- [Loi sur la protection des données (Fedlex)](https://www.fedlex.admin.ch/eli/cc/2022/491/fr)
- [Circulaire FINMA 2018/3 « Outsourcing » (PDF)](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2018-03-01012021_de.pdf?sc_lang=fr)
- [Circulaire FINMA 2023/1 « Risques et résilience opérationnels » (PDF)](https://www.finma.ch/fr/~/media/finma/dokumente/dokumentencenter/myfinma/rundschreiben/finma-rs-2023-01-20221207.pdf?sc_lang=fr)
- [Guide « Cloud » de l'Association suisse des banquiers, novembre 2025 (PDF)](https://cdbf.ch/wp-content/uploads/2025/11/2025-asb-guide-cloud-3e-edition.pdf)

*Aide personnelle pour préparer un projet. Les règles citées ont été vérifiées dans les textes le 30 décembre 2026. Les règles internes de la banque passent toujours en premier.*
