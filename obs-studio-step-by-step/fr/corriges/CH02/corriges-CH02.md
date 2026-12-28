# Chapitre 2 — Corrigé

Corrigé de l'exercice 2.1 du chapitre 2 (« Installer OBS Studio et accorder les autorisations »). Licence CC BY 4.0.

---

## Exercice 2.1 — Le relevé de votre installation

Il n'y a pas de « bonne » valeur unique : la fiche décrit **votre** ordinateur. Voici le relevé de l'auteur, sur un MacBook Pro M1 Pro, et ce qui doit être vrai chez vous.

| À relever | Relevé de l'auteur | Ce qui doit être vrai chez vous |
|---|---|---|
| Version d'OBS | 33.0.3 (64 bit) | 33.0.3 ou plus récente |
| Système | macOS 26.6.2 | macOS 13 ou plus récent ; Windows 10 ou 11 64 bits ; Linux avec Flatpak ou Ubuntu 26.04 |
| Fichier installé | `OBS-Studio-33.0.3-macOS-Apple.dmg` | Le fichier qui correspond à votre système et à votre processeur |
| Empreinte vérifiée | Oui : identique à celle de la publication GitHub | « Oui », ou « non vérifiée » : la vérification est facultative |
| Autorisations (Mac) | Écran, caméra, micro : oui ; surveillance de l'entrée : non | **Enregistrement de l'écran : oui**. Les autres selon vos besoins |
| Réglages de l'assistant | Apple H.264, haute qualité, 1920 × 1080, 60 i/s | Les vôtres ; ils peuvent différer |

**Vérifications :**

- **Empreinte**, sur Mac : `shasum -a 256 ~/Downloads/NOM-DU-FICHIER.dmg`. Sous Windows, dans PowerShell : `Get-FileHash NOM-DU-FICHIER.exe`. Les 64 caractères doivent être identiques à ceux de la page de publication.
- **Autorisation d'écran** (Mac) : ajoutez une capture d'écran (chapitre 3). Si l'aperçu reste noir, l'autorisation manque.

**Erreurs fréquentes dans la fiche :** noter le numéro de version de macOS à la place de celui d'OBS ; noter « 33 » au lieu de « 33.0.3 » (sur un forum, le numéro complet compte).
