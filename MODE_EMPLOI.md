# Secteur VFR — mode d'emploi

**Page :** https://fredododo.github.io/secteur-vfr/

Sans compte ni installation : la page fonctionne dans n'importe quel navigateur, sur PC comme sur téléphone.

> ⚠️ **Outil d'aide à la préparation : il ne remplace pas le briefing officiel** (SOFIA, NOTAM, SUP AIP, carte AZBA).
> Vérifiez toujours avant le vol.

## À quoi ça sert

La page affiche les **zones aériennes actives** (NOTAM, SUP AIP dont les ZRT, RTBA) dans un **secteur en forme de
cône** qui part d'un point de décollage dans une direction, et permet de les **exporter au format OpenAir** (XCTrack,
FlySkyHy, SeeYou…).

Les données sont relevées **toutes les heures** sur SOFIA-Briefing (SIA/DGAC), pour toute la France, sur les 48 h
suivantes. Seules les zones dont le plancher est **sous le FL115** sont relevées.

## 1. Onglet « Secteur » : définir le vol

- **France entière** (case en haut de l'onglet) : la carte et la liste montrent **toutes les zones du relevé**
  (France et bande autour) pour le jour et le créneau choisis, sans secteur. Pratique la veille pour repérer d'un coup
  d'œil les nouvelles zones : changez de **Jour** pour faire défiler les journées du relevé (le zoom est gardé). Les
  options de l'onglet Affichage restent appliquées ; distances et caps de la liste sont comptés depuis le sommet.
  L'export « Zones affichées » donne alors la France avec ces filtres. La case est gardée par le navigateur ; elle
  n'existe pas sur une carte calculée pour un seul secteur.
- **Sommet** (point de départ) :
  - tapez une partie du **nom du site, de la commune ou du code postal** dans le champ **Site** (sans vous soucier
    des accents ni des majuscules), puis choisissez dans la liste. Elle contient les ~1 400 sites de **décollage et de
    treuil** de la liste officielle de la **FFVL** (data.gouv.fr), avec altitude, orientations et, le cas échéant,
    « autorisation requise » ou « interdit ». Exemple : Jeufosse y figure sous son nom officiel
    « NOTRE-DAME-DE-LA-MER - LES-GRANDES-BRUYERES ». Pour changer de site, cliquez dans le champ (le texte est
    sélectionné, la frappe le remplace) ou sur **✕** pour l'effacer ;
  - ou saisissez la **latitude** et la **longitude** : `49.0361` ou `490210N` ;
  - ou cliquez sur **« Placer le sommet sur la carte »**.
- **Axe** : direction du vol, en degrés vrais. Quand vous choisissez un site, la page propose l'axe **sous le vent**,
  à l'opposé de ses orientations de décollage (site O-NO → 113°). Modifiez-le à la main ou cliquez sur
  **« Viser un point sur la carte »** puis sur la destination.
- **Ouverture** (30° par défaut) et **rayon** (400 km par défaut, mesuré depuis le site le long de l'axe).
- **Largeur au départ** (10 km par défaut) : le secteur part d'un **demi-cercle de ce diamètre derrière le site**,
  puis s'ouvre selon l'ouverture choisie. Toutes les zones à moins de 5 km du décollage, devant comme derrière, sont
  donc prises en compte. Avec 0, le secteur est un cône dont la pointe est le site.
- **Jour** et **créneau**, en **UTC**. Par défaut : du lever du soleil −30 min au coucher +30 min. Une fois ce
  créneau passé, la page propose le lendemain.
- Le secteur est **recalculé automatiquement** dès qu'un champ est modifié (en quittant le champ ou avec Entrée) ;
  les zones trouvées sont dans l'onglet **Zones**.

## 2. Onglet « Affichage » : filtrer

- **Fond de carte** : plan, IGN, topographique…
- **Masquer plancher ≥ FL** : masque les zones trop hautes pour vous (FL65 par défaut).
- **Catégories** — le chiffre à droite de chaque case indique combien de zones elle fait apparaître :
  - **Zones actives (interdites VFR)** : zones réglementées activées par NOTAM ou par les horaires d'un SUP AIP ;
  - **Zones de SUP AIP activables** : zones activables sans NOTAM ; l'activité réelle se connaît par radio ou par
    téléphone (numéros dans la fiche de la zone) ;
  - **Zones W et D** : voltige, parachutage, drones, zones dangereuses. Le VFR n'y est pas interdit, mais vigilance ;
  - les NOTAM d'**activités sportives et récréatives et de drones** (parachutage, voltige, vol à voile, parapente,
    treuillage, aéromodélisme, vols de drones) ne sont **pas affichés**, comme les activités permanentes du même
    type (AIP ENR 5.5) : le VFR n'y est pas interdit, et leur nombre est indiqué en bas de la page. Les zones
    réglementées (ZRT, ZIT…), y compris celles créées pour des drones, restent affichées ;
  - **Zones de SUP AIP inactives** (hors de leurs horaires, ou activables par NOTAM et non activées) et **NOTAM
    d'information** : masquées par défaut. Un SUP AIP est en vigueur ou non ; ce sont ses zones qui sont actives,
    activables ou inactives. Les interdictions qui ne visent que les drones
    (survol interdit aux drones, ZIT drones) et les lâchers de ballons sonde sont classés en NOTAM
    d'information.
- **Pays** : France, Belgique, Allemagne…
- **Afficher aussi les créneaux terminés** : décochée, la page ne montre que les activités en cours ou à venir ;
  cochée, elle garde les activités déjà terminées depuis l'heure du relevé, marquées « terminé ».

Vos réglages (secteur, filtres, onglet) sont gardés **par votre navigateur**, sur votre appareil : rien n'est
envoyé en ligne. Chaque personne, et chaque appareil (téléphone, PC), a donc ses propres réglages ; en navigation
privée ou après effacement des données du site, on repart des réglages par défaut.

## 3. Onglet « Zones » : consulter

- La **liste** donne les zones affichées, avec leurs limites verticales et leurs horaires du jour. Un clic sur une
  zone la centre sur la carte.
- Un **clic sur la carte** liste toutes les zones présentes en ce point. La fiche donne le NOTAM, les horaires, les
  fréquences, les téléphones, et un lien **« lire le SUP AIP »** vers le PDF officiel.
- **« ✕ Carte en grand »** masque le panneau pour voir la carte en plein écran.

## 4. Onglet « Export » : fichier OpenAir

- **Zones affichées (après filtres)** : exactement ce que montre la carte.
- **Toutes les zones du secteur** : tout, sans tenir compte des filtres (en vue France entière : toutes les zones
  du relevé pour le créneau choisi).
- **France : tout le relevé** : toutes les zones du relevé (France et bande de 100 km autour), sans tenir compte
  du secteur ni des filtres, toutes catégories (la catégorie de chaque zone est en commentaire), avec leurs horaires
  sur les 48 h du relevé en lignes `AA`. Fichier d'environ 400 Ko et 900 zones.
- **Adresse fixe** : le même fichier est en ligne à **https://fredododo.github.io/secteur-vfr/zones_france.txt**,
  refait à chaque relevé (toutes les heures). L'adresse est rappelée sous les boutons, avec un bouton **Copier** :
  à garder en favori sur le téléphone, ou à donner à un instrument qui sait charger un fichier d'espaces aériens
  depuis une adresse. Attention : XCSoar 7.44 ignore les lignes `AA` et affiche donc toutes les zones des 48 h,
  quelle que soit l'heure.
- **Dans XCSoar (7.45 ou plus), sans copier de fichier** : menu **Config.** › **Configuration**, cocher **Expert**,
  onglet **Fichiers du site** (en anglais *Site Files*), et coller
  **https://fredododo.github.io/secteur-vfr/xcsoar_repository** dans **Dépôts utilisateur** (*User repositories* ;
  plusieurs adresses : les séparer par `|`). Puis, sur la même page, **Espace aérien** › **Télécharger** : chercher
  « SecteurVFR » et télécharger **FR-ASP-SecteurVFR.txt**, qui devient le fichier d'espaces aériens. Cette ligne
  n'existe pas dans XCSoar 7.44 et avant (la page s'y appelle « Fichiers ») : mettre XCSoar à jour, ou copier
  le fichier à la main. Le gestionnaire signale
  une mise à jour dès le lendemain (XCSoar ne compare que la date) ; on peut le retélécharger à tout moment pour avoir
  le dernier relevé. Avec l'option **Mise à jour auto** (*Auto update*, XCSoar 7.47), il est retéléchargé à chaque démarrage.

