# Disease Surveillance - Final Hospital Ambulance Update

## What's new
- A moving ambulance now circles the hospital frontage roughly every 10 seconds.
- It pauses briefly at the hospital's marked ambulance drop-off zone.
- The vehicle follows a collision-checked route within paved roads.
- An additional ambulance remains visibly parked at the response station.
- Restored the full-sized outdoor renderer so the expanded-city facilities and moving ambulance are actually visible in-game.
- Preserved the existing multiplayer server, 21 disease stories, 420 patient records, and interiors.

## Update your live GitHub / Render website
1. Download the GitHub update ZIP and extract `index.html`.
2. In your existing GitHub game repository, **replace** the root-level `index.html` with this file and commit the change.
3. Leave `server.py`, `requirements.txt`, `render.yaml`, and `answer_keys.json` unchanged.
4. Render will update your same public website URL after deployment (if Auto-Deploy is enabled).
5. Publish between multiplayer sessions, because server deployments may disconnect active rooms.

## Test locally
Open `index.html` for solo and local group mode. For online multiplayer, run the packaged Python server per the original setup instructions.

---

UPDATED BUILD NOTES
- Patient wards are now clearly inside the hospital campus.
- Added visible ambulance station and ambulance presence.
- Relayout includes public health lab, pharmacy, community evacuation center, sanitation office, public elementary school, and public market in the city view.
- School interior now includes students.

# Disease Surveillance: Grand City & Hospital Campus Edition

A compatibility-preserving update to Disease Surveillance: Multiplayer Deluxe.

## New features

- The explorable outdoor map grows from 960 x 540 to 1920 x 1080 in each of the four districts (four times the area). Every original patient entrance and district gate remains in place.
- Thirteen new destinations: Grand General Hospital, ambulance response station, public health laboratory, pharmacy, public school, market, learning center, health center, shelter, transport hub, park, sanitation office and gardens.
- Animated ambulance moving continuously around the enlarged city. Visit the ambulance depot for simulated transport to the hospital, City Hall or market.
- Enlarged hospital campus with a reception lobby, emergency investigation ward, observation/recovery wing and specimen laboratory.
- Six existing case-investigation beds in the emergency ward, now with monitors, bedside equipment and patient-specific appearance. Six additional fictional ambient patients in the observation wing (not counted toward the 20 case investigations).
- More walking/talking NPCs throughout the city and hospital. Each scene uses unique NPC names.
- Grand City navigation guide and mobile-friendly tap-to-select navigation with grid routing.
- Multiplayer server supports the larger map and knows which hospital wing each player occupies.

## Preserved gameplay

- Twenty patient case investigations per individual disease story (21 stories, 420 distinct case records).
- Case histories, classification criteria, educational explanations, scoring and automatic timers.
- City Hall Mayor, original hospital beds, original residential houses, NPC dialogue and interaction-by-choice.
- Solo play, local group competition and online multiplayer rooms.
- Keyboard and touchscreen controls and local progress backups.

## IMPORTANT - Updating your existing GitHub and Render deployment

If your repository already contains the old multiplayer version, **replace `index.html` AND `server.py` together** with the copies in this package. These are the only files that have to change.

Repository in the user's screenshots:
https://github.com/Markus030400/disease-surveillance-game

1. On your computer, extract `Disease-Surveillance-Grand-City-GitHub-Update.zip`.
2. In your existing GitHub repository, upload the two individual files `index.html` and `server.py` to the repository ROOT (not a subfolder). Commit the replacement. GitHub Desktop or Git commands can also be used.
3. Do not remove `answer_keys.json`, `requirements.txt`, or `render.yaml` from the repository. The existing Render build and start commands remain unchanged.
4. If Render Auto-Deploy is enabled, it will deploy the commit. Otherwise open Render > your Web Service > Manual Deploy > Deploy latest commit.
5. Once Render shows Live, refresh your existing HTTPS link. Use a hard refresh on desktop if the old version is cached.

**The website address stays the same.** Active online rooms will be lost when the in-memory multiplayer server restarts; publish outside active training sessions.

## Hosting and runtime

Python 3 / aiohttp. Use `pip install -r requirements.txt` and `python server.py`. Existing render.yaml contains the same commands.

