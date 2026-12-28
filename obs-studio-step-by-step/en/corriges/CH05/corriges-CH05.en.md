# Chapter 5 — Answer keys

Answer keys for Exercises 5.1 and 5.2 (“Capturing screens, windows, applications and media”). CC BY 4.0 license.

---

## Exercise 5.1 — The invisible notification

**What you should see:** the banner appears on your screen, on top of the demo window; in the video, the window stays intact. With the “Display Capture” method, the banner appears in the video: delete that second file.

**Why:** window capture receives only the picture of the chosen window, even when another one passes in front of it.

**Author's note:** the test done for the book showed an unchanged window capture during the notification, but could not confirm, without photographing the screen, that the banner was actually visible. Your own test confirms it.

| Finding | Likely cause | Fix |
|---|---|---|
| No notification appears | A Focus is on, or notifications from Terminal are not allowed | System Settings › Notifications; or a test reminder |
| The notification is in the video | “Display Capture” method | “Window Capture” method |

---

## Exercise 5.2 — A title that changes on its own

**Settings:** Text (FreeType 2) source, Text input mode: From file; Text File: your copy of `titre.en.txt`.

**What you should see:** a few seconds after the file is saved, the title changes in the preview. Author's test: less than 3 seconds.

| Finding | Likely cause | Fix |
|---|---|---|
| The title does not change | You are editing a different file from the one chosen | Check the path in the properties |
| Accented characters are garbled | File saved in another encoding | Save it as UTF-8 |
