# Chapter 4 — Answer keys

Answer keys for Exercises 4.1 and 4.2 and for Project 2 (“Scenes and sources: building a layout”). CC BY 4.0 license.

The figures quoted were noted on the author's computer: MacBook Pro M1 Pro, macOS 26.6.2, OBS Studio 33.0.3.

---

## Project 2 — A presentation in four scenes

**Expected state:** five scenes, in this order: Welcome, Screen, Screen with speaker, End, Branding.

| Scene | Items, from foreground to background |
|---|---|
| Branding | Logo (reduced to one third, top right) |
| Welcome | Title “Thursday workshop”; Logo (reference, on the left); Welcome background (locking recommended) |
| Screen | Branding (nested scene, locked); Demo capture (full canvas); Background colour |
| Screen with speaker | Branding (locked); Lower third (group: Name, Speaker); Demo capture (reference, reduced); Background colour (reference) |
| End | Logo (reference, centered); Thank you; End background |

Speaker: position X 1420, Y 252; crop 340 px on the left and right; audio muted.

**Checking:** click each scene and compare it with Figure 4.11 in the book. Move the logo in Branding: it must move in Screen and in Screen with speaker, not in Welcome or End (those are references to the same source, but different items).

**The supplied collection** (`collections/en/ch04-projet-02-construire.json`) contains paths to be completed. Prepare it from the companion folder:

```bash
python3 scripts/generer_collections.py GROUPE-B PRJ-02 --langues en --medias "$PWD/medias" --sortie a-importer
```

Then use the Scene Collection › Import menu, choose the file produced, `a-importer/PRJ-02.json`, open the properties of “Demo capture” and choose the demo window. Without this step, the two screen scenes show an empty picture.

| Finding | Likely cause | Fix |
|---|---|---|
| The logo moves in only one scene | Logo added twice, instead of Branding | Replace it with the Branding scene |
| Missing media on import | Media folder moved | Choose each file again, or reinstall the resources |
| Empty screen | Demo window not chosen, or closed | Open it, then choose it again |

---

## Exercise 4.1 — Reproduce a target image

**Exact values** (file `medias/CH04/image-cible.fr.json`, 1920 × 1080 canvas):

| Item | Position (X, Y) | Scale | Crop |
|---|---|---|---|
| End background | 0, 0 | 1 | — |
| Slide (`diapo-2.png`) | 60, 60 | 0.6 | — |
| Speaker | 1290, 60 | 0.95 | 340 px on the left and right |
| Logo | 60, 800 | 0.4 | — |
| “Your name” text | 1290, 780 | 1 | — |

**Checking:** open `image-cible.fr.png` next to your preview; each edge must fall on the same grid line, to within 20 px. The transform window shows the values of your item: compare them with the table.

---

## Exercise 4.2 — From copy to reference

**What you should see:** after you change the original source, the item pasted as a reference shows the new text; the duplicate copy (“Thank you 2”) keeps the old one: it is a different source.

**Expected final state:** delete “Thank you 2” (trash icon in the Sources dock), then paste as a reference again: a single “Thank you” source, visible in End and in Welcome. In the Add Source › Text menu, the list of existing sources must no longer show “Thank you 2.”
