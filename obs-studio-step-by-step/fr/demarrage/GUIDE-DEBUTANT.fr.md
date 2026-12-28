# Guide du débutant : installer et utiliser le compagnon

Ce guide suppose seulement que vous savez ouvrir un dossier et lancer un programme. Il suit dix étapes ; chacune se termine par **Vérifier**, ce que vous devez voir avant de passer à la suite.

> **Systèmes.** Les vérifications pratiques ont été réalisées sous **macOS** (Apple Silicon) avec **OBS Studio 33.0.3** ; les indications pour Windows et Linux s'appuient sur la documentation officielle et le code source d'OBS.

## Étape 1 — Obtenir les ressources

Le compagnon existe sous deux formes :

- **le compagnon complet** (`obs-studio-pas-a-pas-compagnon.zip`) : tous les chapitres, toutes les langues ;
- **un dossier par projet** (`obs-studio-pas-a-pas-projet-01.zip` à `-projet-10.zip`) : un projet seul, avec ses médias, importable dans OBS sans Python.

L'adresse de téléchargement est indiquée au début du livre. Le fichier `SHA256SUMS.txt`, publié à côté des archives, permet de vérifier qu'une archive est intacte :

```bash
shasum -a 256 -c SHA256SUMS.txt                 # macOS, Linux
certutil -hashfile obs-studio-pas-a-pas-compagnon.zip SHA256    # Windows : comparez au fichier
```

**Vérifier :** la commande affiche `OK` pour l'archive téléchargée.

## Étape 2 — Décompresser

Double-cliquez sur l'archive (macOS, Windows) ou lancez `unzip obs-studio-pas-a-pas-compagnon.zip` (Linux). Rangez le dossier obtenu **à un endroit définitif**, par exemple dans vos Documents : les collections retiennent l'emplacement des médias.

Évitez un dossier synchronisé dont les fichiers ne sont pas toujours présents sur le disque (stockage « à la demande ») : OBS ne pourrait pas lire les médias.

**Vérifier :** le dossier contient `LISEZMOI.md`, `collections`, `medias`, `profils` et `scripts`.

## Étape 3 — Installer OBS Studio

Installez OBS Studio depuis son site officiel, <https://obsproject.com>. Le livre décrit la version **33.0.3**. Le chapitre 2 détaille l'installation, le premier lancement et les autorisations de macOS.

**Vérifier :** la barre de titre de la fenêtre d'OBS commence par « OBS 33.0.3 ».

## Étape 4 — Installer la police DejaVu Sans

Les textes des collections utilisent la police libre **DejaVu Sans**. Sans elle, dans notre essai sous macOS, OBS n'affiche **rien** : les titres restent vides.

1. Téléchargez la police sur le site du projet DejaVu, <https://dejavu-fonts.github.io>. Il suffit des fichiers `DejaVuSans.ttf` et `DejaVuSans-Bold.ttf`.
2. Installez-les :
   - **macOS** : double-cliquez sur chaque fichier, puis cliquez sur « Installer » dans le Livre des polices ;
   - **Windows** : clic droit sur chaque fichier › « Installer » ;
   - **Linux** : elle est souvent déjà présente (paquet `fonts-dejavu-core` sous Debian et Ubuntu) ; sinon, copiez les fichiers dans `~/.local/share/fonts`.
3. Quittez OBS s'il est ouvert, puis relancez-le.

**Vérifier :** à l'étape 6, le titre « Atelier du jeudi » du projet 2 s'affiche.

## Étape 5 — Importer un profil

Un **profil** contient les réglages de sortie : définition, images par seconde, encodeur, format, pistes. Le dossier `profils/fr/` en propose neuf (`profils/en/`, `de/`, `es/` ou `nl/` pour les noms dans une autre langue).

1. Choisissez le profil : la variante **x264** fonctionne sur tous les systèmes ; la variante **Apple** utilise l'encodeur matériel du Mac et ne sert que sous macOS. Le tableau de `documentation/PROFILS.fr.md` donne l'usage de chacun.
2. Dans OBS : menu **Profil › Importer...**, puis choisissez le **dossier** du profil (par exemple `PAP_Tutoriel_1080p30_x264`), pas un fichier à l'intérieur.
3. Ouvrez-le : menu **Profil**, puis son nom (« Pas à pas — Tutoriel 1080p30 (x264) »).

