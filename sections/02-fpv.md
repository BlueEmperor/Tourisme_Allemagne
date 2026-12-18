# Partie 2 : spots FPV freestyle et cadre légal local

> Pour : un pilote FPV français, basé à **Hagnau am Bodensee** du 1er février au 31 juillet 2027, avec une voiture.
> Recherches faites en décembre 2026. Les vérifications de zones marquées « dipul » viennent du service cartographique officiel (WMS `uas-betrieb.de/geoservices/dipul`), interrogé le 17/12/2026.
> **Règle d'or : avant chaque session, ouvre la carte [dipul](https://www.dipul.de/homepage/de/) au point exact du décollage.** Les zones changent et ce guide n'a pas valeur juridique.

---

## 2.1 En bref : ce qu'il faut savoir

| Sujet | Ce qu'il faut retenir |
|---|---|
| Ton enregistrement français (AlphaTango) | Il reste valable en Allemagne, en Suisse et en Autriche, tant que ta résidence principale reste en France. Le LBA impose l'enregistrement en Allemagne aux exploitants dont la **résidence principale** est en Allemagne (voir 2.2.1). |
| Certificat A1/A3 (ou A2) français | Il est valable dans toute l'UE, ainsi qu'en Suisse. |
| Assurance | En Allemagne, **une assurance RC spécifique drone/aéromodèle est obligatoire pour tout drone, quel que soit son poids**. Une RC française classique exclut presque toujours les drones. |
| Quad 5" « maison » de plus de 250 g | Catégorie A3 : à **150 m minimum** des zones résidentielles, commerciales, industrielles et de loisirs. En pratique, c'est très restrictif autour du lac. |
| Quad de moins de 250 g (whoop, 3" léger) | Catégorie A1. Le survol de terrains d'habitation reste toutefois interdit sans accord du propriétaire dès qu'il y a une caméra (§21h LuftVO). |
| Vol en FPV (catégorie Open) | Un **observateur** placé à côté de toi est obligatoire. Exception : le régime DMFV (association allemande d'aéromodélisme, voir 2.2.4), qui autorise le FPV sans observateur sous 30 m. |
| Hagnau même | Le village est une zone « Wohngrundstücke » (terrains d'habitation), et la B31 impose une zone de 100 m. Hagnau est **hors de la CTR** de Friedrichshafen, qui commence vers Immenstaad, à environ 3 km à l'est. |
| Lac de Constance | Ce n'est pas une voie navigable fédérale (aucune zone « Bundeswasserstraße » dans dipul). La rive devant Hagnau n'a aucune zone dipul, mais les réserves naturelles sont nombreuses ailleurs sur la rive. |
| Meilleure option légale pour le freestyle | Un **terrain de club (Modellfluggelände)**, avec une adhésion à un club DMFV ou en invité. Le plus proche est la Modellfluggruppe Markdorf, à environ 4 km. |

---

## 2.2 Réglementation

### 2.2.1 Enregistrement exploitant et certificats

- **Principe UE** (art. 14 §6 du règlement (UE) 2019/947) : tu t'enregistres comme exploitant **dans l'État de ta résidence principale**. Cet enregistrement vaut dans toute l'UE. La Suisse l'accepte aussi : un exploitant enregistré dans l'UE n'a pas à s'enregistrer auprès de l'OFAC (office fédéral suisse de l'aviation civile, BAZL en allemand). Sources : [BAZL FAQ](https://www.bazl.admin.ch/de/faq-drohnen), [drohnen.de – Registrierung](https://www.drohnen.de/33420/registrierung-eu-drohnenverordnung/).
- **Cas d'un stage de 6 mois** :
  - Si tu gardes ton domicile principal en France (logement familial, adresse fiscale), ton **numéro d'exploitant AlphaTango (FRA…) reste le bon**. Ne t'enregistre pas en double au LBA (Luftfahrt-Bundesamt, office fédéral allemand de l'aviation).
  - Si tu fais ton *Anmeldung* (déclaration de domicile, obligatoire en Allemagne au-delà de 3 mois) comme **résidence principale** (*Hauptwohnsitz*) en Allemagne, tu tombes sous la règle allemande. Le portail officiel du LBA indique en effet que les exploitants « with main residence in Germany » doivent s'enregistrer au LBA (§66a al. 3 LuftVG) ([uas-operations.bund.de](https://uas-operations.bund.de/homepage/en/information/general/registration-and-qualification/)). Avec une simple *Nebenwohnsitz* (résidence secondaire), tu restes enregistré en France.
  - Le cas précis d'un stage temporaire n'est traité **ni par le LBA ni par l'EASA** (non trouvé au 17/12/2026). L'EASA rappelle seulement qu'on s'enregistre une seule fois, dans l'État de résidence. En cas de doute, demande au LBA (formulaire sur lba.de).
  - Dans le doute, garde ton enregistrement français valide et conserve une preuve d'adresse en France.
- **Seuil d'enregistrement** : 250 g, ou n'importe quel poids avec caméra (sauf jouet). Un whoop FPV avec caméra doit donc porter ton numéro. Le numéro d'exploitant (e-ID) doit être **apposé sur chaque drone** et peut être écrit au marqueur indélébile. Source : [RP Stuttgart – Drohnen](https://rp.baden-wuerttemberg.de/themen/verkehr/luft/seiten/drohnen).
- **Certificats** : ton certificat « A1/A3 » français (formation et examen Fox AlphaTango) et, le cas échéant, ton A2 sont reconnus en Allemagne. Le LBA propose le même examen en ligne si tu dois le repasser.
- **Signalement électronique français** (au-delà de 800 g) : c'est une obligation nationale française, sans équivalent exigé pour un drone « maison » en catégorie Open en Allemagne.

### 2.2.2 Catégories et ton matériel FPV

| Matériel | Catégorie Open | Ce que ça implique |
|---|---|---|
| Quad FPV sans marquage de classe < 250 g | A1 | Survol de personnes isolées toléré, jamais de foule. Les zones §21h (terrains d'habitation, etc.) s'appliquent quand même. |
| Quad FPV « maison » ou sans classe entre 250 g et 25 kg (5", 7") | A3 | À plus de 150 m des zones résidentielles, commerciales, industrielles et de loisirs, et loin de toute personne non impliquée. |
| Drone de classe C0 à C4 (DJI Avata 2, etc.) | Selon la classe | Exemple : un C1 se pilote en A1, avec Remote ID. |

- **Hauteur maximale** : 120 m au-dessus du sol, en vue directe (VLOS). La nuit, un feu vert clignotant est exigé (RP Stuttgart).
- **FPV en catégorie Open** : les lunettes ne valent pas vue directe. Il faut un **observateur (Luftraumbeobachter)** placé à côté de toi, qui garde le drone en vue et te parle. Sans lui, ton vol relève de la catégorie Spécifique.

### 2.2.3 Assurance (Allemagne)

- La **Lufthaftpflichtversicherung** (RC aérienne) est obligatoire pour tout drone ou aéromodèle, même de moins de 250 g (§43 LuftVG ; le montant minimum est fixé par le §37 LuftVG). Tu dois avoir l'attestation sur toi pendant le vol : voler sans elle est une infraction administrative. Sources : [RP Stuttgart](https://rp.baden-wuerttemberg.de/themen/verkehr/luft/seiten/drohnen), [dipul – assurance](https://www.dipul.bund.de/homepage/en/information/general/minimum-age-and-mandatory-insurance).
- Trois solutions possibles :
  1. **Licence FFAM** (Fédération française d'aéromodélisme) : elle inclut une assurance. Demande une **attestation d'assurance internationale** couvrant l'Allemagne (le DMFV l'exige des invités). Des pages de clubs reprennent la FAQ de la FFAM : la licence et son assurance « permettent de voler en France et à l'étranger ». Un ancien document FFAM recommande de demander cette attestation avant un séjour à l'étranger et précise qu'une extension peut être demandée si le pays exige des montants plus élevés. Ce sont des sources anciennes (≈ 2019) : la notice 2027 de la FFAM n'a pas été trouvée au 17/12/2026, **fais-toi confirmer la couverture par écrit**.
  2. **Adhésion au DMFV** (Deutscher Modellflieger Verband), avec une assurance HDI incluse. La cotisation de base était de **42 €/an** selon le barème de juin 2025, au prorata des mois restants. Au-delà de 1 kg hors terrain, il faut un tarif « Komfort » ou supérieur (+14,36 €/an en 2025, facturé pour l'année entière, sans prorata). Barème 2027 : non publié au 17/12/2026. Sources : [Beitragsordnung DMFV](https://aircombat.dmfv.aero/wp-content/uploads/2025/06/BeitragsordnungDMFV0625.pdf), [Leitfaden DMFV 05/2024](https://dmfv.aero/wp-content/uploads/2024/05/DE-DMFV-Folder-A4-Leitfaden-Modellflug_05-2024.pdf).
  3. Une assurance drone privée allemande ou européenne, qui couvre explicitement le « Flugmodell/Drohne, privat, Europa ».
- **En Suisse** : une RC d'au moins **1 million CHF** est obligatoire dès 250 g, et aucune assurance n'est exigée en dessous (confirmé : [BAZL FAQ](https://www.bazl.admin.ch/de/faq-drohnen), [ch.ch](https://ch.ch/de/sicherheit-und-recht/drohnen)).
- **En Autriche** : une assurance est obligatoire pour les drones soumis à enregistrement (couverture minimale annoncée : 750 000 DTS). **Vérifie que ta police couvre l'Autriche.**

### 2.2.4 Le régime DMFV : la clé pour le FPV en Allemagne

Le LBA a délivré au DMFV (et au MFSD/DAeC, les autres fédérations) une **autorisation d'exploitation au titre de l'art. 16**. Sous ce régime, d'après le [Leitfaden DMFV 05/2024](https://dmfv.aero/wp-content/uploads/2024/05/DE-DMFV-Folder-A4-Leitfaden-Modellflug_05-2024.pdf), règles reprises à l'identique dans la [brochure DMFV, version 01/2025](https://www.dmfv.aero/wp-content/uploads/2022/07/DMFV-Broschuere-Leitfaden-123.pdf) :

- **FPV sans observateur jusqu'à 30 m de hauteur**, à condition de ne pas voler plus loin que ce que tu pourrais contrôler à l'œil nu. Au-dessus de 30 m, il faut un spotter. Pour les multicoptères, le plafond est de 120 m hors terrain de club.
- Les distances de l'A3 (150 m) sont remplacées par d'autres règles :
  - pas de survol de foule, et 50 m latéraux par rapport à une foule ;
  - pas de survol de personnes ou d'animaux sous 25 m ; à défaut, 25 m de distance latérale.
- **Les zones §21h restent toutes applicables**, sans exception (point « Check 2 »).
- Il faut l'accord du propriétaire pour décoller d'un terrain, et un accord avant tout survol d'un terrain d'habitation.
- Ce régime est valable **uniquement en Allemagne** et uniquement pour le loisir.

**Ce régime est-il accessible à un Français ?** D'après la [page invités du DMFV](https://dmfv.aero/?p=124701) (vérifiée le 17/12/2026) :

- **Membre d'une fédération d'un pays EASA (ex. licence FFAM)** : il te faut :
  - ta carte de membre ;
  - une attestation d'assurance internationale ;
  - le **Kenntnisnachweis DMFV** (test de connaissances, en ligne et **disponible en français** : [kenntnisnachweisonline.dmfv.aero](https://kenntnisnachweisonline.dmfv.aero/en/)) ;
  - ton e-ID ;
  - une inscription au carnet de vol du club.
  
  Tu peux alors voler sous ce régime **sur les terrains DMFV et aussi en dehors**.
- **Pilote sans fédération** : tu prends une **adhésion journalière** dans un club DMFV, avec assurance et Kenntnisnachweis. Ce régime ne vaut alors **que sur le terrain du club**. Ailleurs, tu restes en catégorie Open (observateur obligatoire).
- **Le plus simple pour 6 mois** : adhérer directement à un club allemand (ce qui inclut le DMFV et son assurance). Exemple : Luftsportgruppe Ravensburg, 70 €/an pour un adulte, plus 100 € de droit d'entrée. La possibilité d'adhérer avec une résidence principale française n'est traitée nulle part (non trouvé au 17/12/2026) : demande-le au club ou au DMFV (info@dmfv.aero, +49 228 97 85 00). Attention : certains clubs imposent une période d'essai d'un an (c'est le cas du FSMC Konstanz) ou facturent l'année entière, ce qui rend l'option « invité » plus intéressante pour 6 mois.

> La règle des 30 m figure encore dans la brochure DMFV 01/2025, la version la plus récente trouvée. Aucune version 2026 ou 2027 n'a été trouvée au 17/12/2026, et la durée de validité de l'autorisation du LBA n'est pas publiée. **Revérifie sur dmfv.aero avant ton arrivée.**

### 2.2.5 Zones géographiques interdites ou soumises à accord (§21h al. 3 LuftVO)

Résumé du [texte officiel](https://www.gesetze-im-internet.de/luftvo_2015/__21h.html). Ces zones apparaissent toutes dans dipul.

| N° | Zone | Règle pour un pilote de loisir |
|---|---|---|
| 1 | Aérodromes hors aéroports (planeurs, héliports) | 1,5 km autour : accord de l'exploitant ou du contrôle aérien. |
| 2 | Aéroports | 1 km autour, plus l'axe d'approche prolongé sur 5 km : **interdit** en catégorie Open. |
| 3 / 4 / 10 | Sites industriels, centrales, prisons, sites militaires, autorités, hôpitaux | 100 m : accord de l'exploitant. |
| 5 | Autoroutes, **routes fédérales (B31, B33…)**, voies ferrées, voies navigables fédérales | 100 m latéraux. Exception : voler plus bas que ta distance à la route, avec plus de 10 m d'écart. |
| 6 | **Réserves naturelles (NSG)**, parcs nationaux, sites Natura 2000 (FFH, oiseaux) | Accord de l'autorité de protection de la nature (Landratsamt). L'exception légale ne couvre **pas** le loisir. |
| 7 | **Terrains d'habitation** | Survol interdit sans accord. Seule exception : moins de 250 g **et sans caméra**, ce qui exclut de fait tout drone FPV. |
| 8 | Piscines et plages de baignade | Règles liées aux heures d'ouverture et de baignade (à vérifier dans dipul). Évite les Strandbäder (plages aménagées payantes) du lac en saison. |
| 9 | **Zones de contrôle (CTR)** | Clearance du contrôle aérien (voir 2.3). |
| 11 | Lieux d'accident, interventions de police ou de secours | Interdit sans accord du chef d'intervention. |

- **Si l'accord direct n'est pas possible** : l'Allgemeinerlaubnis du RP Stuttgart (autorisation générale valable dans tout le Bade-Wurtemberg) coûte 200 € pour 2 ans. Une Einzelerlaubnis (autorisation ponctuelle) coûte environ 250 €, exige l'A2 et demande 2 à 6 semaines. Contact : bnl@rps.bwl.de ([RP Stuttgart](https://rp.baden-wuerttemberg.de/themen/verkehr/luft/seiten/drohnen)). Pour du freestyle de loisir, ce n'est généralement pas rentable : un terrain de club reste plus simple.
- **Cartes** :
  - [dipul.de](https://www.dipul.de/homepage/de/) : carte **officielle** (« Kartentool »), seule référence juridique.
  - L'app **Droniq** : planification et suivi, basés sur les données DFS.
  - map2fly : outil tiers, pratique mais non officiel. Recoupe toujours avec dipul.

---

## 2.3 Spécificités autour de Hagnau (vérifiées dans dipul le 17/12/2026)

### Ce qu'il y a au point de décollage

| Point | Résultat dipul |
|---|---|
| Centre de Hagnau | **Wohngrundstücke** (« Gemeinde Hagnau am Bodensee ») et **B31** (zone de 100 m). Pas de CTR. |
| Rive ouest de Hagnau (port) | Wohngrundstücke et un « Industrieanlage » (installation industrielle, 100 m). |
| Rive est, vignes entre Hagnau et Immenstaad, lac devant Hagnau | **Aucune zone dipul** aux points testés. Rappels : il faut l'accord du propriétaire (vignes privées, travail agricole), les 150 m de l'A3 s'appliquent pour un quad de plus de 250 g, et il faut un observateur. |
| Lac au milieu (environ 47,65° N / 9,33° E) | Zone 4 de la CTR de Friedrichshafen. |
| Immenstaad (à partir d'environ 3 km à l'est) | **CTR EDNY zone 4**, plus l'**héliport Airbus « Immenstaad EADS »** (1,5 km), la réserve **Lipbachmündung** et le site Natura 2000 « Bodenseeufer westlich Friedrichshafen ». |
| Kluftern, Fischbach, Friedrichshafen | CTR zones 4 → 1. |
| Meersburg, Markdorf ville, Bermatingen | Pas de CTR aux points testés (Wohngrundstücke en ville). |

### Aéroport de Friedrichshafen (EDNY) et sa CTR

- L'aéroport est à environ **14 km** à vol d'oiseau de Hagnau. La zone 1 (axe d'approche ouest) commence à environ 9 km.
- **Depuis le 6 août 2026**, une nouvelle autorisation générale DFS s'applique à la partie allemande de la CTR de Friedrichshafen (NfL 2026‑1‑3981, DFS Aviation Services). La CTR est découpée en 4 zones :

| Zone | Étendue | Règle |
|---|---|---|
| 1 | Moins de 1 km de l'aéroport et des axes de piste sur 5 km | Clearance **individuelle** obligatoire. |
| 2 | Rayon de 4 km | Max 25 m. |
| 3 | Rayon de 6 km | Max 45 m. |
| 4 | Reste de la CTR | Max ≈ 100 m au-dessus de l'altitude de l'aérodrome (ou 50 m sol). |

- En zones 2 à 4, la clearance générale suppose de respecter 10 conditions : pas de NOTAM, visibilité d'au moins 800 m, pas de vol autonome, etc.
- Dans dipul, la zone 4 affiche une limite basse de 100 m sol / 1 695 ft MSL (environ 517 m d'altitude, alors que le lac est à environ 395 m).
- **Lis le texte de la NfL avant de voler à l'est de Hagnau.** Sources : [drohnen.de – CTR 2026](https://www.drohnen.de/87330/drohnen-in-kontrollzonen-2026-neue-dfs-regeln-erklaert/), [DFS AS – nouvelles règles](https://dfs-as.aero/en/new-regulations-for-drone-flights-in-controlled-airspace-in-germany/), [NfL 2026-1-3981 (PDF)](https://www.brms.nrw.de/system/files/media/document/file/nfl_2026_1_3981_allgverf_dfs_as.pdf), [formulaire de demande individuelle DFS](https://ais.dfs.de/pilotservice/bnl/leisure/airdrone/airdrone_edit.jsp).
- Contacts de l'aéroport : +49 7541 284‑0. Pour signaler un drone : contrôle aérien au +49 7541 284 120 ([page drones de l'aéroport](https://www.bodensee-airport.eu/en/?p=750)).

### Autres aérodromes proches (zone de 1,5 km)

- Segelfluggelände (terrain de vol à voile) **Markdorf**, à environ 5 km de Hagnau.
- Héliports de l'Airbus Immenstaad, du Klinikum Friedrichshafen et du Klinikum Konstanz.
- Aérodrome de **Konstanz** (EDTZ), à environ 11 km.
- Heiligenberg (planeurs), Pfullendorf.

### Trafic aérien bas à surveiller

- Le **Zeppelin NT** fait des vols touristiques au départ de Friedrichshafen, au-dessus du lac et de la rive.
- Hélicoptères de secours (Klinikum FN), hydravions et avions d'aéroclub en approche.
- Tu dois céder la priorité à tout aéronef habité et descendre ou atterrir immédiatement.

### Réserves naturelles du secteur

Il y en a beaucoup (liste dipul, par distance) :

- Lipbachsenke et **Lipbachmündung** (Immenstaad), Markdorfer Eisweiher ;
- **Seefelder Aachmündung** (Uhldingen) ;
- Mainau / Bodanrück ;
- **Wollmatinger Ried** (Konstanz) ;
- **Eriskircher Ried** ;
- Mindelsee.

Toute la rive « Bodenseeufer » est en grande partie classée NSG ou FFH. **Pour un pilote de loisir, c'est interdit sans accord du Landratsamt.**

### Le lac lui-même

- Aucune zone « voie navigable fédérale » n'apparaît dans dipul sur le lac de Constance. La règle des 100 m des Bundeswasserstraßen ne s'applique donc pas ici.
- Le règlement de navigation du lac (Bodensee-Schifffahrtsordnung, BSO), vérifié dans sa version consolidée, ne contient **aucune disposition sur les drones**. Il traite seulement des hydravions (art. 11.03, « sauf si le droit aérien s'applique ») et soumet les manifestations sur le lac à autorisation (art. 11.05). Au-dessus de l'eau, c'est donc le droit aérien (dipul, §21h) qui s'applique. Décoller d'un bateau ne te dispense pas de respecter la BSO pour le bateau lui-même.
- Les bateaux, nageurs et paddleurs sont des **personnes non impliquées**.
- La frontière n'est pas fixée sur le Haut-Lac (Obersee). Ne t'éloigne pas de la rive allemande : de toute façon, en vue directe et en FPV, tu restes proche.
- Le risque de perdre ton drone dans l'eau est réel : prévois un buzzer et pense à la flottabilité.

---

## 2.4 Suisse et Autriche (si tu traverses)

### Suisse (OFAC, BAZL en allemand)

- Les règles sont alignées sur celles de l'UE et ton enregistrement UE est accepté.
- L'**assurance** RC d'au moins 1 M CHF est obligatoire **dès 250 g**.
- Le **FPV** n'est permis qu'avec un **observateur** à proximité, en contact actif avec toi. Sans observateur, il faut une autorisation de l'OFAC. Les courses FPV ont aussi besoin d'une autorisation. Source : [BAZL FAQ](https://www.bazl.admin.ch/de/faq-drohnen).
- **Carte officielle** : [map.geo.admin.ch, couche « Einschränkungen für Drohnen »](https://map.geo.admin.ch/?layers=ch.bazl.einschraenkungen-drohnen&lang=fr), aussi disponible dans l'app Swiss Map Mobile. Les réserves d'oiseaux d'eau et migrateurs (OROEM) sont interdites de vol.
- **Vérifié via l'API geo.admin** :
  - Altenrhein (LSZR) : drones de plus de 250 g **interdits** dans la zone de l'aérodrome, et tout drone interdit dans son périmètre.
  - Rorschach : drones de plus de 250 g interdits (zone LSZR).
  - Arbon et Rorschach : dans la **CTR St. Gallen**, les drones de plus de 250 g sont interdits au-dessus de 120 m sol.
  - Kreuzlingen et Romanshorn : aucune restriction aux points testés.

### Autriche (Austro Control)

- Carte et app : [Dronespace](https://dronespace.at/jart/prj3/dronespace/main.jart?rel=en). Les zones nationales ont été modifiées le 15/05/2025.
- L'enregistrement UE est valable.
- L'assurance est obligatoire (vérifie que ton contrat couvre l'Autriche).
- Le **delta du Rhin** (Rheindelta, Vorarlberg) est une réserve naturelle (LGBl. 57/1992) et surtout une **zone aérienne réglementée, « Flugbeschränkungsgebiet Rheindelta » (LO R 18)**, du sol à 3 300 ft. On ne peut y entrer, la survoler ou y opérer qu'avec une autorisation d'Austro Control (Luftverkehrsregeln 2014, annexe B). Cette zone couvre le secteur à l'ouest du Nouveau Rhin (Gaißau, Höchst, Rheinspitz). Le texte de la réserve sur les drones n'a pas été consulté : vérifie dans Dronespace.
- Sources : [oesterreich.gv.at](https://www.oesterreich.gv.at/de/themen/reisen_und_freizeit/Drohnen/EU-Regelungen-für-Drohnen-im-Überblick).

---

## 2.5 Spots et terrains

### 2.5.1 Terrains de modélisme (Modellfluggelände) : l'option sûre

La liste vient d'OpenStreetMap (`sport=model_aerodrome`), recoupée avec la couche « Modellflugplätze » de dipul. **Aucun site de club n'annonce publiquement de règles FPV, de tarif invité ou de « journée FPV »** : écris ou passe le week-end avant de venir avec tes quads. Distances et temps de trajet approximatifs, depuis Hagnau.

| Terrain / club | Où | Trajet | Statut dipul | Ce qu'on sait |
|---|---|---|---|---|
| **Modellfluggruppe Markdorf e.V.** | 47°42'39" N, 9°19'54" E, juste au-dessus de Markdorf ([accès](https://modellfluggruppe-markdorf.de/index.php/der-verein/9-anfahrt-zu-unserem-flugplatz)) | ≈ 4 km, ≈ 8 min | Modellfluggelände enregistré, hors CTR | « Invités bienvenus » selon le site. Contact : info@modellfluggruppe-markdorf.de, WhatsApp sur le site ([site](https://modellfluggruppe-markdorf.de/)). FPV, horaires et tarif invité : **à demander**. **Premier contact à prendre.** |
| Terrain de Bermatingen (OSM) | ≈ 47,741 N / 9,328 E | ≈ 7 km, ≈ 12 min | **Non trouvé** comme Modellfluggelände dans dipul | Aucun club trouvé au 17/12/2026 (peut-être inactif). |
| Terrain sans nom, nord de Friedrichshafen (Ailingen ?) | ≈ 47,715 N / 9,444 E | ≈ 10 km, ≈ 15 min | Modellfluggelände dipul, hors CTR au point testé | Club non trouvé au 17/12/2026 (OSM ne donne pas de nom). |
| Terrain sans nom, nord de Salem/Frickingen | ≈ 47,794 N / 9,275 E | ≈ 14 km, ≈ 20 min | Modellfluggelände dipul | Club non trouvé au 17/12/2026. |
| **Modellflugclub (MFC) Friedrichshafen e.V.**, terrain du Deggenhausertal | Entre Wittenhofen et Roggenbeuren (≈ 47,779 N / 9,402 E) | ≈ 13 km, ≈ 20 min | Modellfluggelände dipul | **Club confirmé** : fondé en 1974, 43 membres. Piste de 120 m (axe ouest-est), autorisation de vol jusqu'à 300 m et 25 kg, cabane, recharge des batteries, parking sur place. Vol surtout le samedi par beau temps, **vol en salle possible en hiver**. « Jeder Interessierte […] herzlich willkommen ». Contact : formulaire du site ([modellflug-fn-deggenhausertal.jimdofree.com](https://modellflug-fn-deggenhausertal.jimdofree.com/)). FPV non mentionné : **à demander**. |
| **FSMC Konstanz e.V.** (Flug- und Schiffsmodellbauverein Konstanz) | Sur le Bettenberg, entre Konstanz-Wollmatingen et Dettingen, accès par la Dettinger Straße (≈ 47,703 N / 9,146 E) | Bac Meersburg–Konstanz (24 h/24, ≈ 20 min de traversée) : ≈ 40-50 min | Modellfluggelände dipul, **en bordure de la réserve Bettenberg-Giratsmoos et du site Natura 2000 « Bodanrück »** | **Club confirmé** : fondé en 1951, environ 60 membres. Piste en herbe de 130 m, cabane chauffée, électricité. Les membres volent en semaine dès 10 h par beau temps, et surtout le week-end. Adhésion : formulaire, rencontre, assurance DMFV incluse dans la cotisation, **1 an de période d'essai** et Kenntnisnachweis obligatoire. Hélicoptères acceptés, FPV non mentionné. Site : [fsmc-konstanz-ev.de](https://www.fsmc-konstanz-ev.de/) (formulaire et e-mail sur la page Kontakt). Ne déborde pas du périmètre du terrain. |
| **Luftsportgruppe Ravensburg**, section aéromodélisme | Niederbiegen (Ravensburg-Baienfurt) | ≈ 35 km, ≈ 35-40 min | Terrain autorisé par le RP Tübingen jusqu'à 25 kg | Le club accueille « tous les pilotes, drones compris ». Vol le week-end par beau temps. **Salle de la PH Weingarten (haute école pédagogique) en automne et en hiver**, utile en février-mars. Cotisation : 70 €/an pour un adulte et 100 € d'entrée, DMFV inclus. Atelier ouvert le mercredi de 18 h 45 à 20 h ([site](https://modellflieger.info/), [adhésion](https://modellflieger.info/index.php/entdecken/mitglied-werden/)). |
| MFC Pfullendorf | Terrain sur l'Andelsbach | ≈ 35 km, ≈ 35 min | Non vérifié | Environ 60 membres, visiteurs bienvenus ([mfc-pfullendorf.de](https://www.mfc-pfullendorf.de)). FPV **à demander**. |
| MFC Wangen/Kißlegg | Unterriedgarten | ≈ 55 km, ≈ 50 min | Non vérifié | Club DMFV ([mfc-wangen-kisslegg.de](https://www.mfc-wangen-kisslegg.de)). |
| Modellsportgruppe Sipplingen (MSGS) e.V. | Terrain sur le **Sipplinger Berg**, au-dessus du lac, exploité depuis 1986 | ≈ 20 km, ≈ 25 min | Non vérifié | Le club existe et son site affirme que « Gäste sind immer herzlich willkommen ». Mais ce site n'a pas été mis à jour depuis le 25/02/2021, donc l'activité en 2026-2027 n'est pas confirmée. Contact : info@msg-sipplingen.de ([site](https://msg-sipplingen.hier-im-netz.de/)). FPV non mentionné. |
| (CH) Modellfluggruppe Amriswil, terrain de Biessenhofen | Thurgovie | Bac Friedrichshafen–Romanshorn : ≈ 1 h | Règles suisses | [mg-amriswil.ch](https://www.mg-amriswil.ch/). Règles suisses : observateur, assurance 1 M CHF. |
| (AT) Modellclub Bregenz, terrain de Fußach | Vorarlberg | ≈ 50 km, ≈ 45 min | Règles autrichiennes | [mcb-bregenz.at](https://www.mcb-bregenz.at/). Proche du delta du Rhin (réserve naturelle). |

**Comment aborder un club :**

- Envoie un e-mail court en allemand, du type : « Französischer FPV-Pilot, 6 Monate Praktikum in Hagnau, FFAM-Mitglied / EU-Kompetenznachweis A1/A3, Versicherung vorhanden – darf ich als Gastflieger mit FPV-Quad (5", ca. 650 g) fliegen? Gibt es feste Copter-/FPV-Zeiten? »
- Prévois une adhésion journalière ou un forfait invité.
- Respecte la **Flugplatzordnung** (règlement du terrain) : horaires, repos de midi et du dimanche, zone copter séparée, interdiction fréquente de survoler les places de parking.

### 2.5.2 Bandos, carrières, friches

- **Aucune source publique trouvée ne cite de « bando » FPV précis autour du lac de Constance** (fpv-community.de, drohnen-forum.de, IntoFPV et Reddit, sans résultat localisé). Je n'en invente pas.
- Les lost places de la région sont en général **des propriétés privées** : il te faut l'accord du propriétaire, sans quoi tu commets une violation de domicile (Hausfriedensbruch). Ils sont aussi souvent proches d'habitations, donc dans des zones §21h.
- **Méthode pour trouver un spot légal :**
  1. **dipul** : cherche des « trous » sans zone (pas de Wohngrundstück, NSG, FFH, B‑Straße ni CTR basse). Ils sont rares au bord du lac et plus fréquents vers le Linzgau, Pfullendorf ou Ostrach.
  2. **Google Earth / OSM** : repère les carrières de gravier (*Kiesgrube, Kieswerk*), les friches industrielles et les zones industrielles vides le dimanche. Attention : un « Industrieanlage » dans dipul impose 100 m.
  3. **Demande l'autorisation écrite** à l'exploitant de la carrière ou au propriétaire. Pour un quad de plus de 250 g, contrôle aussi la règle des 150 m de l'A3, ou vole sous le régime DMFV.
  4. **Demande aux membres du club** : ce sont souvent eux qui connaissent les terrains privés tolérés.
- **Communautés en ligne** : au 17/12/2026, **aucun groupe public « FPV Bodensee », « FPV Oberschwaben » ou « FPV Friedrichshafen »** n'a été trouvé, ni sur Facebook, ni sur Discord, ni sur Telegram, ni sur Reddit ou Meetup. Aucun spot local n'est cité publiquement non plus. Les points d'entrée restent nationaux :
  - Facebook : « FPV-Racer Germany », le plus gros groupe germanophone. Une recherche directe dans Facebook peut trouver des groupes privés, invisibles depuis le web.
  - Discord : « FPV Lounge » (germanophone) ([lien](https://discord.com/servers/fpv-lounge-tm-961370764450345000)).
  - Forums : la section Treffen de [drohnen-forum.de](https://www.drohnen-forum.de/index.php/Board/20-Veranstaltungen-Events-und-Treffen/), son forum [FPV-Racing & Freestyle](https://www.drohnen-forum.de/index.php/Board/77-FPV-Racing-Freestyle-Videos/), fpv-community.de (recherche « Bodensee ») et r/fpv.
  - Organisateurs de courses : [Aircrasher](https://aircrasher.de/), le plus actif du sud de l'Allemagne (voir 2.6), dont les participants viennent de toute la région.

### 2.5.3 Voler à Hagnau même : ce qui reste possible

- **Whoop de moins de 250 g** : OK sur un terrain privé non résidentiel, avec l'accord du propriétaire et un observateur (ou sous le régime DMFV en dessous de 30 m). Jamais au-dessus des maisons, ni à moins de 100 m de la B31, ni sur la plage ou le port en saison.
- **Quad 5" de plus de 250 g** : en pratique, **pas au bord du lac** (A3 : 150 m des zones habitées et de loisirs). Va au terrain de Markdorf.
- Hors terrain de club, privilégie les **matins de semaine en basse saison** (février-avril), quand les vignes sont désertes. Évite les dimanches et l'heure de midi près des fermes viticoles, pour le bruit.

---

## 2.6 Événements 2027 (février-juillet)

| Événement | Date | Lieu | FPV ? |
|---|---|---|---|
| **AERO Friedrichshafen** (salon de l'aviation générale) | **14-17 avril 2027** | Messe Friedrichshafen | Salon d'aviation. **Aucune course FPV confirmée pour 2027** (une course FPV s'y était tenue en 2016). ([aero-expo.com](https://www.aero-expo.com/)) |
| Faszination Modellbau Friedrichshafen | **5-7 novembre 2027**, donc **après ton séjour** | Messe Friedrichshafen | Comprend une zone « Drone Championship Finals » (hall A6). ([site officiel](https://www.faszination-modellbau.de/en)) |
| Journées portes ouvertes et Flugtage des clubs | Généralement en été | Markdorf, Ravensburg… | Consulte les pages « Termine » ([Markdorf](https://modellfluggruppe-markdorf.de/index.php/termine), [Ravensburg](https://modellflieger.info/index.php/termine/)). |
| **Aircrasher : Drone Championship Series (DCS), MultiGP, FAI World Cup** | 2027 non publié au 17/12/2026. En 2026 : 10-12/04 (MultiGP Regional Qualifier et DCS), 15-17/05 (FAI World Cup), 20-21/06 (DCS à Adelsried), 11-13/09 (championnat d'Europe MultiGP) | Aichtal, près de Stuttgart (≈ 2 h), et Adelsried, près d'Augsbourg (≈ 2 h 15) | Oui : courses ouvertes, avec inscription. Les dates 2027 devraient tomber à la même période ([aircrasher.de](https://aircrasher.de/), [MultiGP EU](https://www.multigp.com/euchamps)). |
| Courses FPV DMFV / Swiss FPV Racing / Autriche | Calendriers 2027 **non trouvés** au 17/12/2026 | — | DMFV : calendrier des compétitions publié vers octobre. Swiss FPV Racing organise au moins 4 courses par an, ouvertes à tous ([bilan 2023, modellflug.ch](https://www.modellflug.ch/documents/7253D-Jahresrückblick%202023%20FPV%20Racing,%20FAI%20Kategorie%20F9U.pdf)). Aucune course trouvée côté Aéro-Club d'Autriche (ÖAeC) ou Vorarlberg. Un organisateur « FPV Ramsen » (canton de Schaffhouse, près de Singen) figurait au calendrier 2022, sans trace récente. Voir aussi [MultiGP regional series](https://www.multigp.com/regionalseries/?mgp_all=1). |
| TCS « FPV-Drohnen-Racetraining » (Suisse) | Sur inscription | Centres TCS (lieu à confirmer) | Cours de 4 h, quad de 1 kg maximum, 6S maximum, assurance exigée ([TCS](https://www.tcs.ch/de/kurse-fahrzeugchecks/kurse-fahrtrainings/drohne/fpv-drohnen-racetraining.php)). |

---

## 2.7 Checklist avant ton premier vol

1. [ ] Mettre à jour ton enregistrement AlphaTango et ton e-ID, et coller le numéro sur **chaque** quad.
2. [ ] Avoir sur toi ton certificat A1/A3 (et A2 si tu l'as), en PDF hors ligne.
3. [ ] Obtenir une **attestation d'assurance RC drone valable en Allemagne** (et en Suisse et Autriche si besoin).
4. [ ] Passer le **Kenntnisnachweis DMFV** en ligne (en français) si tu veux voler sous le régime DMFV.
5. [ ] Contacter la Modellfluggruppe Markdorf, puis le MFC Friedrichshafen (Deggenhausertal, vol en salle l'hiver) et la LSG Ravensburg (salle d'hiver).
6. [ ] Installer et utiliser **dipul** (vérification à chaque spot), **Droniq**, la carte drones geo.admin (Suisse) et Dronespace (Autriche).
7. [ ] Prévoir un observateur pour tout vol FPV hors régime DMFV.
8. [ ] Pour toute session à l'est de Hagnau (Immenstaad et au-delà), relire les conditions de la zone 4 de la CTR EDNY (NfL 2026‑1‑3981).

---

### Sources principales

- LuftVO §21h : https://www.gesetze-im-internet.de/luftvo_2015/__21h.html
- dipul (carte officielle) : https://www.dipul.de/homepage/de/
- RP Stuttgart, autorité aéronautique du Bade-Wurtemberg : https://rp.baden-wuerttemberg.de/themen/verkehr/luft/seiten/drohnen
- Aéroport de Friedrichshafen, page drones : https://www.bodensee-airport.eu/en/?p=750
- Règles CTR 2026 : https://www.drohnen.de/87330/drohnen-in-kontrollzonen-2026-neue-dfs-regeln-erklaert/ ; https://dfs-as.aero/en/new-regulations-for-drone-flights-in-controlled-airspace-in-germany/
- Leitfaden DMFV 05/2024 : https://dmfv.aero/wp-content/uploads/2024/05/DE-DMFV-Folder-A4-Leitfaden-Modellflug_05-2024.pdf
- Pilotes invités au DMFV : https://dmfv.aero/?p=124701
- BAZL FAQ drones : https://www.bazl.admin.ch/de/faq-drohnen ; carte : https://map.geo.admin.ch/?layers=ch.bazl.einschraenkungen-drohnen
- Autriche : https://www.oesterreich.gv.at/de/themen/reisen_und_freizeit/Drohnen/EU-Regelungen-für-Drohnen-im-Überblick ; https://dronespace.at
- Clubs : https://modellfluggruppe-markdorf.de/ ; https://modellflieger.info/
- Événements : https://www.aero-expo.com/ ; https://www.faszination-modellbau.de/en

### Sources ajoutées (vérification du 17/12/2026)

- Brochure DMFV, version 01/2025 (FPV jusqu'à 30 m) : https://www.dmfv.aero/wp-content/uploads/2022/07/DMFV-Broschuere-Leitfaden-123.pdf
- LBA/dipul, enregistrement (résidence principale) : https://uas-operations.bund.de/homepage/en/information/general/registration-and-qualification/
- dipul, assurance (§43 et §37 LuftVG) : https://www.dipul.bund.de/homepage/en/information/general/minimum-age-and-mandatory-insurance
- Barème DMFV 2026 (facturation) : https://www.dmfv.aero/wp-content/uploads/2025/10/Jahresrechnung-2026-Homepage.pdf
- Bodensee-Schifffahrtsordnung, texte consolidé : https://www.gesetze-bayern.de/Content/Document/BayBodSchO/true
- Suisse, assurance drones : https://ch.ch/de/sicherheit-und-recht/drohnen
- Autriche, Luftverkehrsregeln 2014, annexe B (LO R 18 Rheindelta) : https://ris.bka.gv.at/Dokumente/Bundesnormen/NOR40244712/NOR40244712.pdf
- FSMC Konstanz : https://www.fsmc-konstanz-ev.de/ ; https://www.fsmc-konstanz-ev.de/mitglied-werden/ ; https://www.fsmc-konstanz-ev.de/anfahrt/
- MFC Friedrichshafen (Deggenhausertal) : https://modellflug-fn-deggenhausertal.jimdofree.com/ ; https://modellflug-fn-deggenhausertal.jimdofree.com/verein/
- Modellsportgruppe Sipplingen : https://msg-sipplingen.hier-im-netz.de/
- Aircrasher (courses FPV) : https://aircrasher.de/ ; MultiGP Europe : https://www.multigp.com/euchamps
- Swiss FPV Racing, bilan 2023 : https://www.modellflug.ch/documents/7253D-Jahresrückblick%202023%20FPV%20Racing,%20FAI%20Kategorie%20F9U.pdf
- drohnen-forum.de, FPV Racing & Freestyle : https://www.drohnen-forum.de/index.php/Board/77-FPV-Racing-Freestyle-Videos/
