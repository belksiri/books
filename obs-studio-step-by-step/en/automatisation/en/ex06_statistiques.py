# SPDX-License-Identifier: MIT
"""Show the OBS statistics (Stats window)."""
from commun import connecter

with connecter() as obs:
    s = obs.requete("GetStats")
    rec = obs.requete("GetRecordStatus")["outputActive"]
    print(f"CPU usage:          {s['cpuUsage']:.1f} %")
    print(f"Frames per second:  {s['activeFps']:.2f}")
    print(f"Render (average):   {s['averageFrameRenderTime']:.2f} ms")
    print(f"Missed (render):    {s['renderSkippedFrames']}"
          f" of {s['renderTotalFrames']}")
    print(f"Skipped (encoding): {s['outputSkippedFrames']}"
          f" of {s['outputTotalFrames']}")
    print("Recording:         ", "active" if rec else "inactive")