Le profil ne contient pas de dossier d'enregistrement : OBS range les vidéos dans son dossier habituel (Vidéos ou Movies). Pour en choisir un autre : bouton « Paramètres », onglet « Sortie ».

**Vérifier :** l'onglet « Vidéo » des paramètres affiche 1920x1080 et la valeur d'images par seconde du profil.

## Étape 6 — Importer une collection de scènes

Une **collection** contient les scènes, les sources, les filtres et les transitions d'un exercice ou d'un projet. Trois méthodes, au choix ; toutes donnent le même résultat.

### Méthode A — avec Python (recommandée pour le compagnon complet)

```bash
cd obs-studio-pas-a-pas-compagnon
python3 scripts/installer_ressources.py --langue fr
```

Le script écrit dans `a-importer/collections/` une copie de chaque collection, qui pointe vers les médias de **votre** dossier. Il ne modifie pas OBS. Puis, dans OBS : menu **Collection de scènes › Importer...**, bouton « Parcourir... », choisissez un fichier de `a-importer/collections/`, puis « Importer ».

Python 3 est installé d'office sur la plupart des systèmes Linux ; sous macOS, la première commande `python3` propose d'installer les outils de développement d'Apple ; sous Windows, installez-le depuis <https://www.python.org>. `python3 scripts/installer_ressources.py --liste` affiche les collections disponibles.

### Méthode B — sans Python : le dossier d'un projet

Décompressez l'archive du projet, par exemple `obs-studio-pas-a-pas-projet-02.zip`. Dans OBS : **Collection de scènes › Importer...**, bouton « Parcourir... », choisissez le fichier `.json` de votre langue **à la racine de ce dossier** (par exemple `ch04-projet-02-construire.fr.json`), puis « Importer ».

Les médias sont désignés par des chemins qui commencent par `./medias/`. D'après le code de l'importateur d'OBS 33.0.3, ces chemins sont rattachés au dossier du fichier importé : OBS retrouve les médias sans autre réglage. Si vous déplacez ensuite le dossier, importez de nouveau.

### Méthode C — sans Python : le compagnon complet

1. Dans OBS : **Collection de scènes › Importer...**, « Parcourir... », un fichier de `collections/fr/`, puis « Importer ».
2. Ouvrez la collection dans le menu **Collection de scènes**. OBS affiche la fenêtre « Fichiers manquants » : les médias sont marqués « Manquant », parce que le fichier ne sait pas encore où est votre dossier.
3. Cliquez sur « Rechercher dans le dossier... », puis choisissez le dossier `medias` du compagnon. OBS cherche chaque fichier par son nom, dans le dossier et ses sous-dossiers.
4. Vérifiez que toutes les lignes sont passées à « Trouvé », puis cliquez sur « Appliquer ».

Une seule précaution : le fichier `voix-demo-30s.wav` existe dans `medias/CH06/` et dans `medias/CH08/`, avec deux contenus différents. Pour la collection du chapitre 8, choisissez directement le dossier `medias/CH08` à l'étape 3. Si la fenêtre ne s'ouvre pas d'elle-même, le menu **Collection de scènes › Vérifier les fichiers manquants** l'affiche.

**Vérifier (toutes méthodes) :** la collection apparaît dans le menu **Collection de scènes** avec son nom (« Pas à pas — Construire » pour le projet 2) ; ses scènes s'affichent ; aucune source n'est barrée ni vide, à part celles de l'étape 7.

## Étape 7 — Terminer les réglages qui dépendent de votre ordinateur

Une collection ne peut pas choisir pour vous une fenêtre de votre écran ni un périphérique. La fiche de chaque projet (`projets/projet-NN.fr.md`) dit quoi faire ; en résumé :