The HTML game includes its own art and scripts and does not require internet connectivity for solo/local group mode, but online multiplayer needs the accompanying WebSocket server.

## Controls

Desktop: WASD/arrows to move, E/Space to interact, M for map, I for notebook, G for guide, C for case board.

Phone: On-screen D-pad, A to interact, B to exit/back, the 'Choose person / place' selector, and the 'City' travel guide.

Hospital: Enter the Grand General Hospital campus and choose Emergency, Observation or Laboratory from reception. The six emergency beds are real case-investigation records; observation patients are ambient NPCs.

## Notes on realism

All added extra patients are fictional and are not assigned new diagnoses. Source-based case definitions in the original 420 investigations were not changed. Environmental details and ambulance routes are for gameplay only, not medical triage or emergency dispatch advice.

## Testing

Automated Chromium browser tests covered desktop, smartphone portrait, smartphone landscape, 13 new city POIs, hospital entry/exit, six emergency beds, observation conversations, moving ambulance, local group mode, patient count, automatic question timeout, and a two-client WebSocket room including movement and hospital wing visibility. No physical iPhone/Android device testing was performed.


## Walkable community facilities update
- Community Pharmacy is now a walkable interior with staff conversations and medicine/stock clues
- Public Health Hub is now a walkable interior with disease-specific laboratory test and specimen guidance
- Sanitation and Water Office is now a walkable interior with drainage, cleanup, and water-condition clues
- South City Health Center is now a walkable interior with heavily affected-house and medicine-follow-up clues
- City-road fixes and ambulance road patrol improvements remain included


## Additional walkable interiors
- Community Evacuation Shelter is now a walkable interior with staff, sleeping-area notes, and shelter notice board clues
- Community Learning Center is now a walkable interior with staff, session board, and resource shelves
- Grand General Hospital laboratory remains part of the walkable hospital campus


## City Life Plus update (school, market and hospital departments)

- **Public Elementary School**: walk indoors, choose teachers, school nurse and registrar, investigate absence register and health board.
- **Barangay Public Market**: walk indoors, speak to produce/food vendors and inspector, inspect food-stall and water-source leads.
- **Grand General Hospital** now has six walkable departments from reception: Emergency Surveillance Ward, Observation Wing, Laboratory, Triage and Assessment, Nursing Station, and Hospital Records Office.
- Hospital lab stations provide disease-specific simulated test and specimen notes; records office verifies bed assignments without showing case answers.
- More reliable indoor tap-to-walk pathfinding avoids furniture obstacles in added rooms.
- `server.py` now synchronizes the new hospital departments and facility presence among online players.
- On GitHub, replace `index.html` and `server.py` in the existing repository, then commit. Render auto-deploys if enabled. Existing public URL remains the same.
- Existing game state, story patient counts and case definitions were not edited.

The market/school reports are fictional training clues, not confirmation of disease or actual stock/attendance statistics.


# Disease Surveillance — Unified Roads Update

This is an update to your EXISTING GitHub/Render multiplayer game.

## What changed
- Replaced the separate old and expanded road layers with a single unified road network.
- Fixed the horizontal road seam at the former 960-pixel map boundary.
- Aligned the western civic neighborhood, hospital road, south district roads, and east-side connecting road.
- Moved the transport building clear of the east-side road.
- Ensured the ambulance stays inside the hospital frontage lanes and still pauses at the drop-off zone.
- Removed overlapping signage above the hospital.
- Kept the existing patient investigations, 21 disease stories, walking facilities, multiplayer server, and mobile controls.

## Update the live game
1. Download the GitHub Update ZIP and extract it.
2. Upload `index.html` to the root of your existing `disease-surveillance-game` repository, replacing the old file.
3. Commit the change. If Render Auto Deploy is enabled, wait for the deployment to show Live.
4. Refresh the game in Chrome on your phone (use a private tab or hard reload if an older version is cached).

The server.py file is unchanged in this update.
Publish only when there are no active multiplayer rooms because a Render deployment may restart the server.

## Testing
Verified in simulated desktop, Android-sized portrait, and mobile-landscape Chromium pages.
Checked ambulance positions against road tiles and building footprints, opened the hospital from its entrance, and confirmed the 21 stories/420 patient records remained loaded.
Physical device testing is still recommended.
