# Kapitel 2 – Lösung

Lösung der Übung 2.1 aus Kapitel 2 („OBS Studio installieren und Berechtigungen erteilen“). Lizenz CC BY 4.0.

---

## Übung 2.1 – Der Erfassungsbogen Ihrer Installation

Es gibt keinen einzigen „richtigen“ Wert: Der Bogen beschreibt **Ihren** Computer. Hier die Angaben des Autors, auf einem MacBook Pro M1 Pro, und was bei Ihnen zutreffen muss.

| Zu erfassen | Angabe des Autors | Was bei Ihnen zutreffen muss |
|---|---|---|
| OBS-Version | 33.0.3 (64 bit) | 33.0.3 oder neuer |
| System | macOS 26.6.2 | macOS 13 oder neuer; Windows 10 oder 11, 64 Bit; Linux mit Flatpak oder Ubuntu 26.04 |
| Installierte Datei | `OBS-Studio-33.0.3-macOS-Apple.dmg` | Die Datei, die zu Ihrem System und Ihrem Prozessor passt |
| Prüfsumme geprüft | Ja: identisch mit der der GitHub-Veröffentlichung | „Ja“ oder „nicht geprüft“: Die Prüfung ist optional |
| Berechtigungen (Mac) | Bildschirm, Kamera, Mikrofon: ja; Eingabeüberwachung: nein | **Bildschirmaufnahme: ja**. Die anderen je nach Bedarf |
| Einstellungen des Assistenten | Apple H.264, hohe Qualität, 1920 × 1080, 60 FPS | Ihre eigenen; sie können abweichen |

**Prüfungen:**

- **Prüfsumme**, auf dem Mac: `shasum -a 256 ~/Downloads/NOM-DU-FICHIER.dmg`. Unter Windows, in PowerShell: `Get-FileHash NOM-DU-FICHIER.exe`. Die 64 Zeichen müssen mit denen auf der Veröffentlichungsseite übereinstimmen.
- **Berechtigung für den Bildschirm** (Mac): Fügen Sie eine Bildschirmaufnahme hinzu (Kapitel 3). Bleibt die Vorschau schwarz, fehlt die Berechtigung.

**Häufige Fehler im Bogen:** die Versionsnummer von macOS statt der von OBS eintragen; „33“ statt „33.0.3“ eintragen (in einem Forum zählt die vollständige Nummer).