- **une capture de fenêtre** (« Capture de la démo », « Capture de l'application », « Horloge ») : ouvrez d'abord la fenêtre à capturer (page de démonstration, calculateur, horloge), puis choisissez-la dans les propriétés de la source ;
- **la caméra virtuelle** (« Retour », projet 6) : démarrez la caméra virtuelle, puis choisissez le périphérique « OBS Virtual Camera » dans les propriétés de la source.

Sous Windows et Linux, les captures de fenêtre de la collection utilisent la source de macOS, qui n'existe pas sur ces systèmes : elles restent vides. Ajoutez à la place la capture de fenêtre de votre système (chapitre 3).

**Vérifier :** l'aperçu d'OBS montre l'image attendue (comparez à la figure du livre).

## Étape 8 — Trouver les médias

Les médias sont dans `medias/`, un dossier par chapitre (`medias/CH05/`…). Le fichier `documentation/MEDIAS.fr.md` donne, pour chacun : description, durée, définition, taille, empreinte et projets qui l'utilisent. Tous sont des créations originales, libres (CC0 1.0) : vous pouvez les montrer dans vos propres vidéos.

**Vérifier :** `medias/CH08/demo-ch08-1080p60-20s.mp4` se lit dans un lecteur vidéo.

## Étape 9 — Faire un exercice et vérifier le résultat

1. Lisez l'exercice dans le livre, puis sa ligne dans `exercices/EXERCICES.fr.md` : ressources, critère de réussite, corrigé.
2. Faites l'exercice, puis lancez le vérificateur indiqué, depuis la racine du compagnon. Par exemple, au chapitre 3 :

   ```bash
   python3 scripts/verifier_enregistrement.py ~/Movies/MON-FICHIER.mov --duree-min 55
   ```

   Il affiche « RÉUSSI » ou explique ce qui manque. Il faut **FFmpeg** (`ffprobe`) : <https://ffmpeg.org> ; sous macOS, `brew install ffmpeg` si vous utilisez Homebrew.
3. Sans Python, contrôlez à la main le critère de réussite du livre : la plupart se vérifient à l'œil ou dans **Paramètres**.

**Vérifier :** le résultat correspond au critère de réussite de l'exercice.

## Étape 10 — Lire le corrigé

Les corrigés sont dans `corriges/CHnn/corriges-CHnn.md`, un fichier par chapitre. Chacun donne la démarche, le résultat attendu et les erreurs fréquentes. Lisez-le **après** avoir essayé : on apprend davantage d'une erreur trouvée soi-même. La collection fournie avec un projet est aussi un corrigé : ouvrez-la à côté de la vôtre pour comparer.

## Différences entre les systèmes

| Point | macOS (essayé) | Windows (d'après la documentation) | Linux (d'après la documentation) |
|---|---|---|---|
| Profils | x264 et Apple | x264 ; encodeurs matériels NVENC, AMF ou QuickSync selon la carte | x264 ; encodeurs matériels selon la carte et les pilotes |
| Capture de fenêtre | « Capture d'écran macOS », autorisation « Enregistrement de l'écran et des sons du système » | capture de fenêtre de Windows | capture d'écran PipeWire (Wayland) ou capture de fenêtre Xcomposite (X11) |
| Caméra virtuelle | extension système, à autoriser | intégrée | module `v4l2loopback` |
| Commande Python | `python3` | `py` ou `python` | `python3` |
| Activer l'environnement virtuel (chapitre 14) | `source .venv/bin/activate` | `.venv\Scripts\activate` | `source .venv/bin/activate` |

Les sources de Windows et de Linux sont décrites d'après le code source d'OBS 33.0.3 ; leur nom exact dans votre interface peut différer.

## En cas de problème

| Symptôme | Cause probable | Que faire |
|---|---|---|
| Les titres restent vides | DejaVu Sans absente | Étape 4, puis relancez OBS |
| Fenêtre « Fichiers manquants » | Collection importée sans Python (méthode C) ou dossier déplacé | « Rechercher dans le dossier... » › `medias` ; ou relancez `installer_ressources.py` et importez de nouveau |
| Une capture de fenêtre est noire | Fenêtre pas encore choisie, ou autorisation de capture refusée | Étape 7 ; chapitre 2 pour les autorisations de macOS |
| `python3 : commande introuvable` | Python non installé | Étape 6, méthode A ; ou méthodes B et C, sans Python |
| `ffprobe introuvable` | FFmpeg non installé | Étape 9 |
| Le profil n'apparaît pas | Fichier choisi au lieu du dossier | Étape 5 : choisissez le dossier du profil |

Le chapitre 15 du livre est consacré au dépannage ; `python3 scripts/verifier_collection.py COLLECTION.json` signale les chemins absolus, les fichiers manquants et les types de source inconnus d'une collection.
