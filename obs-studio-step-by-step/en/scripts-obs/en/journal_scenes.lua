-- SPDX-License-Identifier: MIT
-- Writes each change of the program scene to the OBS log.
-- Load it with Tools > Scripts (OBS Studio — Step by Step, Chapter 14).
obs = obslua

function script_description()
  return "Writes every scene change to the OBS log."
end

local function au_changement(evenement)
  if evenement == obs.OBS_FRONTEND_EVENT_SCENE_CHANGED then
    local scene = obs.obs_frontend_get_current_scene()
    obs.script_log(obs.LOG_INFO,
                   "Program: " .. obs.obs_source_get_name(scene))
    obs.obs_source_release(scene)
  end
end

function script_load(reglages)
  obs.obs_frontend_add_event_callback(au_changement)
end