Le fichier `.txt` est au format **OpenAir extended** (comme le fichier planeur-net de la FFVP) : classe `AC UNC`
(espace non classé) et type `AY R` (réglementée), `AY Q` (dangereuse, zones W et D) ou `AY P` (interdite). Il garde
les cercles et arcs d'origine. La première fréquence de la zone (celle du SUP, ou à défaut celle écrite dans le
NOTAM) est mise **dans le nom, juste après la désignation** (« ZRT DSV ROMORANTIN ALPHA 127.815 … ») pour les
instruments qui n'affichent que le nom, comme XCTrack, et dans les champs `AF` (fréquence) / `AG` (indicatif).

Une zone décrite par le NOTAM lui-même (voltige, aéromodélisme, parachutage…) porte le **numéro du NOTAM** comme
nom (ex. « W0240/26 ») ; le lieu (« JOIGNY AERODROME ») est donné à côté dans la liste et la fiche. Les zones
d'une base ou d'un SUP AIP gardent leur nom publié.

Pour une zone de SUP AIP, le nom de la zone se termine par le numéro du SUP AIP, écrit court pour rester visible
(ex. « (R0750/26 SUP 042/26) »),
visible dans les infos de la zone de l'instrument ; le lien du PDF officiel est en commentaire dans le fichier. En
vol, avec du réseau, la fiche de la zone sur la page donne aussi le lien « lire le SUP AIP ».

