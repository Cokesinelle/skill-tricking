# Skill tricking pour Claude

Aide Claude à analyser des vidéos de tricking : compter les vrilles image par image, nommer les figures et les set ups, retrouver une figure dans plein de vidéos, comparer des niveaux.

Règles de tricking données par Cedric, trickster. Vocabulaire complété avec la [Tricktionary de Loopkicks](https://www.loopkickstricking.com/tricktionary).

## Installer

**Claude Code** :

```
/plugin marketplace add Cokesinelle/skill-tricking
/plugin install tricking@cedric-tricking
```

**Appli Claude ou claude.ai** : mets le dossier `plugins/tricking/skills/analyse-tricking` dans un zip, puis ajoute-le dans les réglages, partie Skills.

Pour lire des vidéos sur ton PC, il faut aussi Python 3.9 ou plus récent et ffmpeg.

## Essayer

- « Combien de vrilles sur ce clip ? »
- « C'est quoi le set up avant le triple ? »
- « Retrouve mon b-twist → triple cork dans ce dossier. »

## Limites

Il peut se tromper, surtout entre cork et dub quand le torse est caché. Il doit alors dire « probable » ou « indécis ». Corrige-le : chaque correction sert à améliorer les règles.

## Contenu

- [La méthode](plugins/tricking/skills/analyse-tricking/SKILL.md)
- [Les règles pour nommer les figures](plugins/tricking/skills/analyse-tricking/references/regles.md)
- [Le catalogue : 53 tricks, stances, transitions et variations](plugins/tricking/skills/analyse-tricking/references/tricks.md)
- [Le barème de niveau](plugins/tricking/skills/analyse-tricking/references/bareme.md)
- [Le script qui fait les planches d'images](plugins/tricking/skills/analyse-tricking/scripts/planche.py)
