# Les profils du compagnon

Neuf profils, dans `profils/<langue>/` : seul leur nom change d'une langue à l'autre. Importez le **dossier** d'un profil
(menu **Profil › Importer...**), puis choisissez-le dans le menu **Profil**.

Ce sont des points de départ mesurés sous macOS (Apple Silicon), pas des réglages universels : vérifiez toujours le premier
fichier (`scripts/verifier_enregistrement.py`). Les variantes **x264** existent sur Windows, macOS et Linux ; les variantes
**Apple** ne servent que sur un Mac. Aucun profil ne contient de dossier d'enregistrement ni de vraie clé de diffusion.

## Pas à pas — Tutoriel 1080p30 (x264)

Dossier : `PAP_Tutoriel_1080p30_x264`. Chapitres : 03, 08, 11.

| Réglage | Valeur |
|---|---|
| Objectif | Démonstration logicielle, diaporama, capture d'écran calme |
| Systèmes | Windows, macOS, Linux |
| Définition, cadence | 1920 × 1080, 30 i/s |
| Mode de sortie | Avancé |
| Encodeur d'enregistrement | x264 (logiciel), préréglage veryfast |
| Contrôle du débit | CRF 20 ; image clé toutes les 2 s |
| Format | Matroska (.mkv) |
| Pistes audio enregistrées | 1 |
| Matériel | un processeur récent ; x264 ménage la qualité plus que le processeur |
| Audio | encodeur audio par défaut du système (AAC) |
| Essai | réussi sur macOS (Mac à puce Apple), OBS 33.0.3 : enregistrement, aucune image perdue |

## Pas à pas — Tutoriel 1080p30 (Apple)

Dossier : `PAP_Tutoriel_1080p30_Apple`. Chapitres : 03, 08, 11.

| Réglage | Valeur |
|---|---|
| Objectif | Même usage, encodeur matériel du Mac : processeur ménagé |
| Systèmes | macOS |
| Définition, cadence | 1920 × 1080, 30 i/s |
| Mode de sortie | Avancé |
| Encodeur d'enregistrement | Apple VT H264 (matériel) |
| Contrôle du débit | qualité 65 (CRF) ; image clé toutes les 2 s |
| Format | MOV hybride (.mov) |
| Pistes audio enregistrées | 1 |
| Matériel | un Mac avec puce Apple (essayé) ; un Mac Intel récent devrait convenir |
| Audio | encodeur audio par défaut du système (AAC) |
| Essai | réussi sur macOS (Mac à puce Apple), OBS 33.0.3 : enregistrement, aucune image perdue |
| Sans Mac | `PAP_Tutoriel_1080p30_x264` |

## Pas à pas — Mouvement 1080p60 (Apple)

Dossier : `PAP_Mouvement_1080p60_Apple`. Chapitres : 08.

| Réglage | Valeur |
|---|---|
| Objectif | Mouvement rapide (jeu, défilement continu) : 60 images par seconde |
| Systèmes | macOS |
| Définition, cadence | 1920 × 1080, 60 i/s |
| Mode de sortie | Avancé |
| Encodeur d'enregistrement | Apple VT H264 (matériel) |
| Contrôle du débit | CBR 8000 kbit/s ; image clé toutes les 2 s |
| Format | MOV hybride (.mov) |
| Pistes audio enregistrées | 1 |
| Matériel | un Mac avec puce Apple (essayé) ; un Mac Intel récent devrait convenir |
| Audio | encodeur audio par défaut du système (AAC) |
| Essai | réussi sur macOS (Mac à puce Apple), OBS 33.0.3 : enregistrement, aucune image perdue |
| Sans Mac | `PAP_Mouvement_1080p60_x264` |

## Pas à pas — Mouvement 1080p60 (x264)

Dossier : `PAP_Mouvement_1080p60_x264`. Chapitres : 08.

| Réglage | Valeur |
|---|---|
| Objectif | Mouvement rapide sans encodeur matériel ; demande un processeur puissant |
| Systèmes | Windows, macOS, Linux |
| Définition, cadence | 1920 × 1080, 60 i/s |
| Mode de sortie | Avancé |
| Encodeur d'enregistrement | x264 (logiciel), préréglage veryfast |
| Contrôle du débit | CBR 8000 kbit/s ; image clé toutes les 2 s |
| Format | Matroska (.mkv) |
| Pistes audio enregistrées | 1 |
| Matériel | un processeur récent : x264 en 1080p60 est exigeant (surveillez les images perdues dans la barre d'état d'OBS) |
| Audio | encodeur audio par défaut du système (AAC) |
| Essai | réussi sur macOS (Mac à puce Apple), OBS 33.0.3 : enregistrement, aucune image perdue |

## Pas à pas — Pistes séparées (x264)

Dossier : `PAP_Pistes_separees_x264`. Chapitres : 08.

