# SPDX-License-Identifier: MIT
"""Note dans le journal d'OBS chaque changement de scène au programme.

À charger par Outils > Scripts, une fois Python réglé dans l'onglet
« Paramètres Python » (OBS Studio — Pas à pas, chapitre 14).
"""
import obspython as obs


def script_description():
    return "Note chaque changement de scène dans le journal d'OBS."


def au_changement(evenement):
    if evenement == obs.OBS_FRONTEND_EVENT_SCENE_CHANGED:
        scene = obs.obs_frontend_get_current_scene()
        obs.script_log(obs.LOG_INFO,
                       "Programme : " + obs.obs_source_get_name(scene))
        obs.obs_source_release(scene)


def script_load(reglages):
    obs.obs_frontend_add_event_callback(au_changement)
