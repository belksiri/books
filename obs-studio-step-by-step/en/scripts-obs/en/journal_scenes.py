# SPDX-License-Identifier: MIT
"""Writes each change of the program scene to the OBS log.

Load it with Tools > Scripts, once Python is set up in the
“Python Settings” tab (OBS Studio — Step by Step, Chapter 14).
"""
import obspython as obs


def script_description():
    return "Writes every scene change to the OBS log."


def au_changement(evenement):
    if evenement == obs.OBS_FRONTEND_EVENT_SCENE_CHANGED:
        scene = obs.obs_frontend_get_current_scene()
        obs.script_log(obs.LOG_INFO,
                       "Program: " + obs.obs_source_get_name(scene))
        obs.obs_source_release(scene)


def script_load(reglages):
    obs.obs_frontend_add_event_callback(au_changement)
