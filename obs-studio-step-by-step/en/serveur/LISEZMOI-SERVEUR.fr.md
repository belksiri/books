# Le serveur de diffusion local (chapitre 12)

Pour répéter un direct sans compte ni Internet, OBS diffuse vers **votre propre ordinateur**. Le serveur est **MediaMTX**, un logiciel libre (licence MIT) en un seul fichier, sans installation. Ce dossier fournit sa configuration, `mediamtx-livre.yml` ; MediaMTX lui-même **n'est pas fourni**.

## Ce que fait la configuration

- Un seul protocole, **RTMP**, sur l'adresse **127.0.0.1** port **1935** : seul votre ordinateur peut s'y connecter ; aucun autre ordinateur, ni Internet.
- Tous les autres services de MediaMTX sont coupés : RTSP, HLS, WebRTC, SRT, interface web, API.
- Un seul chemin accepté : `livre/livre-obs-test`. Une autre clé de stream est refusée.
- La clé `livre-obs-test` est **fictive** : elle sert d'exemple et ne protège rien. N'utilisez jamais ici une vraie clé de plateforme.

## 1. Obtenir MediaMTX

Téléchargez l'archive de votre système depuis la page officielle des versions, <https://github.com/bluenviron/mediamtx/releases>. Le livre a été essayé avec **MediaMTX 1.23.0** sous macOS (Apple Silicon : archive `darwin_arm64`). Décompressez-la, puis placez le programme `mediamtx` (`mediamtx.exe` sous Windows) dans ce dossier `serveur/`, à côté de `mediamtx-livre.yml`.

## 2. Lancer le serveur

```bash
cd serveur
./mediamtx mediamtx-livre.yml          # Windows : mediamtx.exe mediamtx-livre.yml
```

Laissez la fenêtre ouverte : le serveur y écrit ce qu'il reçoit. Il annonce qu'il écoute sur `127.0.0.1:1935`.

- **macOS :** au premier lancement, macOS peut refuser d'ouvrir un programme téléchargé. Ouvrez **Réglages du système › Confidentialité et sécurité** et autorisez-le explicitement, ou ne poursuivez pas. Ne désactivez aucune protection du système.
- **Pare-feu :** si votre système demande d'autoriser les connexions entrantes, **refusez** : le serveur n'en a pas besoin, puisqu'il ne sert que votre ordinateur.

## 3. Régler OBS

Dans OBS, bouton « Paramètres », onglet « Stream (flux) » :

| Réglage | Valeur |
|---|---|
| Service | Personnalisé... |
| Serveur | `rtmp://127.0.0.1:1935/livre` |
| Clé de stream | `livre-obs-test` |

Cliquez sur « Ok ». Les profils « Pas à pas — Direct local » (`profils/<langue>/PAP_Direct_local_x264` ou `_Apple`) contiennent déjà ce service : importez-en un au lieu de le régler à la main.

## 4. Diffuser et regarder

1. Dans OBS, cliquez sur « Commencer le streaming ». Le bouton devient « Arrêter le streaming » et le terminal de MediaMTX écrit qu'un flux est publié sur `livre/livre-obs-test`.
2. Regardez le direct (FFmpeg) :

   ```bash
   ffplay -an rtmp://127.0.0.1:1935/livre/livre-obs-test
   ```

   L'option `-an` coupe le son du lecteur, pour éviter un écho si OBS capte le son de l'ordinateur.

## 5. Vérifier

Depuis la racine du compagnon :

```bash
python3 scripts/verifier_direct.py rtmp://127.0.0.1:1935/livre/livre-obs-test --duree 60 --definition 1920x1080 --ips 30 --debit 3500 4500
```

Le vérificateur reçoit le flux pendant 60 s comme un spectateur, puis contrôle la définition, la cadence, le débit, les images clés, les coupures et le son. Il affiche « RÉUSSI » ou ce qui ne va pas. Pour mesurer la latence, lancez `python3 scripts/horloge.py` et suivez le chapitre 12.

## 6. Arrêter

1. Dans OBS : « Arrêter le streaming ».
2. Dans la fenêtre du serveur : **Ctrl+C**. Le serveur s'arrête ; plus rien n'écoute sur le port 1935.

Pour une répétition seulement, lancez le serveur juste avant et arrêtez-le juste après.

## Erreurs fréquentes

| Symptôme | Cause | Que faire |
|---|---|---|
| OBS : échec de la connexion | MediaMTX n'est pas lancé, ou adresse mal tapée | Étape 2 ; recopiez `rtmp://127.0.0.1:1935/livre` |
| Le terminal de MediaMTX refuse la publication | Clé mal tapée (une espace en trop suffit) | Recopiez `livre-obs-test` |
| `address already in use` au lancement | Un autre programme utilise déjà le port 1935, ou un serveur est déjà lancé | Fermez l'autre serveur ; un seul à la fois |
| Le lecteur attend sans rien afficher | Le direct n'est pas lancé dans OBS | Étape 4 |
| `verifier_direct.py` : images clés « À REVOIR » | Intervalle d'images clés trop long | Réglez 2 s dans la sortie Stream (chapitre 12) |

## Ce qui a été essayé

Sous macOS 26 (Apple Silicon), avec OBS 33.0.3 et MediaMTX 1.23.0 : écoute sur 127.0.0.1:1935 seulement, clé fictive acceptée, autre clé refusée, directs de 15 à 280 s vérifiés. Windows et Linux : décrits d'après la documentation de MediaMTX.
