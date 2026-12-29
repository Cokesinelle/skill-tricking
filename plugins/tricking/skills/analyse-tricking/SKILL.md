---
name: analyse-tricking
description: Use when analysing tricking videos (tricks, combos, kicks, flips, cork, dub, triple cork, dub dub dub), counting twists, naming a trick or a set up, checking whether a trick was landed, or ranking and comparing tricksters by skill level. Aussi en français - compter les vrilles, nommer une figure, classer des tricksters, tier list tricking.
---

# Analyser du tricking en vidéo

## Principe

Une figure n'est comptée que si les images le montrent. Un titre, une légende, une ancienne note ou une planche trop espacée ne sont pas une preuve : ils disent seulement où regarder.

## Démarche

1. **Chercher la vidéo en local d'abord** : dossiers de l'utilisateur, extraits déjà faits. Ensuite seulement YouTube ou Instagram.
2. **Aperçu** pour repérer les passages : `python scripts/planche.py video.mp4 --apercu --sortie dossier`
3. **Planche fine** pour chaque figure, à 30 images/s, zoomée sur la personne : `python scripts/planche.py video.mp4 --debut 4:51 --duree 0.9 --cadre 0.5:0.6:0.25:0.2 --sortie dossier`
   Une planche par figure, de l'appel jusqu'à une demi-seconde après la réception. Si la personne sort du cadre (caméra qui suit), ajouter `--cadre-fin x:y` : le cadre glisse du début à la fin du passage.
4. **Compter** (ci-dessous), figure par figure.
5. **Nommer** avec [references/regles.md](references/regles.md), puis vérifier l'appel, la jambe qui frappe et l'arrivée dans [references/tricks.md](references/tricks.md) (52 tricks, stances, transitions, variations).
6. **Classer**, si demandé, avec [references/bareme.md](references/bareme.md).

Le script a besoin de ffmpeg et ffprobe (PATH, `--ffmpeg dossier` ou variable `FFMPEG_DIR`). Il se trouve dans le dossier de ce skill.

## Compter les vrilles

Écrire l'orientation du torse image par image, avec l'heure de chaque changement : **P** (poitrine ou ventre vers la caméra), **D** (dos ou fesses), **C** (de côté), **?** (caché ou flou). Repères quand le haut est sombre : visage, abdos, bras croisés devant = P ; omoplates, fesses = D.

1. **Départ** : la première orientation nette (P ou D) *après* que le pied d'appel a quitté le sol. Garder les pieds dans le cadre pour situer ce moment. Ce qui précède est l'élan et ne compte pas.
2. **Compter les retours à cette orientation** avant le premier contact au sol. Un retour = une vrille.
3. **Le demi-tour qui reste à la fin ne compte pas**, ni en plus ni en « presque ».
4. **Mesurer le temps en l'air**, du décollage du pied d'appel au premier contact, et le comparer aux autres figures de la même personne.

| Départ de face | Départ de dos | Vrilles | Temps en l'air mesuré |
|---|---|---|---|
| P D P (D) | D P D (P) | 1, cork | 0,35 à 0,50 s |
| P D P D P (D) | D P D P D (P) | 2, dub | 0,55 à 0,69 s |
| P D P D P D P (D) | D P D P D P D (P) | 3, triple | 0,73 à 0,82 s |

« Cork, dub, triple » sont ici des nombres de vrilles. Le nom dépend ensuite de l'appel : deux vrilles avec un départ deux pieds = double full.

Ces temps viennent d'une trentaine de figures de quelques tricksters, à vitesse réelle : un repère, pas une loi. Entre 0,69 et 0,73 s, le temps ne dit rien. Sur un ralenti, seul le rapport entre les figures compte ; si le ralenti tombe au milieu d'une figure (corps suspendu, mouvement qui se fige), ne pas utiliser le temps.

**Suite et temps d'accord** → sûr si tout est net, probable sinon.
**Suite incomplète** (torse caché par les jambes ou tête vers la caméra en fin de vol) → le temps départage : retenir le nombre qui colle au temps, certitude « probable », et dire pourquoi. Condition : la vrille ajoutée doit tenir dans la zone cachée (un tour prend environ 0,2 s). Sinon : indécis. Dans une chaîne, une figure qui vole 0,1 s de plus que le cork voisin est presque toujours un dub dont le second retour est caché.
**Suite nette mais temps en désaccord** → refaire la planche à `--ips 60`, cadre serré. Si le désaccord reste : indécis, donner les deux.