| Réglage | Valeur |
|---|---|
| Objectif | Projet 5 : mélange, voix et musique sur trois pistes |
| Systèmes | Windows, macOS, Linux |
| Définition, cadence | 1920 × 1080, 30 i/s |
| Mode de sortie | Avancé |
| Encodeur d'enregistrement | x264 (logiciel), préréglage veryfast |
| Contrôle du débit | CRF 20 ; image clé toutes les 2 s |
| Format | Matroska (.mkv) |
| Pistes audio enregistrées | 1, 2, 3 |
| Matériel | un processeur récent ; x264 ménage la qualité plus que le processeur |
| Audio | encodeur audio par défaut du système (AAC) |
| Essai | réussi sur macOS (Mac à puce Apple), OBS 33.0.3 : enregistrement, aucune image perdue |

## Pas à pas — Émission 4 pistes (Apple)

Dossier : `PAP_Emission_4pistes_Apple`. Chapitres : 16.

| Réglage | Valeur |
|---|---|
| Objectif | Projet 10 : émission enregistrée sur quatre pistes (mélange, présentatrice, invité, musique) |
| Systèmes | macOS |
| Définition, cadence | 1920 × 1080, 30 i/s |
| Mode de sortie | Avancé |
| Encodeur d'enregistrement | Apple VT H264 (matériel) |
| Contrôle du débit | CBR 8000 kbit/s ; image clé toutes les 2 s |
| Format | MOV hybride (.mov) |
| Pistes audio enregistrées | 1, 2, 3, 4 |
| Matériel | un Mac avec puce Apple (essayé) ; un Mac Intel récent devrait convenir |
| Audio | encodeur audio par défaut du système (AAC) |
| Essai | réussi sur macOS (Mac à puce Apple), OBS 33.0.3 : enregistrement, aucune image perdue |
| Sans Mac | `PAP_Emission_4pistes_x264` |

## Pas à pas — Émission 4 pistes (x264)

Dossier : `PAP_Emission_4pistes_x264`. Chapitres : 16.

| Réglage | Valeur |
|---|---|
| Objectif | Projet 10 sans encodeur matériel |
| Systèmes | Windows, macOS, Linux |
| Définition, cadence | 1920 × 1080, 30 i/s |
| Mode de sortie | Avancé |
| Encodeur d'enregistrement | x264 (logiciel), préréglage veryfast |
| Contrôle du débit | CBR 8000 kbit/s ; image clé toutes les 2 s |
| Format | Matroska (.mkv) |
| Pistes audio enregistrées | 1, 2, 3, 4 |
| Matériel | un processeur récent : x264 en 1080p60 est exigeant (surveillez les images perdues dans la barre d'état d'OBS) |
| Audio | encodeur audio par défaut du système (AAC) |
| Essai | réussi sur macOS (Mac à puce Apple), OBS 33.0.3 : enregistrement, aucune image perdue |

## Pas à pas — Direct local (Apple)

Dossier : `PAP_Direct_local_Apple`. Chapitres : 12, 13, 16.

| Réglage | Valeur |
|---|---|
| Objectif | Projet 8 : répétition d'un direct vers le serveur local du livre, 4 000 kbit/s, mode de sortie simple |
| Systèmes | macOS |
| Définition, cadence | 1920 × 1080, 30 i/s |
| Mode de sortie | Simple |
| Encodeur | Apple H.264 (matériel) |
| Débit | 4000 kbit/s (vidéo), 160 kbit/s (audio) |
| Enregistrement | même qualité que le direct, MOV hybride (.mov) |
| Service | Personnalisé, `rtmp://127.0.0.1:1935/livre`, clé fictive `livre-obs-test` |
| Matériel | un Mac avec puce Apple (essayé) ; un Mac Intel récent devrait convenir |
| Audio | encodeur audio par défaut du système (AAC) |
| Essai | réussi sur macOS (Mac à puce Apple), OBS 33.0.3 : enregistrement, aucune image perdue |
| Sans Mac | `PAP_Direct_local_x264` |

## Pas à pas — Direct local (x264)

Dossier : `PAP_Direct_local_x264`. Chapitres : 12, 13, 16.

| Réglage | Valeur |
|---|---|
| Objectif | Même répétition sans encodeur matériel ; mode de sortie avancé, pour fixer une image clé toutes les 2 s |
| Systèmes | Windows, macOS, Linux |
| Définition, cadence | 1920 × 1080, 30 i/s |
| Mode de sortie | Avancé |
| Encodeur d'enregistrement | x264 (logiciel), préréglage veryfast |
| Contrôle du débit | CRF 20 ; image clé toutes les 2 s |
| Format | Matroska (.mkv) |
| Pistes audio enregistrées | 1 |
| Direct | x264 (logiciel), CBR 4000 kbit/s, image clé 2 s, audio 160 kbit/s |
| Service | Personnalisé, `rtmp://127.0.0.1:1935/livre`, clé fictive `livre-obs-test` |
| Matériel | un processeur récent ; x264 ménage la qualité plus que le processeur |
| Audio | encodeur audio par défaut du système (AAC) |
| Essai | réussi sur macOS (Mac à puce Apple), OBS 33.0.3 : enregistrement et direct local, aucune image perdue |

## Si un encodeur manque

Si OBS signale un encodeur absent, gardez le profil et changez seulement l'encodeur dans l'onglet « Sortie » des paramètres :
x264 existe partout ; sur un PC, un encodeur matériel (NVIDIA NVENC, AMD, Intel QuickSync) ménage le processeur
(d'après la documentation). Puis vérifiez le premier fichier.
