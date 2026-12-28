# SPDX-License-Identifier: MIT
"""Vermerkt jeden Wechsel der Szene im Programm im OBS-Log.

Laden über Werkzeuge > Skripte, sobald Python im Reiter
„Python-Einstellungen“ eingerichtet ist (Kapitel 14 des Buchs).
"""
import obspython as obs


def script_description():
    return "Vermerkt jeden Szenenwechsel im OBS-Log."


def au_changement(evenement):
    if evenement == obs.OBS_FRONTEND_EVENT_SCENE_CHANGED:
        scene = obs.obs_frontend_get_current_scene()
        obs.script_log(obs.LOG_INFO,
                       "Im Programm: " + obs.obs_source_get_name(scene))
        obs.obs_source_release(scene)


def script_load(reglages):
    obs.obs_frontend_add_event_callback(au_changement)