Exemple, chaîne filmée jambes vers la caméra : 0,47 / 0,62 / 0,47 / 0,60 s, second retour caché sur la 2e et la 4e = cork, dub, cork, dub (probable), pas quatre corks ni quatre dubs.
Exemple, triple : pied d'appel au sol, de dos (ne compte pas) → P D P D P D P → D au sol, 0,77 s = 3. En comptant le dos de l'élan, on annonce un quad à tort.

**Départ de profil** : prendre la première face nette qui suit, P ou D, et le signaler. **Figure coupée** au début ou à la fin : ne pas la compter, écrire « coupée ».
**Haut imprimé d'un seul côté** : le meilleur repère, le motif apparaît et disparaît à chaque tour.
**Haut sombre ou torse caché** : visage, abdos, bras croisés devant = P ; omoplates, fesses = D ; cheveux seuls ou plantes des pieds = « ? ». Personne de moins de 100 pixels de haut et sans repère devant/dos : « indécis ».
**Figure très rare** (quad, triple juste après un autre gros cork) : l'annoncer seulement si la suite est nette et le temps d'accord. Sinon donner le nombre le plus bas et dire « peut-être plus ».

## Réponse attendue

Une ligne par figure :

| Moment | Set up → transition → figure | Suite P/D | Temps en l'air | Vrilles | Réception | Certitude |
|---|---|---|---|---|---|---|

- **Réception** : un pied (entre deux figures), pieds, pieds et mains, chute, ou « non visible ». Très basse sans contact des mains visible : « pieds, très bas ».
- **Certitude** : sûr (toute la suite est visible), probable (un « ? »), indécis (donner les deux possibilités).

Puis la conclusion en une ou deux phrases, dans les mots de l'utilisateur.

## Quand l'utilisateur corrige

L'utilisateur pratique souvent : son avis sur le nom d'une figure fait foi. Pour un nombre de vrilles, refaire la planche fine puis donner le résultat, même s'il diffère du sien, en montrant la suite P/D.

À **chaque** correction ou explication, dans la même réponse :
1. Corriger ce qui en dépendait : conclusions, noms de fichiers, listes, consignes des agents en cours.
2. Ajouter la règle à [references/regles.md](references/regles.md) : le critère visible (axe, appel, mains, jambes), pas seulement le nom. Une erreur de lecture va dans « Confusions déjà vues ». Si le fichier n'est pas modifiable, donner la ligne à ajouter.
3. Ne noter que ce qu'il a dit. Un mot dicté bizarre se demande, il ne se devine pas.

## Retrouver une figure précise

Quand on cherche « tel set up → telle figure » dans beaucoup de vidéos :
1. Écrire les critères visibles avant de regarder : mains au sol (0, 1, 2), hauteur des jambes, axe, appel un ou deux pieds, vrilles.
2. Lire les titres, légendes et textes à l'écran pour trier (abréviations dans regles.md), sans les prendre pour des preuves.
   Regarder aussi ce qui suit le saut : une célébration signale souvent une grande première.
3. Aperçu à 6 images/s. À 2 images/s, un set up passe inaperçu : « pas trouvé » n'y vaut rien.
4. Vérifier le set up **et** la figure à 30 images/s, puis montrer le clip : vitesse normale, puis ralenti.
5. Le set up est la figure juste avant (avec sa transition), pas la première du combo. Donner aussi le combo entier.

## Personnes et vidéos

- Ne pas reconnaître quelqu'un d'après son visage. S'appuyer sur le compte, la légende ou la tenue dans le même plan ; sinon demander.
- Ne pas déduire la nationalité ou le genre d'un nom.
- Sur Instagram ou YouTube : regarder seulement, sans liker, suivre, commenter ni ouvrir les stories d'autres personnes. S'arrêter si le site bloque.

## Erreurs fréquentes

| Erreur | À faire |
|---|---|
| Juger une vidéo à 2 ou 3 images/s | 30 images/s sur chaque grosse vrille |
| Compter le demi-tour de l'élan ou de la réception | Départ après le décollage, reste ignoré |
| Reprendre « 4 dubs » d'une ancienne note | Recompter |
| Comparer une personne vue finement à une autre vue vite | Même précision pour toutes |
| « Je n'ai pas trouvé » devenu « ne sait pas le faire » | Dire ce qui a été regardé |
| Lancer plusieurs agents sur le même navigateur | Un seul par compte ; les autres sur des fichiers locaux |
