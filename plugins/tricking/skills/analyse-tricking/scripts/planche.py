"""Transforme un passage de video en planches d'images horodatees.

Exemples :
  python planche.py video.mp4 --apercu --sortie dossier
  python planche.py video.mp4 --debut 4:51 --duree 1.2 --sortie dossier
  python planche.py video.mp4 --debut 4:51 --duree 1.2 --cadre 0.5:0.6:0.25:0.2 --sortie dossier

--cadre largeur:hauteur:x:y, en fractions de l'image (0 a 1), pour zoomer sur la personne.
Besoin de ffmpeg et ffprobe : dans le PATH, ou --ffmpeg <dossier>, ou variable FFMPEG_DIR.
"""
import argparse
import glob
import os
import shutil
import subprocess
import sys
from pathlib import Path


def trouver(nom, dossier):
    for d in (dossier, os.environ.get("FFMPEG_DIR")):
        if d:
            for candidat in (Path(d) / nom, Path(d) / (nom + ".exe")):
                if candidat.is_file():
                    return str(candidat)
    chemin = shutil.which(nom)
    if not chemin:
        sys.exit(f"{nom} introuvable : ajoute-le au PATH ou donne --ffmpeg <dossier>")
    return chemin


def secondes(texte):
    total = 0.0
    for morceau in str(texte).split(":"):
        total = total * 60 + float(morceau)
    return total


def infos(ffprobe, video):
    sortie = subprocess.run(
        [ffprobe, "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=avg_frame_rate:format=duration",
         "-of", "default=noprint_wrappers=1", str(video)],
        capture_output=True, text=True, check=True).stdout
    champs = dict(l.split("=", 1) for l in sortie.splitlines() if "=" in l)
    num, den = champs["avg_frame_rate"].split("/")
    return float(num) / float(den), float(champs["duration"])


def police():
    for p in ("C:/Windows/Fonts/arial.ttf",
              "/System/Library/Fonts/Supplemental/Arial.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(p).is_file():
            return "fontfile='" + p.replace(":", "\\:") + "':"
    return ""


def main():
    a = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("video", type=Path)
    a.add_argument("--debut", default="0", help="secondes ou m:ss")
    a.add_argument("--duree", type=float, help="secondes (defaut : jusqu'a la fin)")
    a.add_argument("--apercu", action="store_true", help="6 images/s, pour reperer les passages")
    a.add_argument("--ips", type=float, help="images par seconde (defaut : 30, ou celles de la video)")
    a.add_argument("--cadre", help="largeur:hauteur:x:y en fractions")
    a.add_argument("--cadre-fin", help="x:y du cadre a la fin du passage : il glisse de --cadre jusque-la")
    a.add_argument("--clair", action="store_true", help="eclaircit l'image (haut sombre, contre-jour)")
    a.add_argument("--largeur", type=int, help="largeur d'une vignette en pixels")
    a.add_argument("--colonnes", type=int)
    a.add_argument("--lignes", type=int, default=4)
    a.add_argument("--sortie", type=Path, required=True)
    a.add_argument("--ffmpeg", help="dossier de ffmpeg et ffprobe")
    o = a.parse_args()

    if not o.video.is_file():
        sys.exit(f"video introuvable : {o.video}")
    ffmpeg, ffprobe = trouver("ffmpeg", o.ffmpeg), trouver("ffprobe", o.ffmpeg)
    ips_video, total = infos(ffprobe, o.video)
    debut = secondes(o.debut)
    duree = min(o.duree or total, total - debut)
    if duree <= 0:
        sys.exit(f"debut apres la fin de la video ({total:.2f} s)")

    ips = o.ips or (6 if o.apercu else min(30, ips_video))
    if ips > ips_video:
        ips = ips_video
    largeur = o.largeur or (320 if o.apercu else 420)
    colonnes = o.colonnes or (6 if o.apercu else 6)

    filtres = [f"fps={ips:.4f}"]
    if o.cadre:
        l, h, x, y = (float(v) for v in o.cadre.split(":"))
        if not (0 < l <= 1 and 0 < h <= 1 and x >= 0 and y >= 0 and x + l <= 1.001 and y + h <= 1.001):
            sys.exit("--cadre : fractions entre 0 et 1, sans depasser l'image")
        x2, y2 = (float(v) for v in o.cadre_fin.split(":")) if o.cadre_fin else (x, y)
        if x2 < 0 or y2 < 0 or x2 + l > 1.001 or y2 + h > 1.001:
            sys.exit("--cadre-fin : le cadre sort de l'image")
        filtres.append(f"crop=iw*{l}:ih*{h}:iw*({x}+({x2 - x:.4f})*t/{duree:.3f}):ih*({y}+({y2 - y:.4f})*t/{duree:.3f})")
    elif o.cadre_fin:
        sys.exit("--cadre-fin demande aussi --cadre")
    if o.clair:
        filtres.append("eq=gamma=1.8:contrast=1.1")
    filtres += [
        f"scale={largeur}:-2:flags=lanczos",
        f"drawtext={police()}text='%{{pts\\:hms\\:{debut:.3f}}}':x=4:y=4:"
        "fontsize=18:fontcolor=yellow:box=1:boxcolor=black",
        f"tile={colonnes}x{o.lignes}:padding=3:color=red",
    ]
    o.sortie.mkdir(parents=True, exist_ok=True)
    base = f"{o.video.stem}_{debut:.2f}s_{'apercu' if o.apercu else 'fin'}".replace("%", "_")
    if o.cadre:
        base += "_" + "-".join(o.cadre.split(":"))
    for ancienne in o.sortie.glob(glob.escape(base) + "_[0-9][0-9].jpg"):
        ancienne.unlink()  # pages d'un passage precedent au meme debut
    subprocess.run(
        [ffmpeg, "-y", "-v", "error", "-ss", f"{debut:.3f}", "-t", f"{duree:.3f}",
         "-i", str(o.video), "-an", "-vf", ",".join(filtres), "-fps_mode", "passthrough",
         "-q:v", "2", str(o.sortie / f"{base}_%02d.jpg")], check=True)

    print(f"video : {ips_video:.2f} images/s, {total:.2f} s ; planche : {ips:.2f} images/s")
    for f in sorted(o.sortie.glob(glob.escape(base) + "_[0-9][0-9].jpg")):
        print(f)


if __name__ == "__main__":
    main()
