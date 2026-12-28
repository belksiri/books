# SPDX-License-Identifier: MIT
"""Die Statistiken von OBS anzeigen (Fenster Statistiken)."""
from commun import connecter

with connecter() as obs:
    s = obs.requete("GetStats")
    rec = obs.requete("GetRecordStatus")["outputActive"]
    print(f"Prozessor:           {s['cpuUsage']:.1f} %")
    print(f"Bilder pro Sekunde:  {s['activeFps']:.2f}")
    print(f"Rendern (Mittel):    {s['averageFrameRenderTime']:.2f} ms")
    print(f"Ausgelassen (Rend.): {s['renderSkippedFrames']}"
          f" von {s['renderTotalFrames']}")
    print(f"Übersprungen (Kod.): {s['outputSkippedFrames']}"
          f" von {s['outputTotalFrames']}")
    print("Aufnahme:           ", "aktiv" if rec else "inaktiv")
