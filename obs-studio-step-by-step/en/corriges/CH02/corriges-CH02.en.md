# Chapter 2 — Answer key

Answer key for Exercise 2.1 in Chapter 2 (“Installing OBS Studio and granting permissions”). CC BY 4.0 license.

---

## Exercise 2.1 — Your installation record

There is no single “right” value: the sheet describes **your** computer. Here is the author's record, on a MacBook Pro M1 Pro, and what must be true on yours.

| To record | Author's record | What must be true on yours |
|---|---|---|
| OBS version | 33.0.3 (64 bit) | 33.0.3 or later |
| System | macOS 26.6.2 | macOS 13 or later; 64-bit Windows 10 or 11; Linux with Flatpak or Ubuntu 26.04 |
| Installed file | `OBS-Studio-33.0.3-macOS-Apple.dmg` | The file that matches your system and your processor |
| Checksum verified | Yes: identical to the one in the GitHub release | “Yes,” or “not verified”: verification is optional |
| Permissions (Mac) | Screen, camera, microphone: yes; input monitoring: no | **Screen recording: yes**. The others as you need them |
| Wizard settings | Apple H.264, high quality, 1920 × 1080, 60 fps | Yours; they may differ |

**Checks:**

- **Checksum**, on a Mac: `shasum -a 256 ~/Downloads/FILE-NAME.dmg`. On Windows, in PowerShell: `Get-FileHash FILE-NAME.exe`. The 64 characters must be identical to those on the release page.
- **Screen permission** (Mac): add a screen capture (Chapter 3). If the preview stays black, the permission is missing.

**Common mistakes on the sheet:** writing down the macOS version number instead of the OBS one; writing “33” instead of “33.0.3” (on a forum, the full number matters).
