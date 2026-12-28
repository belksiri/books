# Chapter 1 — Answer key

Answer key for Exercise 1.1 in Chapter 1 (“What OBS Studio does and how it works”). CC BY 4.0 license.

---

## Exercise 1.1 — The right output for each need

| Scenario | Output | Audio path |
|---|---|---|
| (a) Tutorial to be published next week | **Recording** | Mic (or supplied voice) → OBS audio mixer → encoding → file |
| (b) Team meeting with the association's logo | **Virtual camera** | The virtual camera carries only the picture. Your voice goes straight from the mic to the meeting software, which you set to your usual mic |
| (c) Live class that you also keep a copy of | **Streaming and recording**, at the same time | Mic → mixer → encoding → streaming platform **and** file |
| (d) Demo to send to a client | **Recording** | As in (a); a file can be sent by messaging or with a sharing link |

**Expected justifications:**

- **(a)** and **(d)**: nothing is live. A file lets you check, start over or trim before sending.
- **(b)**: the meeting software expects a camera. OBS presents one to it, showing the composed scene (you and the logo). The common mistake is to look for the OBS audio in the meeting: it is not there.
- **(c)**: the outputs run at the same time. The live stream serves the participants; the file, the replay.

**Success criterion:** four correct answers, each one justified; for (b), the audio goes through the meeting software, not through OBS.
