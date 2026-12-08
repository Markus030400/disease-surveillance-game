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