Chaque zone porte aussi ses **horaires d'activation** (lignes `AA`, en UTC, tous les créneaux du relevé, soit
jusqu'à 48 h) et son champ D en commentaire. Les logiciels qui lisent `AA` (SeeYou ; XCSoar dans une version
future) affichent ou masquent la zone selon l'heure. Les autres les ignorent : testé avec **XCSoar 7.44**, qui
affiche toutes les zones en permanence — vérifiez alors l'horaire dans le nom de la zone.

## Bon à savoir

- Le relevé couvre la France et une **bande de 100 km** autour. Si le secteur va plus loin à l'étranger, la partie
  non couverte est **grisée** (pointillé orange) avec un avertissement : les NOTAM n'y sont pas connus, une absence
  de zone n'y veut rien dire.
- L'**âge du relevé** est indiqué en haut (« il y a 20 min »). Au-delà de 2 h, la mise à jour a eu un incident.
- Tous les horaires sont en **UTC** : heure française = UTC + 1 h en hiver, UTC + 2 h en été.
- Le bas de la page indique l'**édition de chaque base de zones** utilisée (France, Belgique-Luxembourg,
  Allemagne). Une édition de plus de 2 mois est signalée « édition ancienne », aussi dans la fiche des zones
  concernées : vérifiez alors leur tracé dans l'AIP.
- Les **zones belges et luxembourgeoises** viennent d'une base non officielle (LVZC) complétée par l'AIP belge, les
  **zones allemandes** (ED-R, TRA, ED-D) de la base du DAeC, non officielle elle aussi, les **zones néerlandaises**
  (TSA, TRA, EHR, EHD, EHP) des données officielles de LVNL, les **zones suisses, italiennes et espagnoles** de
  la base communautaire openAIP (non officielle) ; c'est indiqué dans la fiche
  de chaque zone. Ailleurs à l'étranger, une zone citée sans coordonnées est tracée avec le cercle du NOTAM
  (« approx. », pointillé).
- Dans les **SUP AIP**, une limite décrite par une phrase (« puis la côte… », « la frontière… », « la rivière… ») et
  non par des coordonnées est tracée en **ligne droite** entre ses deux points. Ces zones sont en pointillé, et leur
  géométrie l'indique (« frontière/côte approx. »). Près de cette limite, se fier au PDF du SUP AIP.
- Une zone désactivée **avant l'heure du relevé** n'y figure plus, même avec « créneaux terminés ».
- Pour les **SUP AIP**, ce sont les dates du **listing des SUP du SIA** qui font foi (elles peuvent être corrigées
  en rouge, plus courtes ou plus longues que dans le PDF du SUP AIP). La page les applique ; un SUP AIP en vigueur sans
  trigger NOTAM apparaît aussi (« SUP AIP en vigueur d'après le listing SIA »). Quand le listing a prolongé un SUP AIP, la
  fiche indique « horaires du PDF reconduits, à vérifier ». Une date corrigée par le SIA est signalée en orange
  dans la fiche de la zone (« Date de fin du SUP AIP … corrigée par le SIA »). La liste est relue à chaque relevé ; le bas de la page
  donne l'heure de lecture. Si le site du SIA n'a pas répondu, la page l'indique sous l'heure du relevé
  (« Liste des SUP AIP : le site du SIA n'a pas répondu au relevé de … ») : les dates des SUP AIP sont alors
  celles de la dernière lecture. Ce message concerne la lecture faite par le relevé automatique, pas le site vu
  depuis votre navigateur.
- Un SUP AIP en vigueur dont le PDF n'a pas pu être lu, et qu'aucun NOTAM n'annonce, n'est pas tracé : il est listé en
  orange en bas de la page (« SUP AIP en vigueur non lus : vérifier »), avec le lien vers son PDF. Lisez-le.
