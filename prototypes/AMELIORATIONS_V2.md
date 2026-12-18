# Améliorations prévues — Prototype V2

Notes issues de la revue du 18/12/2026 (`prototypes/v2.html` + `data.js`).

## ✅ Déjà corrigé (18/12/2026)

- Plantage en ouvrant une fiche sur mobile (zoom animé sur une carte cachée).
- Mobile : « Ouvrir la fiche » depuis la carte ne faisait rien (la fiche s'ouvrait dans la liste cachée).
- Hauteur de l'en-tête fixée à 105 px alors qu'elle varie (100 / 144 / 186 px) → mesurée en direct (`--hdr`).
- Chiffres incohérents : badge « 2 réservations urgentes » vs « 4 alertes majeures » → calculés depuis `data.js`. « 5 Boucles Auto » aussi.
- Recherche insensible aux accents (« uberlingen » → « Überlingen »).
- Checklist FPV sauvegardée (localStorage).
- Changer un filtre avec une fiche ouverte → ferme la fiche et affiche la liste.

## 🐛 Reste à corriger

- [x] **Images manquantes** : 17 lieux sur 37 + photos des mois Fév et Juil (corrigé via `images/` et `images.json`).
- [x] **Images mal associées** dans `data.js` :
  - `fpv-markdorf` utilise désormais `cortege-markdorf.jpg`
  - `meersburg-therme` utilise désormais `meersburg-therme.jpg`
  - `hemberg-furkajoch` utilise désormais `bergrennen-hemberg-hemberg-toggenburg-sg.jpg`
- [~] ~~**Rien ne marche sans réseau**~~ *(ignoré — usage en ligne uniquement)*.
- [x] **Contenu dupliqué** : texte et prix du guide et du simulateur centralisés dans `data.js` (`DATA.guide`).
- [x] **Prix 2027** (Deutschlandticket, vignettes, forfaits) : mention « Prix et informations vérifiés le 18/12/2026 » ajoutée.
- [x] Le bouton « Faits » disparaît sur mobile → onglet « Mes lieux » accessible partout.
- [x] Le logo « HB » ne veut rien dire pour un visiteur → supprimé.
- [x] Retirer le lien vers V1 si la V2 la remplace → retiré de `v2.html`.
- [x] Catégorie FPV avec un seul lieu : ne justifie pas son propre bouton → retirée du filtre catégories.

## ✂️ Interface moins chargée

Principe : **une seule question par écran**.

### En-tête (4 lignes sur mobile → viser 1)
- [x] Garder : nom du site (`Hagnau 2027`), sélecteur de mois en liste déroulante, recherche, icône de filtres.
- [x] Mettre les filtres rapides et les 6 catégories dans un **panneau « Filtres »** à la demande, avec compteur « Filtres (N) ».
- [x] Déplacer « À faire » / « Faits » dans un onglet « Mes lieux ».

### Fiches de la liste (~9 infos par fiche aujourd'hui)
- [x] Garder : photo, titre, temps de trajet, une ligne d'accroche.
- [x] Retirer : points de niveau (le tri suffit), 6 pastilles de mois (le filtre par mois suffit), catégorie et drapeau.
- [x] Badges seulement pour les **exceptions** (`Plan pluie`, `Vignette AT/CH`, `Plaquette verte`, `Ferry`) ; ne pas afficher le cas normal (0 €, Allemagne).

### Émojis et couleurs
- [x] Réserver les émojis aux **pictogrammes de catégorie sur la carte** ; ailleurs, texte ou icônes SVG simples.
- [x] Une seule couleur principale (bleu lac `sky`) + une couleur d'alerte (`amber`).

### Bloc des mois en haut de page
- [x] Choisir le **mois actuel par défaut** (ou « Tous les mois » hors fév–juil).
- [x] Remplacer les 6 vignettes par un bandeau compact : « Mar · lac 6 °C · 3 points clés ». Magazine complet au clic.

### Fiche lieu
- [x] Ordre de lecture : photo → titre → accroche → **bon plan** → « Comment y aller » en 1 ligne (`temps · pays · vignette · [GPS ↗]`) → piège et calendrier plus bas.

### Carte
- [x] Enlever les 3 cercles de distance.
- [x] Légende permanente → petite icône `i`.
- [x] Ferries visibles seulement en zoomant (`zoom >= 10`).

### Guide pratique
- [x] Garder les 5 onglets, mais remplacer la grille de blocs colorés par une page simple : titres + texte normal.
