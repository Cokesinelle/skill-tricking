# Plugin tricking pour Claude Code

Aide Claude à analyser des vidéos de tricking : compter les vrilles image par image, nommer les figures et les set ups, comparer des tricksters sur leur niveau pur.

## Contenu

- `skills/analyse-tricking/SKILL.md` : la méthode
- `skills/analyse-tricking/references/regles.md` : les règles pour nommer les figures
- `skills/analyse-tricking/references/tricks.md` : 52 tricks avec appel, jambe qui frappe et arrivée, plus les stances, transitions et variations
- `skills/analyse-tricking/references/bareme.md` : le barème de classement
- `skills/analyse-tricking/scripts/planche.py` : transforme un passage de vidéo en planches d'images horodatées

## Besoin de

- Python 3.9 ou plus récent
- ffmpeg et ffprobe, dans le PATH ou dans un dossier indiqué par la variable `FFMPEG_DIR`

## Installer

Dans Claude Code, avec le chemin du dossier qui contient `.claude-plugin/marketplace.json` :

```
/plugin marketplace add <chemin du dossier tricking-plugin>
/plugin install tricking@cedric-tricking
```

## Utiliser

Demande par exemple : « combien de vrilles sur ce clip ? », « c'est quoi son set up avant le triple ? » ou « classe ces deux tricksters ».

Les vidéos restent à leurs auteurs : ne publie pas d'extraits sans leur accord.

Référence de vocabulaire : [Loopkicks Tricktionary](https://www.loopkickstricking.com/tricktionary).
